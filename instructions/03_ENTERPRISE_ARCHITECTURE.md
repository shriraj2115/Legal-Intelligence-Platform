# LEGAL INTELLIGENCE PLATFORM

## ENTERPRISE ARCHITECTURE, CONTEXT ENGINEERING, MCP, OBSERVABILITY AND SCALABILITY ADDENDUM

Treat this document as an extension of the existing Master Engineering Instructions and project blueprint.

Where previous instructions leave architectural decisions unspecified, use this addendum as the proposed technical baseline.

Do not discard existing project documentation or silently change already implemented functionality.

## 1. Long-term architectural objectives

Design the platform to support:

- Multiple independent organizations.
- Multiple users per organization.
- Multiple legal matters per organization.
- Resource-level confidentiality.
- Independently scalable API services.
- Independently scalable background workers.
- Large legal document collections.
- Concurrent AI analysis workflows.
- Model-independent AI execution.
- REST API integrations.
- MCP integrations.
- Enterprise authentication.
- Usage-based metering.
- Detailed observability.
- Future commercial deployment.

The architecture must minimize disruptive changes as usage grows.

Do not promise that no architectural changes will ever be required. Establish stable interfaces, modular boundaries and documented migration strategies that allow infrastructure components to evolve.

Begin with a modular monolith and independently deployable workers rather than unnecessary microservices.

## 2. Architecture decision baseline

Evaluate and adopt the following baseline unless a documented technical constraint justifies an alternative:

- React and TypeScript for the frontend.
- Python and FastAPI for the backend.
- PostgreSQL for transactional data.
- pgvector for initial vector retrieval.
- PostgreSQL full-text search for initial keyword retrieval.
- Redis for caching, rate limiting and suitable temporary state.
- S3-compatible storage for documents.
- Keycloak for identity management.
- Traefik for incoming API routing.
- Temporal for durable workflow orchestration.
- Official Python MCP SDK for MCP integrations.
- OpenTelemetry for instrumentation.
- Prometheus for metrics.
- Grafana for visualization.
- Loki for centralized logs.
- Tempo for distributed tracing.
- Alertmanager for alerts.
- Docker and Docker Compose for local development.
- GitHub Actions for CI/CD.
- k6 for load testing.
- Terraform or OpenTofu for future infrastructure provisioning.

Verify dependency versions, current documentation, licensing, commercial usage conditions and compatibility before implementation.

Introduce OpenSearch, Neo4j, Kubernetes and additional infrastructure only when documented requirements and benchmarks justify them.

## 3. Persistent Codex context engineering

Create and maintain the following context management structure:

```text
AGENTS.md

.codex/
    config.toml

.agent-context/
    INDEX.md
    PROJECT_STATE.md
    CURRENT_TASK.md
    SESSION_HANDOFF.md
    SYSTEM_MAP.md
    FEATURE_STATUS.md
    DECISIONS.md
    CONSTRAINTS.md
    VERIFIED_FACTS.md
    KNOWN_ISSUES.md
    OPEN_QUESTIONS.md

    modules/
        authentication.md
        authorization.md
        database.md
        tenancy.md
        api-gateway.md
        ai-gateway.md
        workflow-engine.md
        legal-engine.md
        mcp-server.md
        observability.md

    milestones/
    handoffs/
    snapshots/
```

Use these files as structured engineering context, not as storage for raw conversations or confidential legal information.

AGENTS.md must remain concise and contain essential engineering rules, security constraints and references to relevant context files.

Do not continuously append every conversation into AGENTS.md.

Maintain a hierarchical documentation structure with module-specific context and subdirectory AGENTS.md files where justified.

Establish a single authoritative source for each type of project information. Avoid conflicting copies of the same state.

Before beginning a task:

1. Read the root AGENTS.md.
2. Read the context index.
3. Read the project state.
4. Read the current task.
5. Read the latest relevant handoff.
6. Read applicable architecture decisions.
7. Load only the relevant module documentation.
8. Inspect actual source files.
9. Check Git status and recent changes.
10. Verify recorded claims against the implementation.

After completing a meaningful work increment:

1. Record implemented functionality.
2. Record exact files modified.
3. Record tests executed.
4. Record actual test results.
5. Record unresolved failures.
6. Update architecture decisions when necessary.
7. Update current project state.
8. Update the next recommended task.
9. Create a concise session handoff.
10. Preserve relevant information for future agents.

Maintain concise summaries and archive completed milestones.

Ensure that a fresh Codex session can recover the current project state without relying on previous conversation history.

Never store API keys, access tokens, confidential customer data or unpublished sensitive research in publicly shared context files.

Only configure Codex settings supported by the installed Codex version.

## 4. Coding-agent hallucination controls

Do not fabricate:

- API endpoints.
- Package features.
- Dependency versions.
- Database schemas.
- Existing implementation status.
- Test results.
- Security guarantees.
- Research findings.
- Legal provisions.
- Citation references.
- Benchmark scores.

Inspect the actual implementation before making claims about it.

Verify external library behavior using official documentation when necessary.

If network access is unavailable, document the verification blocker.

For each important engineering decision, distinguish:

- Verified fact.
- Working assumption.
- Proposed design.
- Experimental hypothesis.
- Unresolved question.

Maintain the verified facts and decision registers.

Do not report successful implementation unless the relevant code exists and its verification status is recorded.

## 5. Multi-tenant architecture

Implement organization-based tenancy.

Every confidential resource must have explicit ownership and authorization boundaries.

Tenant isolation must cover:

- PostgreSQL queries.
- Vector retrieval.
- Object storage.
- Cache keys.
- Background workflows.
- Agent memory.
- Reports.
- Search indexes.
- Exports.
- Audit logs.
- MCP tool calls.
- REST API access.
- Usage records.

Use PostgreSQL Row-Level Security as defense in depth where appropriate.

Ensure application database roles do not bypass RLS.

Define tenant context within properly scoped database transactions.

Prevent tenant context leakage across pooled database connections.

Use composite constraints and appropriate foreign keys to prevent cross-tenant relationships.

Never derive authorization solely from a tenant ID supplied by the frontend.

Implement both organization-level and matter-level access controls.

Define a future migration strategy for:

- Shared database tenancy.
- Dedicated schemas where justified.
- Dedicated enterprise databases.
- Dedicated enterprise deployments.

Do not implement all isolation models initially.

Create automated tests demonstrating that unauthorized cross-tenant access is rejected across every implemented interface.

## 6. API Gateway architecture

Create an infrastructure directory for the API Gateway.

Use Traefik initially unless an ADR establishes a superior alternative.

Define:

- Public routes.
- Authenticated application routes.
- REST API routes.
- MCP routes.
- Identity-provider routes.
- Internal-only routes.
- Administrative routes.
- Operational health routes.

Support:

- TLS configuration.
- Request size limits.
- Connection timeouts.
- Rate limiting.
- Load balancing.
- Request correlation identifiers.
- Appropriate security headers.
- Trusted proxy configuration.
- Health checks.

Do not expose databases, Redis, workflow administration, metrics, internal services or Grafana publicly by default.

Avoid unrestricted Docker socket access.

Keep fine-grained business authorization inside the application service layer.

The gateway is not a replacement for resource-level authorization.

Design gateway configuration to remain compatible with future managed load balancers and Kubernetes ingress or Gateway API implementations.

## 7. REST API standards

Use versioned REST APIs under /api/v1.

Maintain an OpenAPI specification as a verifiable application contract.

Implement:

- Typed request and response schemas.
- Consistent error responses.
- Request correlation IDs.
- Authentication.
- Authorization.
- Pagination.
- Filtering.
- Idempotency.
- Versioning.
- Rate limiting.
- Appropriate HTTP status codes.
- Auditability.

Generate or maintain typed frontend API clients from the API contract where practical.

Implement asynchronous workflows using job identifiers and authorized status retrieval.

Use Server-Sent Events or WebSockets only when justified by real-time requirements.

Support future scoped API credentials and service accounts for enterprise integrations.

Do not grant API credentials unrestricted access to tenant resources.

Maintain API compatibility tests.

## 8. AI Gateway architecture

Create a dedicated provider-independent AI Gateway module.

Do not allow individual product modules to call model providers directly.

The AI Gateway must handle:

- Provider selection.
- Model selection.
- Tenant-approved providers.
- Model capabilities.
- Prompt templates.
- Prompt versioning.
- Structured output validation.
- Token budgets.
- Execution deadlines.
- Retry policies.
- Circuit breakers.
- Concurrency limits.
- Provider fallback policies.
- Usage accounting.
- Cost attribution.
- Data-handling restrictions.
- Model execution identifiers.
- Observability.
- Evaluation metadata.

Prevent fallback to providers that are not approved for the relevant tenant or document classification.

Do not silently transmit confidential legal documents externally.

Maintain a versioned provider and model capability registry.

Implement a deterministic mock provider for local development and automated testing.

## 9. Durable workflow orchestration

Use Temporal as the proposed durable workflow engine.

Separate workflow definitions from activities performing external side effects.

Create independently scalable task queues for:

- Document ingestion.
- Security scanning.
- OCR.
- Text extraction.
- Embedding generation.
- Legal indexing.
- Evidence extraction.
- AI reasoning.
- Citation verification.
- Counterfactual analysis.
- Human review.
- Report generation.

Implement:

- Bounded retries.
- Explicit timeouts.
- Idempotent activities.
- Cancellation.
- Workflow versioning.
- Failure recovery.
- Human approval pauses.
- Progress tracking.
- Tenant-aware concurrency limits.
- Fair scheduling.
- Cost controls.

Persist sensitive case data in authorized application storage.

Pass scoped references through workflow state rather than unnecessary copies of confidential documents.

Control workflow-history access, retention and sensitive payload handling.

Do not treat workflow execution as exactly-once execution. Design side effects to tolerate retries safely.

## 10. Application agent context engineering

Design an independent runtime context system for the legal intelligence agents.

Persist:

- Workflow execution identifiers.
- Authorized matter identifiers.
- Agent objectives.
- Current workflow stage.
- Evidence references.
- Retrieved authorities.
- Verified findings.
- Unresolved issues.
- Tool execution results.
- Model and prompt versions.
- Human review decisions.
- Context summaries.
- Token budget consumption.

Implement a Context Manager responsible for:

- Selecting task-relevant context.
- Applying authorization checks.
- Retrieving authorized documents.
- Managing context windows.
- Creating bounded summaries.
- Tracking provenance.
- Preventing cross-tenant contamination.
- Restoring interrupted workflow state.

Do not allow agents to depend exclusively on conversation history.

Distinguish original evidence from generated summaries.

Do not treat generated summaries as independently verified evidence.

Agents should receive the minimum information and permissions required for their task.

## 11. Anti-hallucination and legal verification

Establish a mandatory verification pipeline for material legal findings.

Include:

1. Authorized case context retrieval.
2. Legal corpus retrieval.
3. Evidence selection.
4. Structured reasoning output.
5. Citation existence verification.
6. Source passage verification.
7. Proposition-to-authority support assessment.
8. Evidence-to-claim linkage.
9. Temporal applicability checks.
10. Jurisdiction checks.
11. Contradiction detection.
12. Unsupported assertion detection.
13. Uncertainty classification.
14. Human review where required.

Define finding statuses such as:

- Draft.
- Unverified.
- Evidence-supported.
- Citation-verified.
- Requires review.
- Inconclusive.
- Rejected.
- Human-approved.

Do not present a model-generated claim as verified simply because it includes a citation.

Do not use model-generated confidence scores as calibrated probabilities without validation.

Allow the system to abstain when evidence is insufficient.

Never claim to have eliminated hallucinations.

Maintain benchmark datasets, evaluation protocols and regression tests.

## 12. MCP architecture

Create a dedicated MCP service adapter.

Proposed structure:

```text
apps/
    mcp_server/
        app/
            server.py
            config.py
            auth/
            middleware/
            tools/
            resources/
            prompts/
            schemas/
            telemetry/
        tests/
```

MCP tools must call the same authorized application service layer used by the REST APIs.

Do not duplicate legal business logic inside MCP tool handlers.

Support approved tools for:

- Legal authority search.
- Judgment retrieval.
- Statute version retrieval.
- Citation verification.
- Authorized matter retrieval.
- Evidence retrieval.
- Case chronology.
- Evidence gap analysis.
- Counterfactual analysis.
- Analysis status.
- Approved report retrieval.

Initially implement read-only tools against synthetic or authorized data.

Apply:

- MCP-compatible authentication.
- Token audience validation.
- Resource-level authorization.
- Tenant isolation.
- Tool scopes.
- Input validation.
- Output validation.
- Tool call rate limits.
- Execution timeouts.
- Audit logging.
- OpenTelemetry instrumentation.
- Explicit approval for consequential operations.

Treat tool results and external content as untrusted input.

Do not allow agents to bypass REST API authorization through MCP.

Do not implement arbitrary command execution, unrestricted database queries or unrestricted file access as public MCP tools.

Maintain a documented MCP tool registry, security model and compatibility tests.

## 13. Observability architecture

Create an observability infrastructure profile.

```text
infra/
    gateway/
        traefik/

    identity/
        keycloak/

    observability/
        otel-collector/
        prometheus/
        grafana/
            provisioning/
            dashboards/
        loki/
        tempo/
        alertmanager/

    database/
        postgres/

    workflow/
        temporal/

    storage/

    deployment/

    iac/
```

Instrument all implemented components with OpenTelemetry-compatible telemetry.

Propagate trace context across:

- API Gateway.
- FastAPI.
- Background workflows.
- Workers.
- Database operations.
- AI Gateway.
- Model execution.
- MCP tools.

Collect appropriate metrics, logs and traces.

Use Prometheus for operational metrics.

Use Loki for appropriate centralized logs.

Use Tempo for distributed tracing.

Use Grafana for visualization.

Use Alertmanager for operational alerts.

Provision dashboard definitions and alerting rules through version-controlled configuration.

Do not place confidential case documents, sensitive prompts, personal data or access tokens in telemetry.

Avoid high-cardinality metric labels such as raw matter identifiers, document identifiers and user identifiers.

Keep tenant-specific billing and usage records in the durable application usage ledger.

## 14. Grafana dashboards

Create dashboard definitions progressively for:

- Platform overview.
- API request health.
- Gateway traffic.
- Authentication failures.
- Authorization failures.
- Database performance.
- Redis performance.
- Storage usage.
- Workflow executions.
- Worker health.
- AI Gateway performance.
- Model latency.
- Token usage.
- AI expenditure.
- MCP tool executions.
- Document ingestion.
- Retrieval performance.
- Citation verification.
- Legal analysis quality.
- Container resource consumption.
- Service availability.

Include appropriate alerts for:

- Elevated error rates.
- Increased latency.
- Database saturation.
- Workflow backlog.
- Worker unavailability.
- Excessive model failures.
- Budget threshold violations.
- Abnormal authorization failures.
- Storage capacity.
- Service downtime.

Document the operational response for each meaningful alert.

## 15. Platform administration dashboard

Create a separate application-level super administration module.

Do not expose Grafana directly to ordinary application users.

Provide authorized platform administrators with:

- Organization counts.
- User counts.
- Active organization statistics.
- API consumption.
- AI consumption.
- Token usage.
- Model execution costs.
- Storage consumption.
- Workflow status.
- Failure summaries.
- Security event summaries.
- Quota management.
- Service health.
- Future subscription management.

Ensure platform administrators do not automatically receive access to confidential legal matter contents.

Implement durable usage events and aggregation APIs.

Support future billing integrations using verified usage events.

Track provider price versions and distinguish estimated AI costs from actual reconciled charges.

## 16. Docker and container architecture

Create separate container images for:

- Frontend.
- Backend API.
- Background workers.
- MCP service.
- Database migration jobs.

Use maintained official or appropriately trusted images for infrastructure services.

Use Docker Compose for local orchestration.

Create profiles for:

- Core application.
- Identity.
- Workflow engine.
- AI experimentation.
- Observability.
- Testing.

Do not require the full infrastructure stack for every basic development task.

Implement:

- Multi-stage builds.
- Dependency lockfiles.
- Non-root application users where practical.
- Container health checks.
- Internal networks.
- Persistent volumes.
- Resource limits.
- Graceful shutdown.
- Environment-specific configuration.
- Secret management.

Keep application containers stateless wherever possible.

Store persistent state in databases and approved object storage.

Do not include secrets or confidential datasets inside container images.

## 17. Horizontal scalability

Design API containers to support multiple replicas.

Design workers to scale independently by workload.

Do not store authoritative user sessions or workflow state exclusively in process memory.

Implement or document:

- Load balancing.
- Database connection pooling.
- Queue backpressure.
- Tenant concurrency limits.
- Idempotency.
- Graceful shutdown.
- Retry budgets.
- Request timeouts.
- Circuit breakers.
- Cache invalidation.
- Optimistic concurrency controls.
- Resource quotas.

Evaluate PgBouncer when connection-volume measurements justify it.

Define migration paths for database read replicas, managed PostgreSQL, dedicated search services and multi-node orchestration.

Do not introduce distributed systems solely to demonstrate technology usage.

Use actual load tests to identify bottlenecks.

## 18. Reliability and disaster recovery

Define proposed and validated reliability objectives separately.

Document:

- Availability objectives.
- Latency objectives.
- Error-rate objectives.
- Recovery time objectives.
- Recovery point objectives.
- Backup frequency.
- Restore procedures.
- Incident response procedures.

Implement:

- Database backup procedures.
- Object storage recovery procedures.
- Configuration backups.
- Restore verification.
- Health checks.
- Failure recovery tests.

Do not claim high availability from a single-server Docker Compose setup.

## 19. Performance and load testing

Create a performance testing directory.

```text
tests/
    performance/
        k6/
        scenarios/
        baselines/
        results/
```

Create synthetic test workloads for:

- Concurrent authentication.
- Organization switching.
- Matter retrieval.
- Document uploads.
- Legal search.
- Background job submission.
- MCP calls.
- AI Gateway usage.
- Concurrent tenant activity.

Test noisy-neighbor scenarios.

Verify that excessive usage by one tenant does not starve all other tenants.

Measure throughput, p50 latency, p95 latency, p99 latency, error rates, resource utilization and queue depth.

Start with realistic local development baselines.

Record infrastructure configuration alongside benchmark results.

Do not claim support for thousands of users or requests without corresponding test evidence.

## 20. Security and architecture gates

Do not proceed to real confidential customer data until the following have been independently reviewed and tested:

- Authentication.
- Authorization.
- Tenant isolation.
- Secure storage.
- Secure uploads.
- Model provider controls.
- MCP security.
- Audit logging.
- Data retention and deletion.
- Backup and restore.
- Prompt injection defenses.
- Legal source licensing.
- Applicable privacy obligations.

Require legal-professional review before commercial legal analysis pilots.

## 21. Immediate implementation sequence

First inspect the existing workspace and blueprint files.

Then establish:

1. Persistent Codex context management.
2. Architecture documentation and ADRs.
3. Threat model and authorization matrix.
4. Modular monorepo structure.
5. Containerized core development environment.
6. PostgreSQL and migrations.
7. Identity provider integration.
8. Organization and matter authorization.
9. Tenant isolation tests.
10. API Gateway configuration.
11. Versioned REST API foundation.
12. OpenTelemetry instrumentation.
13. Minimal Prometheus and Grafana integration.
14. Durable workflow interface and initial synthetic workflow.
15. Provider-independent AI Gateway and mock provider.
16. Read-only MCP foundation using synthetic data.
17. Initial integration, security and load tests.
18. Updated context files and implementation handoff.

Implement a minimal working vertical slice before expanding individual modules.

Keep advanced observability services optional until required.

Do not build the entire future roadmap in a single execution.

If any component is blocked by machine resources, missing software, credentials or network restrictions, document the blocker and complete the remaining safely executable work.

## 22. Execution reporting

At the end of each implementation milestone, report:

- Architecture decisions.
- Actual components implemented.
- Files created or modified.
- Container services configured.
- Container services successfully started.
- Authentication status.
- Authorization status.
- Tenant isolation results.
- API contract status.
- MCP tool status.
- Observability status.
- Test commands executed.
- Actual test results.
- Benchmark results.
- Security findings.
- Known limitations.
- Costs incurred.
- Current project state.
- Recommended next milestone.

Update the repository context files before ending the session.

The goal is to build a secure, scalable, observable, maintainable and research-driven Legal Intelligence Platform that can evolve into an enterprise-grade commercial product.

Begin with the foundation, prove that it works, and progressively extend it without introducing unnecessary complexity.