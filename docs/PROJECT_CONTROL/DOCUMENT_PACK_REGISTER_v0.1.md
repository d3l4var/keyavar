# Keyavar — Document Pack Register

| Field | Value |
|---|---|
| Document ID | KEY-GOV-006 |
| Version | 0.1 |
| Status | Draft — coverage map of the lifecycle document pack; owner review required |
| Date | 2026-12-24 |
| Scope | Map the artifacts required by KEY-GOV-001 to documents that exist, drafts in progress, and missing/blocked items |
| Implementation authority | None |

## 1. Purpose

`DEVELOPMENT_LIFECYCLE_AND_DOCUMENT_GATES_v1.0.md` (KEY-GOV-001) requires a document pack per workstream: governance → discovery → initial product documents → development/design documents → execution/test documents → runbooks → implementation. This register lists what exists, what is drafted but scope-dependent, and what is missing, so the path to implementation is visible and nothing is silently skipped.

## 2. Governance and control documents

| Artifact | Document | Status |
|---|---|---|
| Lifecycle and document gates | `DEVELOPMENT_LIFECYCLE_AND_DOCUMENT_GATES_v1.0.md` (KEY-GOV-001) | **Approved** 2026-12-24 (OD-17) |
| Owner direction and open decisions | `OWNER_DIRECTION_AND_OPEN_DECISIONS_v0.1.md` (KEY-GOV-002) | Living register; OD-10 and OD-17 resolved; OD-11…OD-16 open |
| Traceability matrix | `OWNER_DIRECTION_TRACEABILITY_MATRIX_v0.1.md` (KEY-GOV-003) | Draft aid |
| Mission charter | `ECOSYSTEM_MISSION_CHARTER_v1.0.md` (KEY-GOV-004) | **Approved** 2026-12-24 (OD-10) |
| Continuity handoff | `MASTER_STATE_AND_CONTINUITY_HANDOFF.md` | Living document (current state) |
| Session log archive | `HANDOFF_SESSION_LOG_2026-12.md` (KEY-GOV-005) | Historical archive |
| Document pack register | this document (KEY-GOV-006) | Draft |

## 3. Discovery documents

| Artifact | Document | Status |
|---|---|---|
| Discovery brief | `ECOSYSTEM_DISCOVERY_BRIEF_v0.2.md` (KEY-DISC-001) | Draft; mission exit criterion met 2026-12-24 |
| Journey decision brief (A/B/C/D) | `FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1.md` (KEY-DISC-002) | Draft; OD-11 pending |
| Evidence register | `DISCOVERY_EVIDENCE_REGISTER_v0.1.md` (KEY-DISC-003) | Draft; R-class evidence refreshed, C/O/P missing |
| Interview guide | `CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1.md` (KEY-DISC-004) | Draft protocol; §11 invitation message |
| Interview record template | `DISCOVERY_INTERVIEW_RECORD_TEMPLATE_v0.1.md` (KEY-DISC-005) | Draft capture sheet; no interview recorded |

### 3.1 Initial product documents

| Artifact | Document | Status |
|---|---|---|
| Initial Product Brief (scope-conditional) | `INITIAL_PRODUCT_BRIEF_v0.1.md` (KEY-PROD-001) | **Draft 2026-12-24** — sections per candidate A/B/C; cannot be approved before OD-11…OD-13 |

## 4. Architecture and design documents

| Artifact | Document | Status |
|---|---|---|
| Software Architecture Document (SAD) | `SOFTWARE_ARCHITECTURE_DOCUMENT_v0.1.md` (KEY-ARCH-003) | **Draft 2026-12-24** — target architecture baseline; scope-conditional sections provisional |
| Ecosystem architecture | `ECOSYSTEM_ARCHITECTURE_v1.0.md` (KEY-ARCH-001) | Proposed; superseded by KEY-ARCH-003 where they differ |
| Product boundaries and entitlements | `PRODUCT_BOUNDARIES_AND_ENTITLEMENTS_v1.0.md` (KEY-ARCH-002) | Proposed policy |
| Installation ID ADR | `BAARAVAR_INSTALLATION_ID_LIFECYCLE_ADR_PROPOSAL_v0.1.md` (KEY-ADR-BAARAVAR-ID-001) | Accepted with clarifications |
| Installation ID review gate | `BAARAVAR_INSTALLATION_ID_ADR_REVIEW_GATE_v0.1.md` (KEY-ADR-BAARAVAR-ID-REVIEW-001) | Decision memo; §4.1 recorded |
| Installation ID implementation spec | `BAARAVAR_INSTALLATION_ID_IMPLEMENTATION_SPEC_v0.1.md` (KEY-SPEC-BAARAVAR-ID-001) | Accepted basis; T-0 closed |
| Product integration contracts | `PRODUCT_INTEGRATION_CONTRACTS_v1.0.md` (KEY-INT-001) | Proposed design |
| Catalog/Price Snapshot contract v0.2 + OpenAPI + JSON Schema | `CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.2.md`, `openapi/catalog-price-snapshot.v1.yaml`, `schemas/catalog-price-snapshot-page.v1.schema.json` | Conditional design candidate; validator green; no implementation |
| Requirements & NFR specification | `REQUIREMENTS_AND_NFR_SPEC_v0.1.md` (KEY-REQ-001) | **Draft 2026-12-24** — per-candidate requirement sets, NFR baseline with TBD targets |
| Security & privacy design addendum | `SECURITY_PRIVACY_DESIGN_v0.1.md` (KEY-SEC-001) | **Draft 2026-12-24** — threats, authN/Z, secrets, privacy/consent, audit |
| Failure & replay design addendum | `FAILURE_REPLAY_DESIGN_v0.1.md` (KEY-FAIL-001) | **Draft 2026-12-24** — failure taxonomy, retries, reconciliation, rollback |
| Execution & test plan (WBS, traceability, tests, environments, rollout/rollback) | `EXECUTION_AND_TEST_PLAN_v0.1.md` (KEY-EXEC-001) | **Draft 2026-12-24** — per-candidate WBS, test matrix, acceptance, environments |
| Runbook & operational readiness | `RUNBOOK_OPERATIONAL_READINESS_v0.1.md` (KEY-RUN-001) | **Draft 2026-12-24** — setup, credential rotation/revocation, monitoring, disable/rollback |

## 5. Audits

| Artifact | Document | Status |
|---|---|---|
| Repository baseline audit | `REPOSITORY_BASELINE_AUDIT_2026-12-23.md` (KEY-AUD-REPO-001) | Dated snapshot, later-status note added |
| Baaravar I-1.0 currency/unit/identity audit | `BAARAVAR_I-1.0_CURRENCY_UNIT_INSTALLATION_AUDIT.md` (KEY-AUDIT-BAARAVAR-I1-001) | Complete incl. T-0 §3.1 |

## 6. Gaps by lifecycle stage (what is missing)

| Lifecycle stage (KEY-GOV-001) | Required artifact | Status | Blocker |
|---|---|---|---|
| Initial product documents | Initial Product Brief (actors, journeys, scope, rules, constraints, non-goals) | **Draft 2026-12-24** — `INITIAL_PRODUCT_BRIEF_v0.1.md` (KEY-PROD-001), scope-conditional | Approval blocked on OD-11, OD-12, OD-13; one candidate block becomes active when the journey is chosen |
| Development/design documents | Requirements and NFR specification for the selected journey | **Draft 2026-12-24** — `REQUIREMENTS_AND_NFR_SPEC_v0.1.md` (KEY-REQ-001) | Per-candidate requirement sets; one becomes active with OD-11; performance targets TBD in execution docs |
| Development/design documents | Per-journey security/privacy design addendum | **Draft 2026-12-24** — `SECURITY_PRIVACY_DESIGN_v0.1.md` (KEY-SEC-001) | Threat table and controls; per-journey acceptance pending OD-11 |
| Development/design documents | Per-journey failure/replay design addendum | **Draft 2026-12-24** — `FAILURE_REPLAY_DESIGN_v0.1.md` (KEY-FAIL-001) | Failure matrices per candidate; test execution in the test documents |
| Development/design documents | Product-level test strategy per product | **Missing** | product repositories own their test plans; Keyavar records the acceptance criteria |
| Execution/test documents | WBS, traceability, acceptance criteria, test matrix, environments, migration/rollout/rollback | **Draft 2026-12-24** — `EXECUTION_AND_TEST_PLAN_v0.1.md` (KEY-EXEC-001) | Per-candidate WBS/tests; activation and execution blocked on OD-11/OD-13 and I-1.5 |
| Runbook/operational readiness | Setup, deploy/upgrade, monitoring, recovery/support, credential rotation/revocation | **Draft 2026-12-24** — `RUNBOOK_OPERATIONAL_READINESS_v0.1.md` (KEY-RUN-001) | Integration procedures drafted (unexecuted); product-internal runbooks live in each product repo; named operational owner still TBD |
| Implementation/release | Implementation authorization (I-1.5 gate) and Definition of Ready | **Missing** | owner gate after the above documents are approved |

## 7. Reading order for the path to development

1. Governance (KEY-GOV-001/002/003/004/006) — approved or living.
2. Discovery (KEY-DISC-001…005) — **needs owner/team evidence (OD-11/OD-12)** before the Initial Product Brief can be fixed.
3. Architecture/design (KEY-ARCH-003 SAD → requirements/NFR → journey design addenda).
4. Execution/test documents (WBS, test matrix, environments, rollout/rollback).
5. Runbooks (setup/deploy/monitoring/recovery/support/credential revocation).
6. I-1.5 implementation authorization — explicit owner gate.

## 8. Notes on the owner's target sequence

The owner's stated direction (2026-12-24) is: complete the SAD, initial documents, development documents, execution documents and runbooks, then start development. This register follows that sequence. Two constraints remain in force until explicitly changed:

- The Initial Product Brief and everything downstream are **scope-dependent**; they can be drafted with explicit placeholders but cannot be approved before OD-11 (journey), OD-12 (segment) and OD-13 (first-release boundary) are resolved.
- Development in a product repository still requires the I-1.5 authorization gate from KEY-GOV-001; completing the document pack is the prerequisite, not the authorization itself.

## 9. Change log

- 2026-12-24 — Created v0.1 as the document-pack coverage map; SAD v0.1 (KEY-ARCH-003) added and listed.
- 2026-12-24 — Initial Product Brief v0.1 (KEY-PROD-001) drafted as a scope-conditional document; §3.1 and the gap table updated.
- 2026-12-24 — Development/design drafts added: requirements & NFR spec (KEY-REQ-001), security & privacy design (KEY-SEC-001), failure & replay design (KEY-FAIL-001); gap table updated. Execution/test documents and runbooks remain.
- 2026-12-24 — Execution/test plan (KEY-EXEC-001) and runbook/operational readiness (KEY-RUN-001) drafts added; the document pack now has a draft for every lifecycle stage. Only activation (OD-11…OD-13), execution (evidence, tests, runbook dry-run) and the I-1.5 implementation gate remain.
