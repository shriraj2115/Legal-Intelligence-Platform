# Enterprise boundaries

## Tenant persistence and private documents

Use shared PostgreSQL with a narrow runtime role, a separate migration owner, composite tenant/matter keys and RLS policies with transaction-local actor and tenant context. Test pooled reuse, transaction rollback, concurrent revocation and maintenance roles. Dedicated databases remain an enterprise option on the same persistence interfaces.

The application checks the organization, matter assignment and document permission before reading or issuing an upload handle. Generate opaque object keys within a tenant and matter prefix. Keep quarantine and active objects private and use short-lived, method-bound access. Validate file type, maximum size and checksum, then scan and promote idempotently. Keep original evidence immutable. Separate access and ingestion identities and keep URLs and content out of logs. Verify deletion, restore and cross-tenant access before enabling uploads with real data.

## Durable execution

After authorized upload, commit a job and outbox record together. Start a Temporal workflow with a stable organization-scoped job key and return the job ID. Use task queues for each workload only as it requires independent scale. Pass scoped references, keep case text in application storage, reauthorize at activity time and before publishing results, and limit activity side effects with idempotency keys. Use bounded retry/timeouts, explicit failure and cancellation, and versioned human-approval transitions. Application status routes authorize jobs separately from Temporal administration.

## API and MCP

REST and a dedicated MCP adapter use the same application services and repository permissions. Begin MCP with one read-only synthetic matter lookup, JSON schemas, its own token audience and explicit scope. Check authorization per call, and audit outcome metadata. Keep MCP, identity admin routes, metrics, storage and workflow administration out of the API Gateway until each surface has an explicit exposure policy. Deny writes by default. For REST writes, add stable idempotency keys before automated retries.

## Model execution and usage

Accept a versioned task request with tenant, matter, provenance refs, prompt version, approved provider/model and budgets. Validate classification before routing or fallback. Add a deterministic mock before enabling any provider. Validate structured responses and enforce bounded retries, timeouts and tenant concurrency ceilings. Persist idempotent usage events with execution ID, tenant and price version, token units, estimated charge and later reconciliation. Track API usage similarly by bounded operation class and result, without request bodies. Bill from the ledger. Keep operational metrics aggregate and omit tenant, user and matter labels. Platform admins see usage summaries without private matter access.

## Legal verification and scale

Keep original evidence and source anchors separate from summaries and claims. Resolve the source and exact passage, record date and jurisdiction applicability, test proposition support and contradictory evidence, and surface unsupported material as requiring review or inconclusive. Retain versioned provenance and require human approval before verified export. Compare against annotated held-out synthetic fixtures before making performance claims.

Scale stateless API replicas behind Traefik and task workers independently. Constrain pools, backlogs, per-tenant quotas and timeouts before load tests. Establish baselines for latency, errors and noisy neighbors before setting SLOs or adopting extra data services. Keep OTel collectors and Prometheus internal. Provision Grafana from committed dashboards after proving OTLP delivery. Add Tempo, Loki and Alertmanager when their signals serve defined operational responses.
