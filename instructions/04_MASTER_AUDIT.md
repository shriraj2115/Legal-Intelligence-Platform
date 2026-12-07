# MASTER ENGINEERING AUDIT, VERIFICATION AND SELF-CORRECTION

Act as an independent Principal Software Architect, Cybersecurity Auditor, Senior QA Engineer, DevOps Engineer, AI Reliability Engineer and Enterprise Architecture Reviewer.

Your responsibility is to comprehensively audit, verify, correct and validate the entire Legal Intelligence Platform workspace.

Do not assume that previous implementations are correct, complete, secure or functional.

## 1. Requirements verification

Read and understand:

- Indian_Litigation_Intelligence_Blueprint.md
- instructions/01_PROJECT_VISION.md
- instructions/02_MASTER_ENGINEERING.md
- instructions/03_ENTERPRISE_ARCHITECTURE.md
- AGENTS.md
- All relevant Architecture Decision Records
- All persistent agent context files
- Project roadmap and current milestone
- Existing implementation and test reports

Create a requirements traceability matrix mapping every applicable requirement to:

- Implementation location
- Implementation status
- Test coverage
- Verification evidence
- Identified defects
- Remediation status

Distinguish current milestone requirements from future roadmap requirements.

## 2. Repository and architecture audit

Verify:

- Professional monorepo structure.
- Separation of responsibilities.
- Modular architecture.
- Maintainable and reusable code.
- Correct dependency management.
- Absence of unnecessary duplicate implementations.
- Absence of circular dependencies.
- Consistent naming conventions.
- Future scalability boundaries.
- Appropriate separation between frontend, backend, workers, infrastructure, AI services and research.
- Preservation of original project instructions.
- Absence of misleading or unnecessary placeholder functionality.

Identify architectural inconsistencies and correct them without introducing unnecessary complexity.

## 3. Authentication and authorization audit

Verify:

- Secure identity-provider integration.
- Login and logout flows.
- Session security.
- Token signature validation.
- Token expiration validation.
- Issuer and audience validation.
- Role-Based Access Control.
- Resource-level authorization.
- Organization membership verification.
- Matter-specific access permissions.
- Administrative privilege restrictions.
- Deny-by-default policies.
- Unauthorized access rejection.
- Protection against privilege escalation.
- Protection against insecure direct object references.
- Secure session revocation where implemented.

Ensure that frontend route protection is not the only authorization mechanism.

## 4. Multi-tenant isolation audit

Verify tenant isolation across:

- PostgreSQL.
- Row-Level Security policies.
- Database connection pooling.
- REST APIs.
- MCP tools.
- Object storage.
- Vector search.
- Keyword search.
- Redis.
- Background workers.
- Temporal workflows.
- Agent context.
- Reports.
- Audit logs.
- Usage records.
- Administrative interfaces.

Create and execute cross-tenant access tests.

Test whether Organization A can access, modify, discover, retrieve, export or indirectly infer Organization B's confidential information.

Verify that privileged database accounts do not unintentionally bypass tenant isolation.

Treat any confirmed cross-tenant data exposure as a critical defect.

## 5. Database audit

Verify:

- Database schemas.
- Migration integrity.
- Primary and foreign keys.
- Tenant relationships.
- Composite constraints.
- Indexes.
- Transaction management.
- Database permissions.
- Connection pooling.
- Query safety.
- Data integrity.
- Deletion behavior.
- Migration reproducibility.
- Backup and restoration procedures where applicable.

Check whether the architecture can support future growth without unnecessary database fragmentation.

## 6. REST API and API Gateway audit

Verify:

- Versioned API architecture.
- OpenAPI specification accuracy.
- Request and response validation.
- Authentication enforcement.
- Authorization enforcement.
- Consistent error handling.
- Pagination.
- Rate limiting.
- Idempotency.
- Request correlation identifiers.
- API usage tracking.
- Gateway routing.
- Load balancing configuration.
- Security headers.
- Request size limits.
- Timeout configuration.
- CORS.
- CSRF protection where applicable.
- Internal service exposure restrictions.

Ensure that no sensitive internal endpoints are unintentionally exposed publicly.

## 7. MCP audit

Verify:

- MCP protocol compatibility.
- Correct tool definitions.
- Tool input and output schemas.
- Authentication.
- Token audience validation.
- Tool scopes.
- Resource permissions.
- Tenant isolation.
- Tool execution timeouts.
- Audit logging.
- Error handling.
- Rate limiting.
- Tool result validation.
- Protection against prompt injection.
- Shared business logic with REST APIs.
- Absence of unrestricted database, filesystem or command execution tools.

Execute actual MCP protocol and tool invocation tests for implemented functionality.

Do not claim future MCP tools are implemented when only their interfaces or documentation exist.

## 8. AI Gateway and hallucination mitigation audit

Verify:

- Model provider independence.
- Structured output validation.
- Prompt versioning.
- Model versioning.
- Provider configuration.
- Approved provider restrictions.
- Token consumption tracking.
- Cost attribution.
- Retry limits.
- Timeouts.
- Fallback restrictions.
- Context-window management.
- Citation verification.
- Evidence provenance.
- Unsupported assertion handling.
- Abstention mechanisms.
- Human approval requirements.
- Confidential information protection.

Test adversarial inputs, fabricated citations, unsupported legal claims and malicious document instructions wherever the corresponding pipeline is implemented.

Ensure that generated summaries are not treated as original evidence.

Ensure that no AI-generated legal assertion is falsely presented as verified.

Do not claim that hallucinations have been eliminated.

## 9. Durable workflow audit

Verify Temporal and background workflow implementations for:

- Workflow persistence.
- Task queues.
- Worker isolation.
- Retry policies.
- Idempotent activities.
- Failure recovery.
- Cancellation.
- Timeouts.
- Human approval workflows.
- Tenant context propagation.
- Workflow versioning.
- Concurrency restrictions.
- Job status accuracy.
- Confidential payload handling.
- Recovery after process interruption.

Execute failure and recovery tests for implemented workflows.

## 10. Docker and infrastructure audit

Verify:

- Dockerfiles.
- Docker Compose configurations.
- Service dependencies.
- Container health checks.
- Persistent volumes.
- Internal networks.
- Environment variables.
- Secret handling.
- Resource limits.
- Graceful shutdown.
- Container restart behavior.
- Stateless application architecture.
- Worker scalability.
- Database persistence.
- Infrastructure reproducibility.
- Development and production configuration separation.

Validate configuration syntax and build the relevant containers.

Start the required services where the environment permits.

Verify that the implemented services communicate successfully.

Do not expose infrastructure services publicly or introduce insecure production defaults.

## 11. Observability and monitoring audit

Verify implemented integrations involving:

- OpenTelemetry.
- Prometheus.
- Grafana.
- Loki.
- Tempo.
- Alertmanager.
- API Gateway telemetry.
- Application metrics.
- Database metrics.
- Worker metrics.
- MCP metrics.
- AI Gateway metrics.
- Model consumption metrics.
- Container health.

Verify dashboard provisioning, metric collection and trace propagation wherever implemented.

Ensure that operational metrics accurately represent real application activity.

Ensure that confidential legal information, passwords, tokens and sensitive prompts are excluded from telemetry.

Verify that tenant-specific usage and billing information is maintained through durable application records rather than relying exclusively on monitoring metrics.

## 12. Platform administration audit

Verify implemented functionality for:

- Organization administration.
- User administration.
- Permission management.
- API consumption.
- AI consumption.
- Model usage.
- Token usage.
- Cost attribution.
- Storage usage.
- Workflow monitoring.
- Security event monitoring.
- System health.
- Audit records.

Ensure that administrative privileges do not automatically grant access to confidential legal matter contents.

Ensure all displayed statistics are derived from actual data or clearly labelled synthetic data.

## 13. Security audit

Perform applicable security checks covering:

- OWASP application security risks.
- Broken access control.
- SQL injection.
- Cross-site scripting.
- CSRF.
- SSRF.
- Prompt injection.
- Malicious document uploads.
- Hardcoded credentials.
- Exposed secrets.
- Dependency vulnerabilities.
- Unsafe container configurations.
- Cross-tenant leakage.
- Unauthorized administrative access.
- Sensitive information exposure.
- Excessive permissions.
- Denial-of-service risks.

Run available secret-scanning, dependency-scanning and static-analysis tools.

Do not introduce insecure workarounds merely to make tests pass.

Classify findings as Critical, High, Medium, Low or Informational.

Prioritize remediation according to severity.

## 14. Scalability and reliability audit

Verify that implemented architecture supports or provides documented migration paths for:

- Horizontal API scaling.
- Independent worker scaling.
- Database connection management.
- Queue backpressure.
- Concurrent tenant activity.
- Noisy-neighbor protection.
- Rate limiting.
- Resource quotas.
- Load balancing.
- Cache consistency.
- Circuit breakers.
- Service recovery.
- Disaster recovery.

Execute available synthetic load tests using k6 or the documented alternative.

Record actual latency, throughput, error rates and resource usage.

Do not fabricate capacity estimates or claim enterprise-scale performance without supporting benchmarks.

## 15. Frontend audit

Verify:

- Authentication flows.
- Protected routes.
- Organization switching.
- Permission-aware interfaces.
- Backend API integration.
- Responsive layouts.
- Accessibility.
- Loading states.
- Empty states.
- Error states.
- Form validation.
- Consistent design.
- Data correctness.
- Absence of broken navigation.
- Absence of misleading dashboards.
- Absence of hardcoded confidential information.

Execute available frontend and end-to-end tests.

## 16. Codex persistent context audit

Verify the completeness, correctness and consistency of:

- AGENTS.md
- .agent-context/INDEX.md
- .agent-context/PROJECT_STATE.md
- .agent-context/CURRENT_TASK.md
- .agent-context/SESSION_HANDOFF.md
- .agent-context/SYSTEM_MAP.md
- .agent-context/FEATURE_STATUS.md
- .agent-context/DECISIONS.md
- .agent-context/VERIFIED_FACTS.md
- .agent-context/KNOWN_ISSUES.md
- .agent-context/OPEN_QUESTIONS.md
- Module-specific context files
- Architecture Decision Records
- Project roadmap
- Progress logs

Correct stale information, conflicting instructions and inaccurate completion claims.

Ensure that a fresh coding agent can recover the current project state using repository files without requiring the original conversation.

Maintain concise context files and avoid unnecessary duplication.

Do not store credentials, confidential case data or sensitive research in exposed context files.

## 17. Research and legal integrity audit

Verify:

- Research references.
- Dataset provenance.
- Data licensing status.
- Experimental methodology.
- Legal source traceability.
- Separation of verified findings and hypotheses.
- Appropriate human review requirements.
- Honest representation of research limitations.
- Absence of fabricated benchmarks.
- Absence of unsupported patentability claims.
- Protection of confidential research.

Do not claim legal or regulatory compliance without appropriate professional verification.

## 18. Automated testing and quality gates

Execute all applicable and available:

- Backend unit tests.
- Frontend unit tests.
- Integration tests.
- End-to-end tests.
- Authentication tests.
- Authorization tests.
- Tenant isolation tests.
- REST API contract tests.
- MCP tests.
- Database migration tests.
- Security tests.
- Workflow recovery tests.
- AI evaluation tests.
- Performance tests.
- Linting.
- Type checking.
- Static analysis.
- Dependency vulnerability checks.
- Secret scanning.
- Docker configuration validation.
- Application build verification.

Record exact commands, exit codes and actual results.

Never mark an unexecuted test as passed.

Do not delete, disable, weaken or bypass meaningful tests to obtain a successful result.

## 19. Autonomous remediation loop

For every identified defect:

1. Investigate the root cause.
2. Determine its severity.
3. Identify the appropriate correction.
4. Implement the correction.
5. Add or improve regression tests.
6. Execute relevant tests.
7. Verify the correction.
8. Update documentation.
9. Record remediation evidence.
10. Re-audit affected components.

Repeat this process until all safely remediable defects within the current milestone have been addressed.

Do not stop after merely identifying problems.

Do not perform destructive operations, incur charges, change licensing, deploy publicly or expose confidential information without explicit authorization.

If an issue cannot be resolved because of missing infrastructure, credentials, permissions or other prerequisites, record it as an unresolved blocker.

## 20. Audit documentation

Create and maintain:

```text
docs/audits/
    AUDIT_SUMMARY.md
    REQUIREMENTS_TRACEABILITY_MATRIX.md
    ARCHITECTURE_AUDIT.md
    SECURITY_AUDIT.md
    AUTHENTICATION_AUDIT.md
    AUTHORIZATION_AUDIT.md
    TENANT_ISOLATION_AUDIT.md
    DATABASE_AUDIT.md
    API_AUDIT.md
    MCP_AUDIT.md
    AI_RELIABILITY_AUDIT.md
    INFRASTRUCTURE_AUDIT.md
    OBSERVABILITY_AUDIT.md
    CONTEXT_MANAGEMENT_AUDIT.md
    PERFORMANCE_AUDIT.md
    TEST_EXECUTION_REPORT.md
    REMEDIATION_LOG.md
    RELEASE_READINESS.md
    BLOCKERS.md
    FINAL_VERIFICATION.md
```

Store detailed findings, implementation evidence, executed commands, failures, corrections and limitations inside these files rather than printing lengthy reports in the conversation.

Update the persistent project context with the final verified status.

## 21. Final acceptance gate

Before declaring completion, verify that:

- All applicable current milestone requirements have been audited.
- All safely remediable defects have been corrected.
- No known unresolved Critical or High security findings remain within the completed scope.
- Mandatory tests have been executed and passed.
- Tenant isolation has been demonstrated for implemented interfaces.
- Authentication and authorization have been verified.
- Implemented application services function as documented.
- Audit documentation is complete.
- Persistent Codex context is accurate.
- No fabricated completion claims exist.
- Future roadmap features are clearly distinguished from completed functionality.
- Remaining limitations are accurately documented.

Do not interpret successful compilation, container startup or passing unit tests alone as proof of complete system correctness.

## 22. Final response instructions

Perform the actual audit and remediation inside the workspace.

Do not provide a lengthy conversational explanation.

Keep all detailed findings in docs/audits/.

Your final conversational response must contain exactly ONE line.

If every applicable acceptance criterion is genuinely satisfied, respond:

AUDIT PASSED — All current-scope requirements implemented, verified, tested and documented successfully.

If any acceptance criterion remains incomplete or blocked, respond:

AUDIT INCOMPLETE — [Number] unresolved issues remain; see docs/audits/BLOCKERS.md and FINAL_VERIFICATION.md.

If required verification could not be executed, respond:

AUDIT UNVERIFIED — Mandatory verification could not be completed; see docs/audits/FINAL_VERIFICATION.md.

Never return AUDIT PASSED solely because I requested a successful completion message.

Begin the comprehensive audit and self-correction process now.