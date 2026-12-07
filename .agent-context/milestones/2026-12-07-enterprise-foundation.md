# Enterprise foundation increment · 7 December 2026

## Changes

- Added apps/api/telemetry.py and tests/test_telemetry.py. Updated apps/api/main.py, pyproject.toml and uv.lock for lifecycle-managed OpenTelemetry SDK and OTLP HTTP exporter 1.46.1.
- Added infra/gateway/routes.toml and infra/docker/api.Dockerfile. Updated docker-compose.yml, .dockerignore, the Vite proxy, CI and README for the opt-in edge path.
- Added ADR 0002, the enterprise boundary design and infrastructure license review. Updated AGENTS.md, .agent-context, project state and progress log.
- No schema, authorization policy, user-facing route or source specification changes.

## Executed verification

| Command | Result |
|---|---|
| uv run --locked --offline pytest -p no:cacheprovider with RUN_POSTGRES_TESTS=1 | 10 passed on native PostgreSQL 19.0. One upstream FastAPI TestClient HTTPX deprecation warning. |
| npm.cmd test with PLAYWRIGHT_CHANNEL=msedge | 1 passed against the native API and Keycloak 26.8.0. |
| npm.cmd run build | TypeScript and Vite build passed. |
| ruff check and ruff format --check apps/api tests migrations | Both passed after formatting the regression test. |
| uv export --locked --no-dev and pip-audit -r .tool-cache/enterprise-requirements.txt | Zero known vulnerabilities for the locked runtime dependencies at scan time. |
| Python tomllib validation of infra/gateway/routes.toml | Parsed with valid service, middleware and forwarding transport references. |

The host exposed 12 logical processors, approximately 15.6 GiB physical RAM and 12.5 GiB free on the workspace drive. About 1.5 GiB RAM was free during the native test run. Node 22.12, Python 3.12.12, uv 0.9.17 and Java 27 were available. Docker and Podman were absent. Compose, Traefik runtime, CI and an end-to-end collector/Grafana pipeline were therefore outside this run. There were no load tests, paid services or external deployments.
