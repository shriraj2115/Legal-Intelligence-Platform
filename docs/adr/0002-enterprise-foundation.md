# ADR 0002 · Enterprise foundation

**Accepted** for the synthetic foundation. The choices below supersede the affected portions of ADR 0001 and the blueprint's queue proposal.

| Decision | Resolution |
|---|---|
| Deployment topology | Keep the FastAPI modular monolith and separate workers by workload when needed. Add a local Traefik file-provider edge with an optional API image. Keep Vite's direct path for native testing. |
| Authorization | Keep OIDC and application authorization independent. Gateway limits provide coarse protection. Keycloak's public issuer and private key-fetch address are separately configured. |
| Orchestration | Use self-hosted Temporal for durable work when ingestion starts. Redis is for cache and temporary counters, with no authoritative workflow state. |
| Storage and tenancy | Keep tenant-scoped PostgreSQL and composite keys. Add non-owner runtime roles and RLS with transaction-local context before private data. Use private S3-compatible storage through an application adapter and evaluate the exact local distribution before selection. |
| Model and integration boundaries | Put model execution behind one AI Gateway. Use a separate, read-only MCP adapter over the same authorized application services. |
| Telemetry and billing | Emit route-level OpenTelemetry metrics, opt in to OTLP export, and build a private Collector/Prometheus/Grafana profile next. Keep tenant attribution and costs in a separate durable ledger. |

The gateway mounts only its route file, exposes only /api/v1 routes over local HTTP, has bounded timeouts, a 16 KiB request limit and replica-local IP throttling. Identity and Vite remain separate loopback services. Production TLS, trusted forwarding, rate limits across replicas, and separate internal networks remain staging work.

Temporal is preferred to RQ because replay, retryable activities, versioned executions and human approval pauses are needed together. Adoption requires an idempotent synthetic ingestion test across worker restarts. Use direct synchronous services for current matter operations.
