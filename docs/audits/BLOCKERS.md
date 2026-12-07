# Open blockers

1. **Mandatory container verification.** Docker and Podman are unavailable. Image build, Compose runtime, Traefik enforcement, persistent-volume behavior and configured CI execution remain unverified.
2. **Private-data database boundary.** Current synthetic SQL uses a schema owner. Implement a distinct non-owner role, RLS and pool-reuse tests before ingesting private files.
3. **Staging and live-data readiness.** Immediate token revocation, TLS, production identity profiles, backup/restore, restricted storage, retention and counsel approval remain open.
4. **Coverage depth.** Responsive accessibility review, multi-organization switching and authenticated multi-tenant load baselines are incomplete. No performance or accessibility certification is supported.

MCP, model execution, legal verification, Temporal and full observability stacks are future implementation milestones, with no runtime claims.
