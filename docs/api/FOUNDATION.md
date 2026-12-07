# API foundation

All private routes require a Keycloak access token under the Authorization bearer header. The organization in the path is verified against the authenticated subject's membership. A missing or inaccessible matter returns the same 404 response.

| Method | Route | Result |
|---|---|---|
| GET | /health/live | Process liveness |
| GET | /health/ready | Expected migration revision is reachable |
| GET | /api/v1/organizations | Current memberships |
| GET | /api/v1/organizations/{org}/matters | Up to 100 assigned matters |
| GET | /api/v1/organizations/{org}/matters/{matter} | Assigned matter |
| POST | /api/v1/organizations/{org}/matters | Advocate creates an assigned matter |

Matter titles are trimmed and constrained to 1–150 characters. Expected errors return a code, safe detail, request ID and retryability. Authentication failure returns 401 with a Bearer challenge. Role denial for a current member returns 403. The server generates the X-Request-ID header and marks responses no-store. OpenAPI is available at /docs.

Add pagination and filtering before operating on larger matter collections. Add mutation idempotency before automatic retries. Any future asynchronous operation must return an authorized job identifier.
