# Threat model

Assets include credentials, case content, findings, memberships, tenant-private indexes and immutable source references. Trust boundaries include browser to identity service, browser to API, API to database, and later workers, object storage and providers. Assume malicious tenants, stolen sessions, compromised dependencies and untrusted uploads.

| Threat | Present control | Required before applicable exposure |
|---|---|---|
| Broken access control, IDOR, privilege escalation | Per-request membership and assignment queries, no public role writes, composite foreign keys | Least-privilege DB roles, evaluate RLS, test permission revocation and every storage/search/job path |
| SQL injection and XSS | Parameterized SQL and React text rendering | CSP, reviewed Markdown/rendering pipeline, contextual encoding |
| Token theft, session hijacking and CSRF | PKCE, in-memory tokens, RS256 signature and issuer/audience/expiry/type checks, no API cookie auth, loopback services | HTTPS, production IdP profiles, revocation, token refresh policy, MFA and CSRF controls if using cookies |
| Sensitive logs and storage | Creation audit stores IDs and action, API hides database parameters and validation payloads | Restricted audit retention, access logging, encryption, rotation, backup/restore and deletion tests |
| Malicious uploads, SSRF, decompression bombs | Uploads and parsing outside current scope, configured JWKS endpoint | Quarantine, type/size checks, isolated parsers, controlled egress and malware scan |
| Prompt injection and unauthorized tool execution | No model or model tools configured | Strict schemas, tool allowlists, bounded execution and reviewer approval |
| Denial of service | IdP brute-force protection, bounded list, token size and JWKS timeout | API body/rate/concurrency limits, key-fetch controls and backpressure |
| Supply-chain compromise | Dependency resolution and lockfiles, CI audit path | Pin container digests and CI references, patch policy and repeat scans |

Use OWASP ASVS as the verification baseline and define security owner, incident response, escalation and recovery before private pilot. [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)
