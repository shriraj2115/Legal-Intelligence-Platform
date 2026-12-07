# Remediation

- Hardened local JWT key lookup with bounded key identifiers and a dependency-supported refresh cooldown. Kept strict JWT claim validation and locked PyJWT.
- Corrected the OpenAPI contract for private errors and added a schema regression.
- Added PostgreSQL membership-removal coverage and extended Playwright to cover sign-out and an actual fresh login prompt.
- Added a repeatable native liveness baseline and refreshed project state, blockers and evidence indexes.
- Remaining gaps are in [BLOCKERS.md](BLOCKERS.md); no infrastructure was provisioned externally.
