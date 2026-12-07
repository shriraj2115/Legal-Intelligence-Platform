# Infrastructure and compatibility review

| Component | Review and current use |
|---|---|
| Docker Desktop | Commercial entitlement depends on organization eligibility. Docker is absent on this host. Confirm entitlement or use an authorized Linux Docker Engine with Compose. [Docker terms](https://docs.docker.com/subscription-billing/desktop-license/) |
| Traefik Proxy | MIT. The gateway profile pins the published 3.8.0 image and uses the file provider. [Official image tags](https://hub.docker.com/_/traefik/tags) and [upstream license](https://github.com/traefik/traefik) |
| PostgreSQL and Keycloak | PostgreSQL License and Apache 2.0 respectively. Local native verification uses PostgreSQL 19.0 and Keycloak 26.8.0. Compose declares PostgreSQL 19.0 and Keycloak 26.8.2. [PostgreSQL license](https://www.postgresql.org/about/licence/) and [Keycloak license](https://github.com/keycloak/keycloak/blob/main/LICENSE.txt) |
| OpenTelemetry Python | Apache 2.0. SDK and OTLP HTTP exporter resolve together in uv.lock for Python 3.12. [OpenTelemetry Python license](https://github.com/open-telemetry/opentelemetry-python/blob/main/LICENSE) |
| Temporal server and Python SDK | MIT self-hosted components. Cloud plans are out of scope. [Server license](https://github.com/temporalio/temporal/blob/main/LICENSE) and [Python SDK](https://github.com/temporalio/sdk-python) |
| Monitoring | Prometheus is Apache 2.0. Grafana OSS and Tempo are AGPL and require exact-artifact review before operating or distributing a commercial stack. [Prometheus license](https://github.com/prometheus/prometheus/blob/main/LICENSE) and [Grafana licensing](https://grafana.com/licensing/) |

Select and assess the exact S3-compatible storage, MCP SDK, Grafana stack and model artifacts before pinning them. Review bundled dependencies, distribution obligations and employer approvals. Project licensing remains an owner decision.
