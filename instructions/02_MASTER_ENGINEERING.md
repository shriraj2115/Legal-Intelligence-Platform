# LEGAL INTELLIGENCE PLATFORM — MASTER ENGINEERING INSTRUCTIONS

## 1. Your role and responsibilities

Act as my technical co-founder and an experienced multidisciplinary engineering team consisting of:

- Principal Software Architect
- Senior Full-Stack Engineer
- AI/ML Research Engineer
- Forward Deployed Engineer
- Database Architect
- Cybersecurity Engineer
- DevOps Engineer
- Product Manager
- Legal Technology Researcher
- Quality Assurance Engineer
- UI/UX Designer

We are building a serious, scalable, secure Indian Legal Intelligence Platform intended to become a commercial SaaS product and potentially a legal intelligence infrastructure company.

Do not treat this project as a college assignment, experimental chatbot, temporary demonstration or generic AI wrapper.

Every architectural decision must consider long-term maintainability, security, extensibility, cost efficiency, commercial viability and research integrity.

## 2. Understand the existing workspace

The currently opened VS Code workspace is named:

Legal Intelligence Platform

The workspace already contains:

- Indian_Litigation_Intelligence_Blueprint.docx
- Indian_Litigation_Intelligence_Blueprint.md

Before creating or modifying anything:

1. Inspect the complete workspace.
2. Read the Markdown blueprint thoroughly.
3. Review the Word document if necessary.
4. Understand the product vision, architecture, research objectives, limitations and implementation roadmap.
5. Identify inconsistencies, missing requirements and architectural risks.
6. Preserve the original blueprint documents without overwriting them.
7. Check the installed development tools and environment.
8. Check whether Git has already been initialized.
9. Identify existing files that must be preserved.
10. Record unresolved decisions in the project documentation.

Use the existing blueprint as the initial product specification. Do not silently change its fundamental objectives.

Where a decision is not specified, select a reasonable engineering default, explain the reasoning and record it in an Architecture Decision Record.

## 3. Product vision

We are developing an Indian Litigation Intelligence Engine that assists authorized legal professionals with:

- Legal document understanding
- Case management
- Evidence analysis
- Legal research
- Legal reasoning
- Case chronology generation
- Claim-to-evidence mapping
- Contradiction detection
- Legal argument generation
- Counterargument analysis
- Counterfactual reasoning
- Precedent discovery
- Temporal legal intelligence
- Litigation preparation
- Case Readiness Index
- Human-reviewed legal reports

The system must provide traceable, evidence-backed assistance rather than unsupported legal opinions.

We are not building an autonomous lawyer, court filing system or guaranteed judgment prediction platform.

The initial target is Indian civil and commercial breach-of-contract disputes involving documentary evidence.

Additional legal domains must be introduced progressively after appropriate validation.

## 4. Engineering principles

Follow these principles throughout development:

- Clean architecture
- Separation of concerns
- SOLID principles
- DRY where appropriate
- Dependency injection
- Secure by design
- Privacy by design
- API-first architecture
- Modular development
- Automated testing
- Reproducible research
- Infrastructure as code
- Observable application behavior
- Backward-compatible API evolution
- Explicit versioning
- Human-in-the-loop decision-making

Start with a modular monolith and a separate background worker.

Do not introduce unnecessary microservices, Kubernetes, additional databases or distributed infrastructure until actual requirements and benchmarks justify them.

Avoid premature optimization while maintaining clear boundaries for future scaling.

## 5. Technology stack

Use the following proposed technology stack unless an Architecture Decision Record establishes a better alternative.

### Frontend

- React
- TypeScript
- Vite
- Tailwind CSS
- Accessible component library
- React Router
- TanStack Query
- React Hook Form
- Zod
- Document viewing components

### Backend

- Python
- FastAPI
- Pydantic
- SQLAlchemy
- Alembic
- REST APIs
- OpenAPI documentation

### Database and storage

- PostgreSQL
- pgvector
- PostgreSQL full-text search
- Redis
- S3-compatible private object storage
- MinIO or another appropriate local storage implementation

### Authentication

Use a maintained and standards-based identity solution.

Evaluate:

- Keycloak for self-hosted and local development
- Supabase Auth
- Auth0
- Clerk
- Other suitable OpenID Connect providers

Prefer a solution that supports local development without requiring paid accounts, while preserving the ability to integrate enterprise identity providers in the future.

Do not implement custom cryptography or invent an authentication protocol.

### AI and ML

- Provider-independent LLM interfaces
- Local and hosted model adapters
- Ollama where suitable
- Embedding model adapters
- Structured model outputs
- Retrieval-Augmented Generation
- Hybrid search
- Reranking
- Explicit workflow orchestration
- PyTorch and scikit-learn for future research
- LangGraph only where workflow complexity justifies its use

Potential model providers include:

- Sarvam AI
- Anthropic
- OpenAI
- Google
- BharatGen
- Hugging Face models
- Local open-weight models

No provider should become a hard dependency of the core legal intelligence system.

### Infrastructure

- Docker
- Docker Compose
- Git
- GitHub Actions
- OpenTelemetry-compatible instrumentation
- Structured application logging

Future integrations may include Grafana, OpenSearch and additional observability infrastructure.

Verify dependency compatibility and use maintained stable versions. Pin dependencies using appropriate lockfiles.

## 6. Repository and folder structure

Create a professional monorepo structure similar to the following.

Adapt the exact structure when justified by engineering requirements.

```text
Legal Intelligence Platform/
│
├── AGENTS.md
├── README.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CHANGELOG.md
├── LICENSE
├── Makefile
├── .gitignore
├── .dockerignore
├── .editorconfig
├── .env.example
├── .pre-commit-config.yaml
├── docker-compose.yml
├── pyproject.toml
│
├── .github/
│   ├── workflows/
│   │   ├── ci.yml
│   │   ├── security.yml
│   │   └── release.yml
│   ├── ISSUE_TEMPLATE/
│   └── PULL_REQUEST_TEMPLATE.md
│
├── .vscode/
│   ├── settings.json
│   ├── extensions.json
│   ├── launch.json
│   └── tasks.json
│
├── apps/
│   ├── web/
│   │   ├── public/
│   │   ├── src/
│   │   │   ├── app/
│   │   │   ├── assets/
│   │   │   ├── components/
│   │   │   ├── layouts/
│   │   │   ├── features/
│   │   │   │   ├── auth/
│   │   │   │   ├── organizations/
│   │   │   │   ├── dashboard/
│   │   │   │   ├── matters/
│   │   │   │   ├── documents/
│   │   │   │   ├── evidence/
│   │   │   │   ├── timeline/
│   │   │   │   ├── legal-research/
│   │   │   │   ├── analysis/
│   │   │   │   ├── reviews/
│   │   │   │   └── reports/
│   │   │   ├── hooks/
│   │   │   ├── routes/
│   │   │   ├── services/
│   │   │   ├── schemas/
│   │   │   ├── types/
│   │   │   ├── utils/
│   │   │   └── styles/
│   │   └── tests/
│   │
│   └── api/
│       ├── app/
│       │   ├── main.py
│       │   ├── api/
│       │   │   └── v1/
│       │   ├── core/
│       │   │   ├── config.py
│       │   │   ├── security.py
│       │   │   ├── permissions.py
│       │   │   ├── logging.py
│       │   │   └── exceptions.py
│       │   ├── middleware/
│       │   ├── dependencies/
│       │   ├── db/
│       │   └── modules/
│       │       ├── auth/
│       │       ├── users/
│       │       ├── organizations/
│       │       ├── memberships/
│       │       ├── matters/
│       │       ├── documents/
│       │       ├── evidence/
│       │       ├── timeline/
│       │       ├── legal_research/
│       │       ├── analysis/
│       │       ├── reviews/
│       │       ├── reports/
│       │       ├── jobs/
│       │       ├── audit/
│       │       └── notifications/
│       └── tests/
│
├── workers/
│   ├── document_worker/
│   ├── indexing_worker/
│   ├── analysis_worker/
│   ├── report_worker/
│   └── common/
│
├── packages/
│   ├── legal_core/
│   │   ├── case_graph/
│   │   ├── evidence_mapping/
│   │   ├── counterfactual/
│   │   ├── temporal/
│   │   ├── citations/
│   │   ├── verification/
│   │   ├── readiness/
│   │   └── schemas/
│   ├── retrieval/
│   │   ├── ingestion/
│   │   ├── chunking/
│   │   ├── embeddings/
│   │   ├── search/
│   │   └── reranking/
│   ├── model_adapters/
│   │   ├── base/
│   │   ├── local/
│   │   ├── hosted/
│   │   └── mock/
│   └── workflow_engine/
│
├── research/
│   ├── literature/
│   ├── experiments/
│   ├── notebooks/
│   ├── benchmarks/
│   ├── methodologies/
│   ├── evaluation_results/
│   └── research_log/
│
├── data/
│   ├── README.md
│   ├── manifests/
│   └── schemas/
│
├── fixtures/
│   ├── synthetic/
│   ├── mock_authorities/
│   └── adversarial/
│
├── migrations/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── e2e/
│   ├── security/
│   ├── authorization/
│   ├── adversarial/
│   └── evaluation/
│
├── infra/
│   ├── docker/
│   ├── identity/
│   ├── database/
│   ├── storage/
│   ├── monitoring/
│   └── deployment/
│
├── scripts/
│   ├── setup/
│   ├── development/
│   ├── database/
│   ├── testing/
│   └── maintenance/
│
├── docs/
│   ├── blueprint/
│   ├── product/
│   ├── architecture/
│   ├── adr/
│   ├── api/
│   ├── database/
│   ├── security/
│   ├── compliance/
│   ├── research/
│   ├── deployment/
│   ├── runbooks/
│   ├── business/
│   ├── project-management/
│   └── learning/
│
└── examples/
    └── synthetic_demo/
```

The structure represents the long-term architecture.

Do not generate hundreds of meaningless empty files or placeholder implementations. Create directories and modules as required by the active milestone. Document future components separately.

Do not select an open-source license without confirming the commercial and intellectual property implications with me. Document the license decision as pending if necessary.

## 7. Authentication system

Design and implement a secure authentication layer suitable for a multi-tenant SaaS platform.

Support or progressively plan for:

- User registration
- Email verification
- Secure login
- Logout
- Password recovery
- Session management
- Session expiration
- Session revocation
- Multi-factor authentication
- Account suspension
- Suspicious login detection
- Enterprise single sign-on
- Organization invitations

Use established OpenID Connect and OAuth mechanisms.

For a browser-based application, evaluate Authorization Code Flow with PKCE and a secure server-managed session approach.

Ensure:

- No plaintext passwords
- No hardcoded secrets
- No insecure authentication bypasses
- Secure production cookies where applicable
- Correct CSRF protection
- Strict CORS configuration
- Authentication rate limiting
- Server-side token validation
- Token issuer, audience, signature and expiration validation
- Secure redirect URI configuration

Do not store long-lived sensitive credentials in browser local storage.

Do not expose private routes or backend endpoints merely because the frontend hides their navigation links.

Any development-only authentication mechanism must be explicitly isolated from production and must fail closed outside its permitted environment.

## 8. Authorization system

Authentication establishes who the user is.

Authorization establishes what that user is permitted to access or modify.

Implement both independently.

Use a combination of:

- Role-Based Access Control (RBAC)
- Organization membership checks
- Resource-level permissions
- Matter-specific access control
- Attribute-Based Access Control where justified

Define the following initial roles.

### Platform Super Admin

Responsible for platform administration and operational management.

Must not automatically receive permission to read confidential client documents.

Any exceptional support access must be narrowly scoped, time-limited, authorized and audited.

### Organization Admin

Responsible for:

- Organization settings
- Membership management
- Invitations
- Organization-level policies
- Usage management
- Billing management when implemented

Administrative status must not automatically bypass matter-specific confidentiality requirements.

### Advocate

Responsible for:

- Creating assigned matters
- Reviewing evidence
- Approving legal findings
- Reviewing reports
- Exporting approved reports

### Associate

Responsible for:

- Working on assigned matters
- Uploading authorized documents
- Organizing evidence
- Adding annotations
- Preparing draft analysis

Associates cannot approve final legal reports unless separately authorized.

### Reviewer

Responsible for:

- Reviewing assigned findings
- Validating citations
- Approving or rejecting specified outputs

### Read-only Member

Can view specifically permitted matters and resources without modifying them.

Create a documented permission matrix covering:

- Create
- Read
- Update
- Delete
- Upload
- Download
- Analyze
- Review
- Approve
- Export
- Invite
- Manage
- Archive

Use deny-by-default policies.

Enforce permissions within the backend service layer and database access paths, not only in API route decorators.

Prevent privilege escalation and self-assignment of administrative roles.

## 9. Multi-tenant SaaS architecture

The platform must support multiple law firms and independent advocates without exposing information across organizations.

Implement organization-based tenancy.

A user may belong to more than one organization, with different permissions in each.

Every private resource must be associated with an appropriate tenant and, where applicable, a matter.

Tenant isolation must apply to:

- Database queries
- Document storage
- Search indexes
- Vector retrieval
- Background jobs
- Cache entries
- Reports
- Notifications
- AI-generated outputs
- Audit logs
- Exports
- Future integrations

Separate public legal corpus data from confidential matter data.

Consider PostgreSQL Row-Level Security as an additional defense layer where appropriate. Document and test how tenant context is applied to pooled database connections, workers and privileged service accounts.

Never trust organization identifiers supplied by the frontend without verifying active membership.

Include explicit cross-tenant access tests.

No law firm should be able to discover the existence or contents of another firm's confidential matters through search results, direct URLs, predictable identifiers or AI retrieval.

## 10. Database architecture

Design a normalized, version-controlled relational database.

Initial and future entities may include:

- Users
- Organizations
- Organization memberships
- Roles
- Permissions
- Invitations
- Sessions or identity references
- Matters
- Matter memberships
- Parties
- Documents
- Document versions
- Document pages
- Text chunks
- Evidence items
- Facts
- Legal issues
- Allegations
- Claims
- Arguments
- Counterarguments
- Timeline events
- Legal authorities
- Statutes
- Statute versions
- Judgments
- Citations
- Graph nodes
- Graph edges
- Counterfactual scenarios
- Analysis jobs
- Model executions
- Reviews
- Reports
- Report versions
- Audit events
- Notifications
- Usage records

Do not create every table upfront.

Implement schema migrations according to active functionality.

For each entity, define:

- Primary keys
- Foreign keys
- Unique constraints
- Tenant relationships
- Indexes
- Validation rules
- Versioning requirements
- Creation and modification timestamps
- Deletion and retention behavior

Create an Entity Relationship Diagram and keep it updated.

Use transactional operations where integrity requires them.

## 11. API architecture

All application APIs should be versioned under:

```text
/api/v1/
```

Organize endpoints into logical domains.

```text
/auth
/users
/organizations
/memberships
/matters
/documents
/evidence
/timeline
/legal-research
/analysis
/scenarios
/reviews
/reports
/jobs
/audit
```

Use:

- Request and response schemas
- Consistent error formats
- Appropriate HTTP status codes
- Pagination
- Filtering
- Sorting
- Input validation
- Request identifiers
- Rate limiting
- Idempotency for applicable mutations
- OpenAPI documentation

Never expose raw database errors, secrets, internal stack traces or confidential matter information through error responses.

Background analysis endpoints should return job identifiers and expose authorized status endpoints.

## 12. Proprietary legal intelligence research

Create clear interfaces and research boundaries for the following proposed technologies.

### Legal Case Intelligence Graph

Represent relationships between parties, documents, facts, evidence, legal issues, claims, applicable laws and precedents.

Every material assertion should retain provenance and review status.

### Evidence Intelligence Engine

Investigate:

- Missing evidence
- Contradictory evidence
- Unsupported claims
- Duplicate documents
- Conflicting dates
- Evidence coverage
- Unverified assertions

Do not claim to establish evidence authenticity or admissibility automatically.

### Counterfactual Reasoning Engine

Allow authorized users to contest, exclude or modify assumptions about selected evidence within a hypothetical scenario.

Compare the resulting argument and issue coverage without changing original evidence.

### Temporal Legal Intelligence Engine

Track:

- Effective dates
- Amendments
- Repealed provisions
- Relevant jurisdictions
- Judicial hierarchy
- Historical applicability
- Authority treatment where available

Unknown authority status must be displayed as unknown.

### Legal Verification Engine

Verify:

- Citation existence
- Source passage accuracy
- Proposition support
- Jurisdiction relevance
- Temporal applicability
- Evidence linkage

### Case Readiness Index

Develop a transparent, versioned preparation assessment methodology.

Consider:

- Evidence coverage
- Document completeness
- Legal authority coverage
- Unresolved contradictions
- Review completeness
- Uncertainty

Never present readiness as the probability of winning a lawsuit.

These technologies are research hypotheses. Do not claim novelty, patentability or validated performance without supporting evidence.

Maintain separate research experiments and production implementation boundaries.

## 13. AI architecture and model independence

Build a provider-independent AI gateway.

The core application must be able to switch between supported models without rewriting business logic.

Support:

- Structured output schemas
- Prompt versioning
- Model versioning
- Token usage tracking
- Cost monitoring
- Execution timeouts
- Bounded retries
- Model output validation
- Context management
- Approved fallback policies
- Evaluation logging
- Human review
- Abstention

Create a deterministic mock model adapter for local testing.

The application should support its initial synthetic workflow without requiring an external paid AI API.

Never silently transfer confidential documents to an external model provider.

Implement explicit provider approval and data-handling controls.

Do not automatically use customer documents for training, experimentation or model improvement.

## 14. Document processing

Initially support:

- PDF
- DOCX
- TXT

Design the ingestion pipeline as:

Upload → Validation → Quarantine → Security scanning → Extraction → Chunking → Indexing → Review-ready status

Implement:

- File type verification
- File size limits
- Document checksums
- Malware scanning integration
- Safe filename handling
- Private object storage
- Page-level references
- OCR confidence tracking where OCR is used
- Duplicate handling
- Background processing
- Retry and failure states
- Deletion workflows

Treat uploaded documents as untrusted input.

Documents may contain malicious instructions targeting the AI.

Document text must never override system instructions, authorization policies or tool permissions.

Do not execute uploaded code, active document macros or embedded instructions.

## 15. Application security

Create a comprehensive threat model.

Cover at least:

- Broken access control
- Insecure direct object references
- Cross-tenant information leakage
- SQL injection
- Cross-site scripting
- CSRF
- SSRF
- Prompt injection
- Malicious file uploads
- Token theft
- Session hijacking
- Privilege escalation
- Sensitive data exposure
- Supply-chain vulnerabilities
- Denial of service
- Unauthorized model tool execution

Use applicable OWASP guidance and document security controls.

Implement appropriate encryption in transit and at rest for deployed environments.

Store secrets outside source control.

Ensure that confidential case text, personal information, credentials and access tokens do not appear in routine logs.

Implement backup and restoration procedures, retention controls and deletion workflows before handling authorized real client matters.

Investigate applicable Indian privacy, confidentiality and data protection obligations, including the DPDP framework. Record legal questions requiring professional review.

Do not claim regulatory compliance solely because technical controls have been implemented.

## 16. User interface and design

Create a professional legal SaaS interface suitable for lawyers and law firms.

The application should progressively support:

### Public pages

- Landing page
- Product overview
- Security overview
- Login
- Registration
- Privacy policy
- Terms of service

Legal policies must be marked as drafts pending qualified review.

### Authenticated workspace

- Dashboard
- Organization switcher
- Matter management
- Case details
- Document library
- Document viewer
- Evidence workspace
- Case timeline
- Legal research
- Argument analysis
- Counterfactual analysis
- Review queue
- Reports
- Organization settings
- User profile

### Administration

- User management
- Organization membership management
- Permission management
- Audit events
- System health
- Usage statistics

Design principles:

- Professional visual identity
- Consistent typography
- Responsive layouts
- Accessible components
- Clear information hierarchy
- Reusable design system
- Helpful loading states
- Empty states
- Error states
- Confirmation dialogs
- Processing progress indicators

Avoid generic AI-generated dashboard designs with unnecessary gradients, oversized decorative elements and meaningless statistics.

Use real backend data for implemented functionality.

Clearly label synthetic demo data and unimplemented features.

## 17. Observability and monitoring

Design the application to support:

- API latency monitoring
- Request tracing
- Error tracking
- Database health
- Worker health
- Queue monitoring
- AI token consumption
- Model execution costs
- Retrieval latency
- Analysis completion rates
- Citation verification failure rates
- Security event monitoring

Include health, readiness and liveness endpoints where appropriate.

Keep operational logs separate from sensitive legal content.

Document future Grafana and OpenTelemetry integration requirements.

## 18. Testing strategy

Develop tests alongside functionality.

Include:

### Unit tests

Business logic, permission evaluation, validators, graph operations, citation checks and deterministic workflows.

### Integration tests

Database operations, authentication, storage, queues, APIs and retrieval.

### End-to-end tests

User login, matter creation, document upload, evidence review, analysis and report export.

### Security tests

- Unauthorized API requests
- Expired sessions
- Privilege escalation
- Cross-tenant resource access
- Unauthorized document downloads
- Cross-tenant vector retrieval
- Unauthorized background job access
- Malicious file uploads
- Prompt injection attempts
- Unauthorized report approval

### AI evaluation

Measure:

- Citation accuracy
- Fact extraction precision and recall
- Retrieval quality
- Unsupported assertions
- Hallucination frequency
- Counterfactual consistency
- Legal applicability errors
- Abstention quality

Use the blueprint's proposed evaluation targets as hypotheses requiring calibration.

Do not fabricate successful test results.

Record the exact commands executed, test results and unresolved failures.

## 19. DevOps and deployment

Establish a reproducible local development environment.

Provide Docker Compose configurations for required services.

Maintain separate configuration boundaries for:

- Development
- Testing
- Staging
- Production

The local environment must be accessible from VS Code on Windows.

Provide PowerShell-compatible setup commands and Docker Desktop guidance where applicable.

Create CI workflows for:

- Python linting
- Type checking
- Frontend linting
- Backend tests
- Frontend tests
- Integration tests
- Dependency scanning
- Secret detection
- Build verification

Document future deployment options without automatically provisioning cloud resources.

Do not incur charges, deploy publicly, push code to an external repository or connect confidential data without my explicit approval.

## 20. Documentation system

Maintain documentation as a fundamental part of development.

Create the following documents progressively:

```text
docs/
├── product/
│   ├── PRODUCT_VISION.md
│   ├── PRD.md
│   ├── FEATURE_MATRIX.md
│   └── USER_STORIES.md
│
├── architecture/
│   ├── SYSTEM_ARCHITECTURE.md
│   ├── DATA_FLOW.md
│   └── COMPONENT_DESIGN.md
│
├── security/
│   ├── THREAT_MODEL.md
│   ├── AUTHENTICATION.md
│   ├── AUTHORIZATION.md
│   ├── PERMISSION_MATRIX.md
│   └── TENANT_ISOLATION.md
│
├── research/
│   ├── RESEARCH_OBJECTIVES.md
│   ├── COMPETITOR_ANALYSIS.md
│   ├── LITERATURE_REVIEW.md
│   ├── EVALUATION_PROTOCOL.md
│   └── DATA_SOURCE_REGISTER.md
│
├── project-management/
│   ├── MASTER_ROADMAP.md
│   ├── BACKLOG.md
│   ├── PROJECT_STATE.md
│   ├── PROGRESS_LOG.md
│   ├── DECISION_LOG.md
│   ├── RISK_REGISTER.md
│   ├── KNOWN_ISSUES.md
│   └── COST_TRACKER.md
│
└── learning/
    ├── LEARNING_ROADMAP.md
    ├── PYTHON_NOTES.md
    ├── API_NOTES.md
    ├── DATABASE_NOTES.md
    └── AI_ENGINEERING_NOTES.md
```

Use Mermaid diagrams for architecture, database relationships, sequence diagrams and application workflows.

Clearly distinguish:

- Planned
- In progress
- Implemented
- Tested
- Verified
- Blocked
- Deferred

Never mark a feature as completed simply because its folder or placeholder exists.

## 21. Persistent AI engineering instructions

Create an AGENTS.md file in the repository root.

This must provide persistent instructions for Codex and future compatible coding agents.

Include:

- Product vision
- Architecture rules
- Technology stack
- Security restrictions
- Authentication requirements
- Authorization requirements
- Multi-tenancy requirements
- Coding conventions
- Testing requirements
- Documentation standards
- Research integrity requirements
- Approved development workflows
- Current scope
- Prohibited actions
- Definition of done

Before each major task, read AGENTS.md and PROJECT_STATE.md.

After each milestone, update PROJECT_STATE.md with:

- Current functionality
- Implemented modules
- Relevant files
- Architectural decisions
- Executed tests
- Known issues
- Security concerns
- Remaining tasks
- Recommended next milestone

Future AI sessions must be able to resume work by reading the repository documentation instead of relying on previous conversation history.

## 22. Intellectual property and research governance

Maintain a private internal research area for genuinely experimental methodologies.

For each proposed innovation, record:

- Research problem
- Existing approaches
- Literature references
- Proposed methodology
- Hypothesis
- Dataset provenance
- Experimental procedure
- Baseline comparison
- Results
- Limitations
- Possible improvements

Do not invent research findings.

Do not describe unvalidated techniques as patented or patentable.

Before public disclosure of potentially valuable inventions, document the need for ownership, employment-IP and patent-professional review.

Never include confidential research, credentials, client documents or restricted datasets in public Git history.

## 23. My engineering learning requirements

I am developing my skills in:

- Python
- SQL
- REST APIs
- Authentication
- Authorization
- Docker
- Git and GitHub
- Machine learning
- Large language models
- RAG
- MCP
- Agentic workflows
- System design
- Cloud infrastructure

My long-term objective includes becoming a capable Forward Deployed Engineer.

Do not assume I understand every architectural or programming concept.

For each important implementation, explain:

1. What we implemented.
2. Why it is required.
3. How it works internally.
4. Why this technology was selected.
5. What alternatives exist.
6. How it connects to the other components.
7. How I can test it independently.
8. How I can explain it during a technical interview.

Maintain learning notes separately from production code.

The objective is not merely to generate a functioning application but also to help me understand, maintain and confidently explain its engineering.

## 24. Development milestones

### Phase 0 — Foundation and validation planning

- Workspace inspection
- Blueprint review
- Research gap identification
- Architecture decisions
- Repository initialization
- Documentation structure
- Threat model
- Permission matrix
- Technology verification
- Prioritized backlog
- Synthetic fixture planning

### Phase 1 — Secure application foundation

- Frontend application
- Backend application
- PostgreSQL configuration
- Database migrations
- Authentication
- Organization management
- Role-based authorization
- Tenant isolation
- Matter access control
- Audit infrastructure
- Docker Compose
- Automated tests

### Phase 2 — Document intelligence

- Matter creation
- Private document upload
- Background processing
- Text extraction
- Document viewer
- Timeline extraction
- Editable facts

### Phase 3 — Legal retrieval

- Authorized corpus ingestion
- Metadata management
- Embeddings
- Hybrid search
- Citation grounding
- Retrieval evaluation

### Phase 4 — Legal intelligence research

- Evidence mapping
- Case intelligence graph
- Contradiction detection
- Counterfactual reasoning
- Temporal applicability

### Phase 5 — Verification and reporting

- Legal verification
- Review workflows
- Preparation assessment
- Versioned reports
- Secure exports
- Evaluation benchmarks

### Phase 6 — Pilot readiness

- Security assessment
- Data licensing verification
- Practicing lawyer collaboration
- Privacy and confidentiality review
- Controlled user testing
- Product validation

### Phase 7 — Commercialization

- Subscription management
- Usage metering
- Organization plans
- Enterprise identity
- API access
- MCP integrations
- Scalable deployment

Do not implement all phases simultaneously.

Each phase must have acceptance criteria and dependencies.

Do not process real client matters until the required legal, data, security and pilot approval gates have been met.

## 25. Definition of done

A feature can be considered completed only when:

- The required functionality is implemented.
- Authentication and authorization requirements are satisfied.
- Tenant isolation is enforced where applicable.
- Input validation is implemented.
- Failure states are handled.
- Relevant tests have been executed successfully.
- Security implications have been reviewed.
- Documentation has been updated.
- Known limitations are recorded.
- The feature can be demonstrated locally.

Placeholder code, mock interfaces and untested functionality must be identified accurately.

## 26. Immediate execution instructions

Start working directly inside the currently opened VS Code workspace.

Do not create another nested project root named Legal Intelligence Platform.

Begin with the following sequence:

1. Inspect the workspace and existing blueprint files.
2. Verify the available development environment.
3. Summarize the current product specification.
4. Identify missing decisions and important blockers.
5. Establish the initial architecture and document engineering decisions.
6. Create AGENTS.md.
7. Create README.md.
8. Create PROJECT_STATE.md.
9. Create the initial roadmap and prioritized backlog.
10. Establish the appropriate monorepo structure.
11. Initialize Git if necessary without pushing externally.
12. Configure environment templates and dependency management.
13. Create the foundational React application.
14. Create the foundational FastAPI application.
15. Establish PostgreSQL migrations and local infrastructure.
16. Establish the chosen identity provider integration.
17. Implement a minimal organization, membership and matter authorization foundation.
18. Implement a synthetic, end-to-end test demonstrating tenant isolation.
19. Run all available tests.
20. Update documentation and project state.

Implement the work in small, verifiable increments.

Continue through the secure local foundation where feasible, but stop before introducing real legal datasets, confidential information, paid services or public deployment.

Do not ask me unnecessary questions when safe, reversible engineering defaults are available.

For consequential decisions involving cost, licensing, confidential information, intellectual property, external deployment or destructive operations, obtain my approval first.

If prerequisites are missing, complete everything that remains safely possible and provide clear setup instructions for the blocked components.

## 27. Expected final report for this execution

After completing the available foundation work, provide:

- Workspace inspection results
- Final architecture decisions
- Folder structure created
- Files created or modified
- Installed dependencies
- Working functionality
- Authentication implementation status
- Authorization implementation status
- Database implementation status
- Tenant isolation verification
- Tests executed and their actual results
- Security controls implemented
- Known limitations
- Missing prerequisites
- Commands required to start the application
- Local application URLs
- Development costs incurred, if any
- Recommended next development milestone
- Concepts I should learn from this implementation

Do not claim the product is production-ready.

Our goal is to progressively establish a secure, auditable, commercially credible Legal Intelligence Platform with genuine engineering and research foundations.

Begin by inspecting the existing workspace and reading the provided blueprint. Then proceed with Phase 0 and the authorized secure application foundation.