# Environment boundaries

Development binds the Vite, API, Keycloak and PostgreSQL services to loopback. Compose provisions only local dependencies. Keycloak start-dev uses disposable identity storage. PostgreSQL persists only local synthetic state. Credential generation overwrites no existing .env.

Test uses independent generated credentials and seeded fixtures in an ephemeral CI runner. The browser test uses actual realm login. Docker Compose and browser infrastructure are required for the standard workflow.

Staging and production profiles are deferred. They require separate databases and issuers, TLS and secret management, locked egress, durable identity storage, alerting, encryption, scoped service credentials and verified recovery. Deploy a production frontend with an approved issuer configuration and a same-origin API proxy, or review a backend-for-frontend design. Production logging should carry request IDs, endpoint templates, result classes and timing without tokens or private content. Use OpenTelemetry-compatible spans and metrics when the worker and job model are introduced.
