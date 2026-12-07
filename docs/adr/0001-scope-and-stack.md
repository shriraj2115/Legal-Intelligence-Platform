# ADR 0001 · Synthetic local foundation

**Status** Accepted for Phase 1.

Build the smallest verifiable slice around two synthetic law firms. The browser uses React and Vite, with a same-origin development proxy to FastAPI. PostgreSQL persists memberships, assignments and matters. Alembic owns schema changes. Keep membership provisioning operator-only until invitation and revocation flows can be reviewed.

Use Keycloak locally because it supports self-hosted OIDC and keeps password handling out of the application. Hosted Auth0, Clerk and Supabase Auth remain options when account, pricing and data processing terms can be evaluated. The SPA uses Authorization Code with S256 PKCE and in-memory tokens, with short access-token lifetime. Evaluate a backend-for-frontend with secure cookies and explicit CSRF controls before staging, for centralized session revocation and reduced browser token exposure. The same-origin proxy avoids enabling API CORS.

Scope database operations through application queries and enforce tenant consistency with composite foreign keys. Add separate migration/runtime roles and evaluate PostgreSQL row-level security before confidential data. Store one issuer's subject as the local identity key. Multi-issuer support requires an explicit identity migration.

Defer Redis, workers, S3, pgvector and document parsers until their first applicable phase. Defer Tailwind, Router and Query until UI complexity warrants them. The application uses neutral handcrafted CSS and native controls for the single view.

References [Keycloak JavaScript adapter](https://www.keycloak.org/securing-apps/javascript-adapter) and [Keycloak administration](https://www.keycloak.org/docs/latest/server_admin/).
