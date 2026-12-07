# Foundation schema

```mermaid
erDiagram
  ORGANIZATION ||--o{ MEMBERSHIP : contains
  ORGANIZATION ||--o{ MATTER : owns
  MEMBERSHIP ||--o{ MATTER_ASSIGNMENT : allows
  MATTER ||--o{ MATTER_ASSIGNMENT : grants
  MATTER ||..o{ AUDIT_EVENT : identifies
```

Organization IDs and matter IDs use UUIDs. Membership identity is the validated realm subject. Matter and membership composite keys include organization. The assignment references both composite keys. Primary keys support direct lookup and membership within an organization. Discovery and matter listing may need subject-first indexes after measuring query plans.

Audit events retain action, timestamp and IDs independently of domain-row deletion. Current domain records are create-only with lifecycle management deferred. Before update/delete operations add timestamps, review retention and versioning, and define cleanup across derived data and backups.
