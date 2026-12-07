from datetime import UTC, datetime, timedelta

import jwt
import pytest
from cryptography.hazmat.primitives.asymmetric import rsa
from fastapi.testclient import TestClient

from apps.api import security
from apps.api.main import app

client = TestClient(app)
private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)


def test_anonymous_request_is_denied():
    response = client.get("/api/v1/organizations")
    assert response.status_code == 401
    assert response.headers["cache-control"] == "no-store"
    assert response.headers["www-authenticate"] == "Bearer"
    assert response.headers["x-request-id"] == response.json()["request_id"]


@pytest.mark.parametrize(
    "overrides",
    [
        {"aud": "other"},
        {"iss": "http://localhost/other"},
        {"typ": "ID"},
        {"azp": "other"},
        {"exp": 1},
    ],
)
def test_invalid_token_claims_are_denied(monkeypatch, overrides):
    public_key = jwt.PyJWK.from_json(jwt.algorithms.RSAAlgorithm.to_jwk(private_key.public_key()))
    monkeypatch.setattr(security.jwks, "get_signing_key_from_jwt", lambda _token: public_key)
    now = datetime.now(UTC)
    claims = {
        "sub": "synthetic-user",
        "iss": security.ISSUER,
        "aud": security.AUDIENCE,
        "azp": security.CLIENT,
        "typ": "Bearer",
        "iat": now,
        "exp": now + timedelta(minutes=2),
        **overrides,
    }
    signed = jwt.encode(claims, private_key, algorithm="RS256", headers={"kid": "test-key"})

    response = client.get("/api/v1/organizations", headers={"Authorization": f"Bearer {signed}"})
    assert response.status_code == 401


def test_liveness():
    assert client.get("/health/live").json() == {"status": "alive"}


def test_openapi_declares_private_authentication_and_error_contract():
    spec = client.get("/openapi.json").json()
    for path, operations in spec["paths"].items():
        if path.startswith("/api/v1/"):
            for operation in operations.values():
                assert operation["security"] == [{"HTTPBearer": []}]
                for status in {"401", "422", "503"} & operation["responses"].keys():
                    schema = operation["responses"][status]["content"]["application/json"]["schema"]
                    assert schema == {"$ref": "#/components/schemas/APIError"}


def test_key_id_is_validated_before_network_lookup(monkeypatch):
    def unexpected_lookup(_token):
        pytest.fail("Invalid key ID must fail before contacting the identity provider")

    monkeypatch.setattr(security.jwks, "get_signing_key_from_jwt", unexpected_lookup)
    token = jwt.encode({}, private_key, algorithm="RS256", headers={"kid": ""})
    response = client.get("/api/v1/organizations", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 401
