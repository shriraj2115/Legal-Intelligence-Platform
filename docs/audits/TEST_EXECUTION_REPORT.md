# Test execution

Executed on native Windows with Python 3.12.12, PostgreSQL 19.0, Keycloak 26.8.0, Node 22.12.0 and Microsoft Edge. Test values and database fixtures were synthetic.

| Command or procedure | Exit | Actual result |
|---|---|---|
| uv run --locked --offline pytest -p no:cacheprovider with RUN_POSTGRES_TESTS=1 | 0 | 13 passed, including authentication, OpenAPI, transaction-backed tenant checks, revocation and telemetry. One upstream HTTPX test client warning. |
| npm.cmd test with PLAYWRIGHT_CHANNEL=msedge | 0 | 1 passed in 15.1 seconds. Login, audited creation, assigned read, denial, sign-out and fresh login prompt. |
| npm.cmd run build | 0 | TypeScript and Vite production build passed. |
| ruff check and ruff format --check apps/api tests migrations | 0 | Passed after import and layout corrections. |
| uv lock --offline | 0 | Lock resolved without changing the installed PyJWT version. |
| Alembic command.upgrade(Config("alembic.ini"), "head") on a fresh synthetic PostgreSQL database | 0 | Confirmed revision 0001 using alembic_version. No existing database overwritten. |
| npm.cmd audit --json --fetch-retries=0 | 0 | Zero known frontend advisories returned. |
| uv export --locked --no-dev then pip-audit -r .tool-cache/audit-requirements.txt | 0 | No known runtime dependency vulnerabilities reported. The subsequent PyJWT lower-bound change retained the audited version. |
| git ls-files --cached --others --exclude-standard then gitleaks.exe dir of the staged inventory --redact --no-banner | 0 | ~313,845 bytes scanned. No leaks found. An earlier escalated attempt exited 1 because Git detected different ownership; the regular workspace identity resolved the issue. |
| python tests/performance/smoke.py | 0 | 200 successes from 8 threads. See [performance](PERFORMANCE_AUDIT.md). |
| Python tomllib reading infra/gateway/routes.toml and checking router references | 0 | Static parse and reference checks passed. |
| Get-FileHash of original blueprint and three specification files | 0 | Original hashes matched the context snapshot. |

Container build, Compose runtime, image scanning and the Traefik integration test could not run because no Docker or Podman engine is installed. GitHub Actions were not run. There is no implementation to exercise for MCP, provider calls, legal outputs, object storage or Temporal recovery.
