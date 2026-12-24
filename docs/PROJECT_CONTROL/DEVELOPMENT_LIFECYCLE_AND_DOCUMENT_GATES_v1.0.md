# Keyavar — Development Lifecycle & Documentation Gates

| Field | Value |
|---|---|
| Document ID | KEY-GOV-001 |
| Version | 1.0 |
| Status | **Approved by owner 2026-12-24** (OD-17 resolved; see §10 approval record) |
| Applies to | Keyavar and every product/integration workstream coordinated by Keyavar |

## 1. Governing rule

**Understand the problem and agree on the goal before designing the solution; complete and review the required documentation before implementation begins.**

Code, migrations, runtime configuration, deployment, and production activation are downstream activities. A technically plausible implementation is not authorization to begin implementation.

No workstream may skip a gate because a tool, connector, repository, or coding agent makes implementation easy.

## 2. Lifecycle

| Stage | Name | Purpose | Required outputs | Exit gate |
|---|---|---|---|---|
| 0 | Discovery & problem framing | Establish why the work exists and whose problem it solves | Problem statement, context, stakeholders, current-state evidence, goals, outcomes, non-goals, constraints, assumptions, open questions | Owner confirms problem and intended outcomes |
| 1 | Initial / product documents | Define the product or capability without prematurely choosing implementation | Product brief, scope boundaries, user/business journeys, use cases, domain concepts, terminology, success measures, policy principles | Owner approves product intent and scope |
| 2 | Development / design documents | Translate approved intent into a coherent design | Requirements (functional and NFR), domain/data model, ownership boundaries, architecture views, ADRs, integration contracts, security/privacy/threat model, UX flows where relevant | Architecture and requirements review passes; decisions and unresolved risks are explicit |
| 3 | Execution documents | Make delivery testable and schedulable | Work breakdown, dependency graph, milestones, acceptance criteria, test strategy, test cases, environments, migration/compatibility plan, observability, rollout/rollback plan | Work packages are estimable, testable, sequenced, and approved |
| 4 | Runbooks & operational readiness | Define how the system is installed, operated, recovered, and supported | Setup/development guide, deployment runbook, configuration/secrets guide, backup/restore, incident response, troubleshooting, monitoring/alerts, upgrade/downgrade and rollback instructions | A reviewer can execute critical procedures from the runbook; operational owner and support boundaries are known |
| 5 | Implementation | Build only the approved design | Code, migrations, infrastructure/configuration changes, adapters, UI and automation | Changes meet acceptance criteria and remain within approved scope |
| 6 | Verification & release decision | Prove behavior, safety, and readiness | CI evidence, unit/integration/E2E/security/performance/accessibility tests as applicable, migration rehearsal, traceability report, known limitations | Evidence reviewed; explicit release approval |
| 7 | Operation & evolution | Maintain the live capability and learn from use | SLO/SLI, dashboards, alerts, support process, incident/postmortem records, feedback and change proposals | Continuous review; changes re-enter the lifecycle at the appropriate gate |

## 3. Documentation classes

### A. Initial documents — what and why
- Product/initiative charter or brief
- Problem statement and evidence
- Goals, measurable outcomes, non-goals
- Personas, actors, stakeholders and user journeys
- Scope and boundary definitions
- Domain language and glossary
- Product policies and business rules
- Assumptions, constraints, dependencies and open decisions

### B. Development documents — how it should work
- Functional requirements and use cases
- Non-functional requirements: reliability, security, privacy, performance, accessibility, localization, offline behavior and resource limits
- Domain model, data ownership and lifecycle
- System context, container/component and sequence diagrams
- Architecture Decision Records
- API, event, file and data contracts
- Authorization model, threat model and privacy/data-flow assessment
- UX interaction flows and state models
- Compatibility, migration and failure/recovery design

### C. Execution documents — how we will deliver and prove it
- Work Breakdown Structure and dependency map
- Milestones, estimates and ownership
- Requirement-to-design-to-test traceability
- Acceptance criteria and test matrix
- Test data, environments and CI requirements
- Migration rehearsal and data validation plan
- Rollout, rollback and release checklist
- Evidence collection and sign-off record

### D. Runbooks — how to operate it
- Local development and reproducible setup
- Environment/configuration/secrets management
- Build, test, deploy and upgrade procedures
- Backup, restore and disaster recovery
- Monitoring, alerting and log/trace interpretation
- Incident triage, escalation and support
- Feature disablement, credential revocation and safe shutdown
- Troubleshooting and known failure modes

## 4. Workstream document pack

Every material workstream must have a document pack proportionate to its risk. A cross-product integration normally requires:

1. Discovery brief and explicit problem statement.
2. Product requirements and in-scope/out-of-scope flows.
3. Data ownership and field-level data classification.
4. Context, sequence and failure-mode diagrams.
5. Versioned API/event contract and compatibility policy.
6. Identity, tenant isolation, consent and threat model.
7. Idempotency, concurrency, retry, reconciliation and recovery design.
8. Functional/NFR acceptance criteria and contract/integration/E2E test plan.
9. Migration, deployment, rollback and feature-disable plan.
10. Operator runbook, monitoring and incident procedures.
11. Traceability matrix linking goals → requirements → design → tests → evidence.

A simple local-only feature may use a smaller pack, but omissions must be justified and recorded.

## 5. Gate and approval rules

- Every artifact has an ID, version, status (Draft, In Review, Approved, Superseded) and owner/reviewer.
- A draft or proposed document is not an approved requirement or architecture decision.
- Decisions are recorded in ADRs with context, options, consequences, status and date.
- Approval is explicit. Silence, "continue", a successful build, or a generated PR does not approve an unreviewed scope or design.
- Any material scope or architecture change reopens affected gates.
- Requirements and acceptance criteria must be testable; vague terms such as "fast", "secure", or "complete" require measurable definitions.
- Each claim is classified as Observed, Tested, Approved, Proposed, or Unknown; design documents are never presented as runtime proof.
- Keyavar is the canonical home for ecosystem-level decisions and cross-product documentation. Product-specific implementation remains in the owning repository after its implementation gate is approved.
- No merge, release, deployment, production credential, data migration, or irreversible action occurs without the applicable explicit approval.

## 6. Change control and traceability

Each workstream receives a stable identifier. Every requirement receives a stable ID and links to:
- source problem / stakeholder outcome;
- design component or contract;
- implementation work item;
- verification case and evidence;
- operational procedure, where applicable.

A change request records reason, impact, affected requirements/documents, migration/compatibility implications, risk, approval and updated evidence.

## 7. Definition of ready for implementation

Implementation is **not ready** until all applicable items are true:

- [ ] Problem, users/actors and desired outcomes are understood and owner-approved.
- [ ] Scope, exclusions, assumptions and constraints are explicit.
- [ ] Functional and non-functional requirements are approved and testable.
- [ ] Data ownership and lifecycle are unambiguous.
- [ ] Architecture and relevant ADRs are approved.
- [ ] Contracts and compatibility behavior are reviewed.
- [ ] Security, privacy and failure/recovery design are reviewed.
- [ ] Execution plan, dependencies and acceptance tests exist.
- [ ] Migration, rollout and rollback are designed where applicable.
- [ ] Runbook and operational responsibility are defined.
- [ ] Risks and open questions have owners and dispositions.
- [ ] The owner has explicitly authorized the implementation gate.

## 8. Current application to Keyavar

This governance baseline is proposed, not yet owner-approved. Existing ecosystem architecture and integration documents are useful inputs, but they do not prove that discovery and requirements are complete for every product or workstream.

The current Catalog/Price Snapshot v0.2, OpenAPI and JSON Schema artifacts are classified as **technical exploration / provisional drafts** until the ecosystem purpose, user/business flow, requirements and I-1 scope have passed the earlier gates. They must not be treated as approved implementation instructions.

The current priority is to validate the Keyavar mission and ecosystem goals, inventory decisions versus assumptions, then prepare the initial, development, execution and runbook document packs in that order. No product-repository implementation is authorized by this document.

## 9. Review checklist

- Does this work solve a validated problem?
- Is the intended user/business outcome measurable?
- Have we considered whether an existing product or workflow already solves it?
- Are ownership, boundaries and failure behavior explicit?
- Are we designing only what the requirements justify?
- Can another engineer implement, test, deploy and recover it using the documents?
- What evidence will prove success in real operation?

## 10. Approval record

| Field | Value |
|---|---|
| Decision | OD-17 resolved — this lifecycle and document-gate policy is approved |
| Date | 2026-12-24 |
| Owner | d3l4var |
| Decision statement | The development lifecycle and documentation-gate policy in this document (v1.0) is approved as the governing process for Keyavar and every product/integration workstream coordinated by Keyavar. |
| Basis | Owner replied «ادامه بده» to the ready-to-apply packet (PR #1 comment 8021857775) which specified this approval text and recommended D6=yes; recorded with the same pattern as the ADR Review Gate §4.1 decision. Amendable on request. |

Approval of this policy does not authorize any implementation, merge of a product-repository PR, contract finalization or child-repository write; those remain behind their own gates (see §5, §7).
