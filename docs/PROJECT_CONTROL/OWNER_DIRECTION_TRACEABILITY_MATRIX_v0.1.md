# Keyavar — Owner Direction Traceability Matrix

| Field | Value |
|---|---|
| Document ID | KEY-GOV-003 |
| Version | 0.1 |
| Status | Draft — traceability aid; owner review required |
| Date | 2026-12-24 |
| Scope | Owner directions OD-01…OD-09, open decisions OD-10…OD-17, candidate proof journeys and document gates |
| Implementation authority | None |

## 1. Purpose and interpretation

This matrix connects recorded owner direction to the current canonical documents, evidence class, unresolved gap and the next decision/gate. It is a navigation and control artifact; it does not approve the mission, select a journey, validate a customer problem, approve an architecture principle or authorize implementation.

Evidence classes follow KEY-DISC-003:

- **R** — repository evidence; establishes artifacts or code at a reviewed revision only.
- **O** — operational evidence from a repeatable running workflow.
- **C** — customer/operator evidence from direct interview or observation.
- **P** — provider evidence from current official documentation, eligibility/access and sandbox/production conditions.
- **A** — explicit owner approval.

A document existing in GitHub is not equivalent to the capability it describes being operationally proven.

## 2. Owner-direction traceability

| Owner direction | Canonical record(s) | Current traceability | Evidence still required / unresolved | Decision or gate |
|---|---|---|---|---|
| OD-01 — Keyavar coordinates Baaravar, Yadavar and Khabavar | README; ECOSYSTEM_DISCOVERY_BRIEF_v0.2; ECOSYSTEM_ARCHITECTURE_v1.0; PRODUCT_BOUNDARIES_AND_ENTITLEMENTS_v1.0 | Ecosystem and product roles are documented (R + owner direction); mission ratified 2026-12-24 (KEY-GOV-004 v1.0) | Concise approved mission and intended outcomes — done; next: external evidence (OD-11/OD-12) | OD-10 resolved; Gate 1 |
| OD-02 — Both physical/traditional retailers and digital-first businesses are target segments | ECOSYSTEM_DISCOVERY_BRIEF_v0.2; CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1; DISCOVERY_EVIDENCE_REGISTER_v0.1 | Both segments are in discovery scope; no comparative customer evidence is recorded | Interviews/observations, workflow frequency, pain, consequence, willingness and operational constraints for both segments | OD-12; discovery exit |
| OD-03 — Start with the three existing products and evolve their own repositories | REPOSITORY_BASELINE_AUDIT_2026-12-23; MASTER_STATE_AND_CONTINUITY_HANDOFF; PRODUCT_BOUNDARIES_AND_ENTITLEMENTS_v1.0 | Repository baselines and independent product boundaries are documented (R) | Current per-repository capability evidence must be refreshed when a specific journey is selected; no child-repository write is authorized here | OD-13; workstream gates |
| OD-04 — Baaravar can extend shop operations to online shops and Iranian marketplaces | ECOSYSTEM_DISCOVERY_BRIEF_v0.2; PRODUCT_INTEGRATION_CONTRACTS_v1.0; FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1; DISCOVERY_EVIDENCE_REGISTER_v0.1 | Strategic use case and provisional integration concepts documented (R) | Real shop/operator need, actual environment access, provider evidence if marketplace is in scope, safe repeatable workflow | OD-11; candidate A or B |
| OD-05 — Yadavar may display business/online-shop events | ECOSYSTEM_DISCOVERY_BRIEF_v0.2; PRODUCT_INTEGRATION_CONTRACTS_v1.0; FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1 | Candidate event journey and generic integration context documented (R) | Event vs offer/ad/reminder/recommendation policy; publisher verification, user consent, lifecycle and E2E proof | OD-15 and OD-11; candidate C |
| OD-06 — Khabavar is first commerce reference/testbed for marketplace and time-bounded campaigns | REFERENCE_COMMERCE_VALIDATION_v1.0; ECOSYSTEM_DISCOVERY_BRIEF_v0.2; FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1 | Reference role and candidate journeys documented (R + owner direction) | Actual workflow proofs for catalog, marketplace and campaign flows; provider access for marketplace route | OD-11; proof selection |
| OD-07 — Plugins may connect existing shops to Baaravar and publish events to Yadavar later | ECOSYSTEM_DISCOVERY_BRIEF_v0.2; OWNER_DIRECTION_AND_OPEN_DECISIONS_v0.1 | Recorded as future opportunity/hypothesis | Target platforms, customer demand, provider/platform constraints, lifecycle/security/support economics | Defer until a proven journey and OD-13 scope |
| OD-08 — Website Builder may follow proven Khabavar patterns | README; REFERENCE_COMMERCE_VALIDATION_v1.0; ECOSYSTEM_ARCHITECTURE_v1.0 | Explicitly positioned as later-stage direction | Repeated validated commerce patterns, customer requirements and generalization boundary | Later product brief; not a first-release assumption |
| OD-09 — Keyavar may become an additional revenue plan | OWNER_DIRECTION_AND_OPEN_DECISIONS_v0.1; PRODUCT_BOUNDARIES_AND_ENTITLEMENTS_v1.0 | Revenue direction recorded; packaging remains open | Value evidence, cost-to-serve, support model, pricing and entitlement ownership | OD-16; commercial discovery |

## 3. Open-decision traceability

Open decisions are tracked as GitHub issues #2–#9 (label `owner-decision`); the issue is a status tracker only and this matrix plus KEY-GOV-002 §4 remain the canonical record.

| Decision | Required input | Current state | Exit artifact |
|---|---|---|---|
| OD-10 — Approve Keyavar mission/outcomes | Owner ratification of mission charter KEY-GOV-004 (element table and flags) plus Discovery Brief review | **Resolved 2026-12-24** — ratified as KEY-GOV-004 v1.0 with wording option b+c+d (its §5); issue #2 closed | KEY-GOV-004 ratified to v1.0 with approved outcome set |
| OD-11 — Select A/B/C or D | Comparable C/P/O evidence, risk/feasibility assessment and owner choice | **Resolved 2026-12-24: A** — selected with the evidence-gate deviation recorded in KEY-GOV-002 §3.1; issue #3 closed | Journey decision recorded in KEY-DISC-002 §7 |
| OD-12 — Select initial segment or sequence both | Comparative customer evidence | **Resolved 2026-12-24: both segments without sequencing**; issue #4 closed | Segment decision recorded in KEY-PROD-001 v1.0 |
| OD-13 — Set first-release scope and non-goals | Selected journey, product boundaries and operational ownership | **Resolved 2026-12-24: journey A block** (KEY-PROD-001 v1.0 §4.1); operational owner d3l4var; issue #5 closed | KEY-PROD-001 v1.0 approved for journey A |
| OD-14 — Select marketplace if B | Customer usage evidence plus official provider access/API/sandbox evidence | Not applicable to journey A; open for future B | Provider selection and access evidence |
| OD-15 — Define Yadavar event semantics | User/publisher research and product policy | Not applicable to journey A; open for future C | Event taxonomy and lifecycle policy |
| OD-16 — Define commercial model | Value proposition, cost-to-serve and pricing research | **Deferred** 2026-12-24 — not a prerequisite for the first proof | Commercial model decision |
| OD-17 — Approve lifecycle/gate policy KEY-GOV-001 | Explicit owner approval | **Resolved 2026-12-24** — KEY-GOV-001 approved (its §10); issue #9 closed | Approval record; no approval inferred from continuation |

## 4. Proof-journey evidence matrix

| Journey | Repository evidence available | Missing evidence before recommendation | Minimum proof boundary (proposed in KEY-DISC-003) | Current disposition |
|---|---|---|---|---|
| A — Baaravar → Khabavar catalog/base price | Product concepts and provisional contract/schema material (R) | Customer/operator and sanitized data (C); environment and repeat-run proof (O); source identity and safe staging validation | Read-only extraction → attributable staging → human review/approval → visible test storefront result | **Selected 2026-12-24 (OD-11)**; proof pending (WA-01…WA-05) |
| B — Khabavar → one marketplace | Khabavar commerce concepts and proposed integration records (R) | Customer/provider choice (C); official API, eligibility and sandbox/access (P); controlled listing reconciliation (O) | One provider, one controlled seller, small approved listing set and independently verifiable marketplace result | Hypothesis only; provider not confirmed |
| C — Khabavar → Yadavar campaign event | Generic Yadavar integration infrastructure and documented concepts (R) | Publisher/user evidence and policy (C/A); consent and lifecycle E2E (O); event semantics and verification | One verified publisher → one approved campaign → opted-in test cohort → attributable event with update/cancel/expiry | Hypothesis only |
| D — bounded discovery before selection | Existing interview guide and evidence register (R) | Actual customer/operator interviews and observed workflows (C); provider research only where customer evidence points to it (P) | Comparable evidence for A/B/C sufficient to assess urgency, consequence, feasibility, containment and ownership | Valid fallback; not a failure |

## 5. Lifecycle gate mapping

| Lifecycle stage in KEY-GOV-001 | Required artifact/evidence | Current Keyavar position | Gate condition |
|---|---|---|---|
| Understand problem, users and outcomes | Discovery Brief, interview/observation evidence, mission and decision record | Mission ratified (KEY-GOV-004 v1.0); discovery artifacts Draft; direct customer evidence **absent** — recorded risk acceptance | Owner accepts problem and outcomes; evidence gaps explicit |
| Initial product documents | Initial Product Brief, actors, journeys, scope, rules, constraints and non-goals | **Approved 2026-12-24 for journey A** — KEY-PROD-001 v1.0 | Owner approves product brief and first proof boundary — done |
| Development/design documents | Requirements, NFRs, domain/data ownership, diagrams, ADRs, contracts, security/privacy and failure design | **Approved 2026-12-24 for journey A** — KEY-ARCH-003 SAD, KEY-REQ-001, KEY-SEC-001, KEY-FAIL-001 v1.0 | Selected workstream requirements and design explicitly reviewed/approved — done |
| Execution/test documents | WBS, traceability, acceptance criteria, test matrix, environments, migration/rollout/rollback | **Approved 2026-12-24 for journey A** — KEY-EXEC-001 v1.0; execution pending | Testable acceptance criteria and evidence plan approved — done |
| Runbook/operational readiness | Setup, deploy/upgrade, monitoring, recovery, support and revocation procedures | **Approved 2026-12-24 for journey A** — KEY-RUN-001 v1.0; operational owner d3l4var; dry-run pending | Named operational owner and recovery/support model accepted — done |
| Implementation/release | Explicit implementation authorization and passed applicable Definition of Ready checklist | **I-1.5 authorized 2026-12-24 for journey A WA-01…WA-05** (KEY-GOV-002 §3.1); product PRs under way; merge owner-approved | All applicable Definition of Ready items and explicit owner authorization pass — done for WA-01…WA-05 |

## 6. Evidence handling rules

1. Keep owner direction, repository evidence, customer evidence, provider evidence, operational proof and approval evidence in separate fields or records.
2. Every repository claim must identify the repository and revision reviewed; refresh it before using it as a current implementation premise.
3. Every operational claim must identify the environment, test scope, repeatability, sanitized result and responsible operator.
4. Provider capability must be supported by current official documentation and access evidence; a marketplace name in a plan is not provider confirmation.
5. A successful schema/contract CI run validates only the artifacts exercised by that workflow. It does not establish runtime integration, customer value or marketplace lifecycle correctness.
6. Negative evidence and failed attempts must be retained with disposition; do not silently remove them from the decision record.
7. No evidence item in this matrix grants permission to access production data, create credentials, deploy, migrate or modify child repositories.

## 7. Immediate next actions

1. KEY-GOV-001 approved 2026-12-24 (OD-17). Journey A selected 2026-12-24 (OD-11/OD-12/OD-13); document set v1.0 approved; I-1.5 authorized for WA-01…WA-05 (KEY-GOV-002 §3.1).
2. Carry out the journey A work packages WA-01…WA-05 per KEY-EXEC-001 v1.0; collect customer evidence (C) during the proof as validation — guide KEY-DISC-004/005, register KEY-DISC-003; D remains the fallback if the proof fails.
3. B and C remain hypotheses for future releases (OD-14/OD-15 open); OD-16 deferred.
4. Acceptance recorded 2026-12-24 (KEY-GOV-002 §3.3): journey A WA-01…WA-05 accepted with criteria 1/2/3/4/5/7 met and 6 partially met; next gate covers persistent staging + second-operator walkthrough, D7 interviews, independent security review and renumber policy for Draft PR #5 (renumber to 0047+ before merge). §6 settings exception list approved and implemented (baaravar `3326887`).
5. Update this matrix whenever a decision or evidence item changes; keep the continuity handoff aligned with the actual branch SHA and CI result.

## 8. Change log

- 2026-12-24 — Created initial traceability across owner directions, open decisions, proof journeys and lifecycle gates. No owner decision or implementation authority added.
- 2026-12-24 — OD-10 exit artifact linked to mission charter KEY-GOV-004; no approval inferred.
- 2026-12-24 — Open decisions linked to tracking issues #2–#9 (label `owner-decision`); no status changed.
- 2026-12-24 — OD-10 and OD-17 resolved (mission charter v1.0, KEY-GOV-001 approved); issues #2 and #9 closed. OD-11…OD-16 remain open.
- 2026-12-24 — OD-11=A, OD-12=both segments, OD-13=A scope block; document set v1.0 approved for journey A; I-1.5 authorized for WA-01…WA-05; operational owner d3l4var; OD-14/OD-15 N/A for A (open for B/C), OD-16 deferred; issues #3, #4, #5 closed (KEY-GOV-002 §3.1).
- 2026-12-24 — Owner acceptance recorded (KEY-GOV-002 §3.3): journey A accepted, criterion 8 met; renumber policy and §6 exception list recorded; remaining owner actions: environment/operator/security reviewer and D7.
