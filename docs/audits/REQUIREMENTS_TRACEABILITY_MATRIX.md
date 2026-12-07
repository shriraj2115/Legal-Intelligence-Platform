# Requirements traceability

Rows consolidate overlapping requirements from the blueprint, vision, master instructions and enterprise addendum. The detailed audits name design-only controls and verification prerequisites.

| Requirement group | Phase | Implementation and status | Coverage and evidence | Defect or remediation |
|---|---|---|---|---|
| Product scope, synthetic data, human approval | Foundation and future | AGENTS.md, PRD, fixture SQL. Synthetic scope active. Legal findings and approvals planned. | Source hash snapshot and research audit | No live-data or legal-quality claim |
| Repository, dependencies, tests, scaling boundaries | Foundation | apps, infra, migrations, docs, uv and npm locks. Monolith active. | Build, lint, security scans, architecture audit | PyJWT supported minimum enforced |
| Identity, token claims, login, logout | Foundation | Keycloak realm and apps/api/security.py active. | Claim tests and native browser | Key-ID input bound and explicit refresh cooldown. Immediate replay revocation open |
| RBAC, assignments, membership, admin restrictions | Foundation | apps/api/matters.py active, server-side | Database and live browser denial tests | Added membership removal regression |
| Isolation, constraints, audit and schema migration | Foundation | Alembic 0001, PostgreSQL tenant-scoped queries | Fresh migration, DB tests and two-tenant browser | RLS and scoped DB role open |
| REST contracts, errors, versioning, correlation | Foundation | apps/api/main.py and generated OpenAPI | Runtime and schema tests | Documented actual error contract |
| Pagination, idempotency, tenant metering | Later | Listing capped at 100, enterprise designs only | Static source review | Pending prior to expanded workloads |
| Gateway limits, load balancing, headers, internal exposure | Foundation | Traefik TOML and CI declared | Static review and TOML parsing | Docker gateway runtime pending |
| Container startup, image, secrets and service networking | Foundation | Compose and non-root API Dockerfile configured | Static review and native loopback smoke | Docker runtime pending |
| Frontend access, forms, status, responsiveness | Foundation | React workspace, native controls and API | TypeScript build, browser workflow, static accessibility review | Multi-membership switching and full a11y matrix outstanding |
| OTel operational metrics and redaction | Foundation | Request histogram implemented | In-memory exporter inspection | Collector path and dashboard provisioning pending |
| Private storage, upload and deletion | Later | Enterprise boundary only | Design review | No documents, uploads or exports exposed |
| Search, vector, Redis and worker tenant context | Later | Enterprise boundary only | Design review | No runtime verification applies |
| Temporal workflow and recovery | Later | ADR 0002 and architecture | Design review | Runtime, idempotency and recovery pending |
| MCP tools, protocol and security | Later | Design only | Registry/routes inspected for absence | No protocol or tools to exercise |
| AI gateway, grounding, review and model costs | Later | Enterprise boundary and research protocol | Design review | No model use, verification pipeline or billing implemented |
| Admin UI and durable aggregate usage | Later | Operational health and creation audits only | Browser and DB tests, source review | Usage/admin workspace pending |
| Capacity, backup and disaster recovery | Later | Scaling and recovery design | Loopback liveness baseline | No authenticated capacity or recovery claims |
| Persistent state, ADR, context and research integrity | Foundation | .agent-context, docs and hashes | Context review and source fingerprints | Audit linked into authoritative state |
