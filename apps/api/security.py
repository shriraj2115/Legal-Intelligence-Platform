from typing import Annotated

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt import PyJWKClient

from apps.api.config import AUDIENCE, CLIENT, ISSUER, JWKS_URL

bearer = HTTPBearer(auto_error=False)
jwks = PyJWKClient(JWKS_URL, timeout=3, cooldown_duration=30)


def authenticate(
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)],
) -> str:
    unauthorized = HTTPException(
        401, "Valid access token required", headers={"WWW-Authenticate": "Bearer"}
    )
    if not credentials or len(credentials.credentials) > 8192:
        raise unauthorized
    try:
        token = credentials.credentials
        header = jwt.get_unverified_header(token)
        key_id = header.get("kid")
        if (
            header.get("alg") != "RS256"
            or not isinstance(key_id, str)
            or not 1 <= len(key_id) <= 256
        ):
            raise unauthorized
        key = jwks.get_signing_key_from_jwt(token)
        claims = jwt.decode(
            token,
            key.key,
            algorithms=["RS256"],
            issuer=ISSUER,
            audience=AUDIENCE,
            options={"require": ["iss", "aud", "sub", "exp", "iat"]},
        )
    except jwt.PyJWTError:
        raise unauthorized from None
    if claims.get("typ") != "Bearer" or claims.get("azp") != CLIENT:
        raise unauthorized
    subject = claims["sub"]
    if not isinstance(subject, str) or not 1 <= len(subject) <= 255:
        raise unauthorized
    return subject
