# Current task

The master audit verified the native synthetic path and left mandatory container checks unverified. See [final verification](../docs/audits/FINAL_VERIFICATION.md).

Verify the opt-in Docker API and Traefik profile with the existing browser isolation regression. The containerized test should confirm an authorized matter write/read, cross-tenant denial, a blocked internal health route and the request size limit. The native baseline is already verified.

After the edge gate, implement least-privilege PostgreSQL roles and revocation coverage. Then establish a private storage adapter and a synthetic Temporal ingestion job. See the [backlog](../docs/project-management/BACKLOG.md) and [latest handoff](SESSION_HANDOFF.md).
