from contextlib import asynccontextmanager
from functools import lru_cache
from time import perf_counter
from typing import Annotated
from uuid import UUID, uuid4

from fastapi import Depends, FastAPI, HTTPException, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, StringConstraints
from sqlalchemy import text
from sqlalchemy.engine import Connection
from sqlalchemy.exc import SQLAlchemyError
from starlette.exceptions import HTTPException as StarletteHTTPException

from apps.api import matters
from apps.api.config import database_engine
from apps.api.security import authenticate
from apps.api.telemetry import RequestMetrics, create_meter_provider


@asynccontextmanager
async def lifespan(application: FastAPI):
    provider = create_meter_provider()
    application.state.request_metrics = RequestMetrics(provider)
    try:
        yield
    finally:
        provider.shutdown(timeout_millis=6000)


app = FastAPI(title="Litigation Intelligence", version="0.1.0", lifespan=lifespan)
engine = lru_cache(maxsize=1)(database_engine)


def transaction():
    with engine().begin() as connection:
        yield connection


Actor = Annotated[str, Depends(authenticate)]
Database = Annotated[Connection, Depends(transaction, scope="function")]


class NewMatter(BaseModel):
    title: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=150)]


class Matter(BaseModel):
    id: UUID
    title: str


class Organization(BaseModel):
    id: UUID
    name: str
    role: str


class APIError(BaseModel):
    code: str
    detail: str
    request_id: UUID
    retryable: bool


def private_errors(*statuses: int):
    return {status: {"model": APIError} for status in (401, 503, *statuses)}


@app.middleware("http")
async def response_metadata(request: Request, call_next) -> Response:
    request.state.request_id = str(uuid4())
    started = perf_counter()
    status = 500
    try:
        response = await call_next(request)
        status = response.status_code
    finally:
        metrics = getattr(request.app.state, "request_metrics", None)
        if metrics is not None:
            route = getattr(request.scope.get("route"), "path", None) or "_unmatched"
            metrics.record(route, request.method, status, perf_counter() - started)
    response.headers["X-Request-ID"] = request.state.request_id
    response.headers["Cache-Control"] = "no-store"
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


def error_response(request: Request, status: int, code: str, message: str, headers=None):
    return JSONResponse(
        {
            "code": code,
            "detail": message,
            "request_id": request.state.request_id,
            "retryable": status == 503,
        },
        status_code=status,
        headers=headers,
    )


@app.exception_handler(StarletteHTTPException)
async def http_error(request: Request, error: StarletteHTTPException):
    return error_response(
        request,
        error.status_code,
        f"http_{error.status_code}",
        error.detail,
        error.headers,
    )


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, _error: RequestValidationError):
    return error_response(request, 422, "invalid_input", "Invalid request")


@app.exception_handler(SQLAlchemyError)
async def database_error(request: Request, _error: SQLAlchemyError):
    return error_response(request, 503, "database_unavailable", "Database unavailable")


@app.get("/health/live")
def live():
    return {"status": "alive"}


@app.get("/health/ready")
def ready():
    try:
        with engine().connect() as connection:
            version = connection.execute(text("SELECT version_num FROM alembic_version")).scalar()
            if version == "0001":
                return {"status": "ready"}
    except (SQLAlchemyError, KeyError):
        pass
    raise HTTPException(503, "Database schema unavailable")


@app.get("/api/v1/organizations", response_model=list[Organization], responses=private_errors())
def list_organizations(actor: Actor, db: Database):
    return matters.organizations(db, actor)


@app.get(
    "/api/v1/organizations/{org}/matters",
    response_model=list[Matter],
    responses=private_errors(404, 422),
)
def list_matters(org: UUID, actor: Actor, db: Database):
    return matters.list_matters(db, org, actor)


@app.get(
    "/api/v1/organizations/{org}/matters/{matter}",
    response_model=Matter,
    responses=private_errors(404, 422),
)
def get_matter(org: UUID, matter: UUID, actor: Actor, db: Database):
    return matters.get_matter(db, org, matter, actor)


@app.post(
    "/api/v1/organizations/{org}/matters",
    response_model=Matter,
    status_code=201,
    responses=private_errors(403, 404, 422),
)
def create_matter(org: UUID, payload: NewMatter, actor: Actor, db: Database):
    return matters.create_matter(db, org, actor, payload.title)
