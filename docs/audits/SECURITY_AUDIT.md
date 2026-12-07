# Security

Reviewed route authorization, parameterized SQL, React text rendering, OIDC validation, trusted JWKS configuration, bearer use without ambient API cookies, private localhost bindings, secret exclusions, container configuration and telemetry redaction. No cross-tenant exposure was observed in the implemented interface tests.

| Severity | Finding | Disposition |
|---|---|---|
| High before private data | API database identity owns the local schema. No RLS. Raw access as this role can read all tenants. | Synthetic-only retained. Dedicated runtime identity and RLS remain explicit release blockers. |
| Medium | Broad PyJWT version range did not guarantee supported refresh controls. Empty key identifiers reached the lookup. | Tightened minimum, use library cooldown and reject malformed identifiers before lookup. |
| Medium before external use | Access tokens can outlive browser logout up to their remaining lifetime. Local TLS and distributed abuse controls are absent. | Existing short lifetime and development-only scope. Staging requires explicit revocation and edge controls. |
| Low | REST OpenAPI advertised a generic validation response instead of the actual request-ID envelope. | Added response schema declarations and a contract test. |

File ingestion and model attack surfaces are planned. Dependency and secret scanning results are in [test execution](TEST_EXECUTION_REPORT.md).
