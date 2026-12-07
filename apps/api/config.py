import os

from sqlalchemy import create_engine
from sqlalchemy.engine import URL

ISSUER = os.getenv("OIDC_ISSUER", "http://localhost:8080/realms/litigation-local")
JWKS_URL = os.getenv("OIDC_JWKS_URL", f"{ISSUER}/protocol/openid-connect/certs")
AUDIENCE = "litigation-api"
CLIENT = "litigation-web"


def database_engine():
    return create_engine(
        URL.create(
            "postgresql+psycopg",
            username=os.getenv("POSTGRES_USER", "litigation"),
            password=os.environ["POSTGRES_PASSWORD"],
            host=os.getenv("POSTGRES_HOST", "localhost"),
            port=int(os.getenv("POSTGRES_PORT", "5432")),
            database=os.getenv("POSTGRES_DB", "litigation"),
        ),
        pool_pre_ping=True,
        hide_parameters=True,
    )
