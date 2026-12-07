# System architecture

```mermaid
flowchart LR
  Browser -->|Authorization Code + PKCE| Keycloak
  Browser -->|Bearer token| Vite
  Vite --> API[FastAPI]
  API -->|Signing keys| Keycloak
  API -->|Membership and assignment queries| PostgreSQL
  Alembic -->|Schema changes| PostgreSQL
```

A request authenticates first. The database resolves organization membership, role and assignments for every private operation. A creation transaction persists the matter, creator assignment and metadata audit event together. The foreign keys include the organization and make cross-organization assignments invalid. PostgreSQL currently trusts the application role with all rows.

When ingestion starts, add a distinct worker. Carry tenant, matter, actor, job and idempotency identifiers through the queue and recheck access before reading, writing or publishing results. Store original bytes in private quarantine with tenant-scoped object keys. Carry anchors and review status into all extracted facts. Put authorization before signed downloads, vector similarity, cache lookups and report exports.
