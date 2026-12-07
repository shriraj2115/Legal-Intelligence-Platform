# Verified facts

| Fact | Evidence |
|---|---|
| Git is initialized locally on main. There is no configured remote. | git status and git remote -v |
| The two original blueprint files and three instruction Markdown files retained their SHA-256 values. | [Specification hashes](snapshots/specification-sha256.md) |
| Native Windows verifies authentication, tenant isolation, audited creation and route-level metrics. | [Milestone execution record](milestones/2026-12-07-enterprise-foundation.md) |
| The API exposes four versioned organization and matter operations plus liveness/readiness. | [REST contract](../docs/api/FOUNDATION.md) and apps/api/main.py |
| The Traefik profile is present and the file-provider TOML parsed. Service startup is pending a Docker environment. | infra/gateway/routes.toml and [project state](PROJECT_STATE.md) |
| The configured metrics contain route template, bounded HTTP method and status. | tests/test_telemetry.py |
| Master audit native backend, browser, build, migration and security scans ran successfully. Container verification remains blocked. | [Audit execution report](../docs/audits/TEST_EXECUTION_REPORT.md) |

Infrastructure choices and future capabilities are tracked as decisions and proposals in the [ADR register](DECISIONS.md).
