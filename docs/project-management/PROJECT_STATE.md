# Project state

**Milestone** Phase 0 consolidated across the four specification files. The Phase 1 slice passed again on native Windows after adding OpenTelemetry metrics and an optional containerized edge. Compose and CI execution remain open.

The original Markdown and Word blueprints are preserved and their SHA-256 hashes were compared before and after scaffolding. The Markdown version contains the active specification. Git was initialized locally on main. The product target remains a human-reviewed, evidence-backed Indian litigation workspace for document-heavy breach-of-contract disputes.

## Implemented

- React workspace with local OIDC sign-in and sign-out, organization selection, assigned matter listing and advocate creation.
- FastAPI versioned endpoints, parameterized PostgreSQL queries, issuer/audience/signature checks, membership and assignment enforcement, and audit metadata on write.
- Alembic baseline, Keycloak realm import, Compose services, synthetic seed, npm and uv lockfiles and PowerShell setup.
- GitHub Actions configuration for lint, build, API/database/browser verification and dependency/secret scans.
- Opt-in Traefik and non-root API container configuration. CI is configured to exercise the existing browser scenario through the gateway.
- OpenTelemetry request duration recorded by route template, bounded method and status. Optional OTLP HTTP export. See [ADR 0002](../adr/0002-enterprise-foundation.md) for decisions and [enterprise boundaries](../architecture/ENTERPRISE_BOUNDARIES.md) for the staged architecture.

See ADR 0001 for scope and stack, the permission matrix for current capabilities, the threat model for residual risks and the roadmap for acceptance criteria.

## Pending

Verify the clean Compose and CI workflows on Docker. Complete staging-grade session strategy, database least privilege and permission administration before extending to private document handling. Exact jurisdiction, rubric, corpus rights, IP/license, retention and counsel review remain open.

## Verification to date

- Master audit: 13 backend tests and the native browser login, isolation and logout regression passed. A fresh migration, secret scan and dependency checks passed. Mandatory Docker and gateway runtime verification remains blocked. See [final verification](../audits/FINAL_VERIFICATION.md).

- Latest increment: 10 backend tests and one Keycloak browser isolation scenario passed. Lint, format, TypeScript and Vite build, Traefik TOML reference checks, and the locked Python runtime dependency audit passed. See the [execution record](../../.agent-context/milestones/2026-12-07-enterprise-foundation.md).

- npm.cmd install with patched Vite 7.3.8 reported zero known vulnerabilities at scan time.
- npm.cmd run build passed TypeScript and Vite production build.
- npm.cmd test with PLAYWRIGHT_CHANNEL=msedge passed the full tenant-isolation scenario on native PostgreSQL 19.0 and Keycloak 26.8.0. An advocate created and read an assigned matter. Cross-tenant list and read, unassigned admin read, admin creation and anonymous access were denied.
- uv run --locked --offline ruff check passed. With RUN_POSTGRES_TESTS=1, uv run --locked --offline pytest passed all nine tests. FastAPI's test client emitted an HTTPX deprecation warning.
- uv run --locked --offline alembic upgrade head --sql generated migration SQL. Alembic upgrade and the synthetic seed succeeded on workspace-local PostgreSQL 19.0. The live API readiness endpoint returned ready.
- pip-audit against the exported locked runtime requirements reported zero known vulnerabilities at scan time.
- Docker Desktop was absent. Compose pins PostgreSQL 19.0 and the newer Keycloak 26.8.2 patch. The container stack and GitHub Actions execution remain unverified.
