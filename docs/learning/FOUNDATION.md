# Learn the foundation

Trace a browser call from the Vite proxy to FastAPI. OAuth authorizes token issuance for the client and OIDC gives it a signed identity. Keycloak holds credentials and the API independently verifies each access token using public keys. Explain how PKCE binds the code exchange to the initiating client, and how a backend-for-frontend could hold tokens server-side.

Read the SQL joins in apps/api/matters.py. Authentication supplies a subject. Membership scopes tenant access and assignment narrows resources further. A composite foreign key prevents assigning a matter with a membership from another organization. A transaction commits the matter, assignment and audit row as one unit. In an interview, explain the trade-off between scoped queries and row-level security, and how to combine both with narrowly privileged roles.

Run pytest to inspect identity rejection. Run the browser regression to trace a successful login, an authorized write and denied access as the other organization. Inspect the migration with offline SQL, then inspect the deployed schema with psql. Compare liveness (process responds) and readiness (expected database revision available).
