# Legal Intelligence Platform

![Legal Intelligence Platform animated header](docs/assets/readme-banner.svg)

[Set up locally](#run-locally-on-windows) · [Try the demo](#try-the-two-tenant-demo) · [Explore the API](#rest-api) · [View verification](docs/audits/FINAL_VERIFICATION.md)

A local, multi-tenant workspace for preparing English-language Indian civil and commercial breach-of-contract matters. The long-term goal is to help advocates trace factual assertions to evidence, check legal authorities, and review a preparation report. The current release is the matter-management foundation for that workflow and uses synthetic data.

## What you can do today

- Sign in and out through a local Keycloak realm.
- See your organizations and the matters explicitly assigned to you. The organization selector reflects your current memberships.
- Create a matter as an advocate. PostgreSQL commits the matter, its creator assignment, and an audit event in one transaction.
- Exercise the same workflow through the versioned FastAPI endpoints.
- Measure API request duration with OpenTelemetry. Export to a configured OTLP HTTP metrics endpoint is optional.

**Verification status.** The latest audit passed 13 backend tests, one Playwright scenario covering real Keycloak login, tenant isolation and logout, a fresh PostgreSQL migration, and the frontend build. These checks ran on native Windows services. The Docker Compose build, Traefik runtime, and GitHub Actions execution remain unverified. Use synthetic data only. See the [audit verdict](docs/audits/FINAL_VERIFICATION.md) and [executed checks](docs/audits/TEST_EXECUTION_REPORT.md).

## Architecture

```mermaid
flowchart LR
    Browser["React workspace"] -->|OIDC Authorization Code + PKCE| Identity["Keycloak"]
    Browser -->|Bearer token via Vite proxy| API["FastAPI"]
    Browser -.->|Optional Vite proxy target| Edge["Traefik"]
    Edge --> API
    API -->|Fetch signing keys| Identity
    API -->|Membership, assignment, matter and audit queries| DB["PostgreSQL"]
    Migration["Alembic"] --> DB
    API -.->|Optional OTLP HTTP metrics| Collector["Operator-configured collector"]
```

React, TypeScript, and Vite provide the browser workspace. The Python 3.12 backend uses FastAPI, SQLAlchemy, and psycopg. Alembic manages the schema. The browser receives an access token from Keycloak, and FastAPI validates the token before checking current organization membership and matter assignment. Organization administrators require an explicit assignment to view a matter. Native development sends API requests through Vite. The optional Compose profile inserts Traefik between Vite and the API.

The [system architecture](docs/architecture/SYSTEM_ARCHITECTURE.md), [database schema](docs/database/SCHEMA.md), and [enterprise architecture decisions](docs/adr/0002-enterprise-foundation.md) explain these boundaries in more detail.

## Run locally on Windows

Use PowerShell from the repository root. The setup below uses Compose for PostgreSQL and Keycloak and runs FastAPI and Vite on the host. The project audit verified the application against native PostgreSQL and Keycloak. Verify the Compose path in your environment before treating it as reproducible.

### 1. Check prerequisites

You need a Docker engine with Linux-container support and the Compose plugin, Node.js 22.12 or newer on a supported LTS line, and Astral uv. The backend requires Python 3.12, which uv can install. Check the [infrastructure licensing notes](docs/deployment/INFRASTRUCTURE_LICENSES.md) before adopting Docker Desktop for commercial work.

```powershell
docker compose version
docker info
node --version
npm.cmd --version
uv --version
```

### 2. Generate local credentials and start the dependencies

The setup script creates an ignored `.env` file. Keep that file with the PostgreSQL volume it was created for. The script preserves existing credentials.

```powershell
if (-not (Test-Path -LiteralPath .env)) {
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/setup-local.ps1
}
docker compose up -d --wait postgres keycloak
docker compose ps
```

Keycloak may still be importing the realm after its container starts. Check the [realm discovery endpoint](http://localhost:8080/realms/litigation-local/.well-known/openid-configuration). Continue to browser sign-in once it returns JSON.

### 3. Migrate, seed, and start FastAPI

Load `.env` into the API terminal so migrations and FastAPI can connect to the local database. Run the seed against the synthetic database only. It inserts the demo organizations, memberships, and matters and skips rows whose keys already exist.

```powershell
uv sync --locked --python 3.12

Get-Content -LiteralPath .env | ForEach-Object {
    $name, $value = $_ -split '=', 2
    [Environment]::SetEnvironmentVariable($name, $value, 'Process')
}

uv run --locked alembic upgrade head
Get-Content -Raw fixtures/synthetic/seed.sql |
    docker compose exec -T postgres psql -v ON_ERROR_STOP=1 -U litigation -d litigation

uv run --locked uvicorn apps.api.main:app --host 127.0.0.1 --port 8000 --no-access-log
```

### 4. Start the browser workspace

Open a second PowerShell terminal at the repository root.

```powershell
Set-Location apps/web
npm.cmd ci
npm.cmd run dev
```

| Local URL | Purpose |
|---|---|
| [http://localhost:5173/](http://localhost:5173/) | Browser workspace. Use this exact origin for the Keycloak redirect. |
| [http://localhost:8080/](http://localhost:8080/) | Keycloak. The local console uses `local-admin` and `KEYCLOAK_ADMIN_PASSWORD`. |
| [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) | Interactive OpenAPI documentation for the native API. |
| [http://127.0.0.1:8000/health/live](http://127.0.0.1:8000/health/live) | Confirms that the API process responds. |
| [http://127.0.0.1:8000/health/ready](http://127.0.0.1:8000/health/ready) | Confirms that the expected PostgreSQL schema revision is reachable. |

Stop FastAPI and Vite with **Ctrl+C**. From the repository root, run `docker compose stop` to stop the dependencies while preserving the database volume. Use `docker compose --profile gateway stop` if you enabled the optional profile.

## Try the two-tenant demo

Use the password values in your local `.env`. Open a separate browser profile or private window for each demo user if you want both sessions active.

| Demo user | Organization and role | Password variable | Expected result |
|---|---|---|---|
| `alpha` | Alpha Legal, advocate | `DEMO_ALPHA_PASSWORD` | Can see **Synthetic supplier dispute** and create a new assigned synthetic matter. |
| `bravo` | Bravo Legal, organization admin | `DEMO_BRAVO_PASSWORD` | Can see their organization and an empty assigned-matter list. Bravo's seeded restricted matter has no assignment for this user. |

Sign in as `alpha`, create a matter, and confirm it appears in the assigned list. Sign in separately as `bravo` to see the organization-admin boundary. The Playwright test verifies cross-tenant access at the API level as well as in the browser.

## REST API

Private routes expect `Authorization: Bearer <access-token>` for the configured API audience. The ID token is for client identity. View the live [OpenAPI definition](http://127.0.0.1:8000/openapi.json) while the native API is running.

| Method | Path | Result |
|---|---|---|
| `GET` | `/api/v1/organizations` | Current organization memberships |
| `GET` | `/api/v1/organizations/{org}/matters` | Up to 100 assigned matters |
| `GET` | `/api/v1/organizations/{org}/matters/{matter}` | One explicitly assigned matter |
| `POST` | `/api/v1/organizations/{org}/matters` | Creates an assigned matter for an advocate and returns `201` |

A create request takes `{"title":"Synthetic contract review"}`. The API trims titles and accepts 1–150 characters. A private request without a valid bearer token returns `401`. A current member without create permission receives `403`. An unavailable or inaccessible matter returns `404` in either case. Expected errors include a stable code, safe detail, request ID, and retryability indicator. Use `X-Request-ID` when reporting API issues. See the [API contract](docs/api/FOUNDATION.md).

## Optional gateway and telemetry

After migrating and seeding PostgreSQL, start the optional containerized API and Traefik from the repository root.

```powershell
docker compose --profile gateway up -d --build --wait
```

In the terminal that launches Vite or Playwright, set the proxy target before running the web command.

```powershell
$env:LITIGATION_API_PROXY = 'http://127.0.0.1:8001'
```

Traefik forwards `/api/v1/` requests from loopback port 8001. Health and OpenAPI stay on the internal API service. The route configuration declares a 16 KiB request-body limit, rate limiting, and upstream timeouts. Runtime behavior is pending container verification. To switch back to the native API, clear the variable with `Remove-Item Env:LITIGATION_API_PROXY -ErrorAction SilentlyContinue`, start FastAPI on port 8000, and restart Vite.

Request-duration metrics use route templates, bounded HTTP methods, and response status codes. To enable export, set `LITIGATION_OTLP_METRICS_ENDPOINT` before starting the API to the complete OTLP HTTP metrics URL of an approved collector reachable from that process or container. Export is off by default. The project does not currently provision a collector, dashboard, or billing ledger.

## Run checks

Run the quick backend suite and lint from the repository root.

```powershell
uv run --locked ruff check
uv run --locked ruff format --check apps/api tests migrations
uv run --locked pytest
```

For database integration tests, start PostgreSQL, load `.env` as in step 3, and apply the migration and seed first. The flag enables tests otherwise skipped by the quick suite.

```powershell
$env:RUN_POSTGRES_TESTS = '1'
uv run --locked pytest -p no:cacheprovider
Remove-Item Env:RUN_POSTGRES_TESTS
uv run --locked alembic upgrade head --sql
```

For the browser regression, make sure Keycloak and the selected API target are running, load `.env` into the test terminal, and switch to `apps/web`. Playwright can start Vite itself.

```powershell
Set-Location apps/web
npm.cmd ci
npm.cmd run build
npm.cmd exec -- playwright install chromium
npm.cmd test
```

To use an installed Microsoft Edge browser, set `$env:PLAYWRIGHT_CHANNEL = 'msedge'` before `npm.cmd test` and skip the Chromium install. The test covers real sign-in, matter creation, assigned access, cross-tenant denial, the organization-admin assignment boundary, and sign-out.

## Troubleshooting

| Symptom | Check |
|---|---|
| Docker commands fail | Confirm that a Linux-container engine is running and `docker info` succeeds. A Compose CLI alone cannot start the services. |
| Sign-in shows a redirect error or Keycloak is unavailable | Use `http://localhost:5173/` exactly. Confirm that the realm discovery endpoint returns JSON and inspect `docker compose logs keycloak`. |
| Readiness returns `503` | Confirm PostgreSQL is running, the API terminal has the generated password, and `alembic upgrade head` completed against the demo database. |
| Alpha signs in but sees no organizations | Verify that migrations and the seed ran against the same database used by FastAPI. |
| Vite cannot reach the API | Check port 8000 for the native API or port 8001 for the gateway. Restart Vite after setting or clearing `LITIGATION_API_PROXY`. |
| Browser regression cannot sign in | Load the locally generated demo passwords into the test shell. Make sure Keycloak completed its realm import and the selected browser is installed. |

## Repository guide

| Path | Contents |
|---|---|
| [`apps/web/`](apps/web/) | React workspace, Keycloak client, Vite proxy, and Playwright scenario |
| [`apps/api/`](apps/api/) | FastAPI routes, token validation, authorization queries, and telemetry |
| [`migrations/`](migrations/) | Alembic migration environment and schema revisions |
| [`fixtures/synthetic/`](fixtures/synthetic/) | Demo organizations, memberships, matters, and assignments |
| [`infra/`](infra/) | Keycloak realm, optional Traefik routes, and API Dockerfile |
| [`tests/`](tests/) | Authentication, database, telemetry, and local liveness checks |
| [`docs/`](docs/) | Product specification, architecture decisions, research methods, and audits |
| [`.agent-context/`](.agent-context/) | Current task, verified facts, architecture decisions, and handoffs |

## Roadmap and project boundaries

The next engineering milestone is to run the isolation regression through the containerized gateway, then verify least-privilege PostgreSQL roles and row-level security. Private document ingestion, evidence and citation verification, Temporal workflows, the AI gateway, and MCP are planned capabilities. Read the [product requirements](docs/product/PRD.md), [master roadmap](docs/project-management/MASTER_ROADMAP.md), and [current project state](docs/project-management/PROJECT_STATE.md) for scope and progress.

This development environment is for fictional matters only. Real case data requires the security, privacy, and legal review gates described in the [audit blockers](docs/audits/BLOCKERS.md). For changes, see [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md). For security reporting, see [SECURITY.md](SECURITY.md). Project licensing is pending owner review.
