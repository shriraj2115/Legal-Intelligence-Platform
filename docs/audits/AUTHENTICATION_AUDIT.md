# Authentication

Keycloak is the trusted issuer for this local realm. Browser uses Authorization Code with S256 PKCE and holds tokens in memory. The API checks RS256 signature, issuer, audience, expiry, issued-at, authorized client, type and subject. Token length and key ID length are bounded. PyJWT enforces a 30-second refresh cooldown for unknown keys. Key rotation across IdP configurations was not independently exercised. Browser logout is distinct from immediate access-token revocation. See [test execution](TEST_EXECUTION_REPORT.md).
