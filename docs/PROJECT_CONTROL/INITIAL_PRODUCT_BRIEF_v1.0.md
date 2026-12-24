# Keyavar — Initial Product Brief v0.1 (scope-conditional draft)

| Field | Value |
|---|---|
| Document ID | KEY-PROD-001 |
| Version | 1.0 |
| Status | **Approved for journey A** — 2026-12-24 (OD-11=A, OD-12=both segments, OD-13=A scope block; recorded in KEY-GOV-002 §4.1) |
| Date | 2026-12-24 |
| Scope | First commercial proof for the Keyavar ecosystem; one journey, one bounded scope |
| Implementation authority | None |

This is the Initial Product Brief required by `DEVELOPMENT_LIFECYCLE_AND_DOCUMENT_GATES_v1.0.md` (KEY-GOV-001). It follows the owner's 2026-12-24 direction to prepare the document pack. Because no journey has been selected yet, the brief is **scope-conditional**: sections 4–7 contain one block per candidate (A/B/C) and the owner fills the selection by resolving OD-11…OD-13. Nothing here authorizes implementation, API design or a product-repository change.

## 1. Problem statement (from Discovery, evidence status honest)

- **Working hypothesis:** Iranian small businesses operate a physical/traditional shop and/or need a professional digital presence; their recurring work (catalog and price maintenance, online sales channel operation, publishing time-bounded campaigns/events) is duplicated, delayed or lost across disconnected tools.
- **What is evidenced today:** repository-level (R) capability facts only — recorded in `DISCOVERY_EVIDENCE_REGISTER_v0.1.md` (KEY-DISC-003) §2.1; owner direction OD-01…OD-09.
- **What is NOT evidenced:** any customer/operator (C) interview, operational (O) repeat-run or provider (P) access. No customer problem is validated yet. If the owner selects D, this brief stays a placeholder until discovery continues.
- **Mission authority:** `ECOSYSTEM_MISSION_CHARTER_v1.0.md` (KEY-GOV-004, ratified 2026-12-24) — three existing products (Yadavar, Baaravar, Khabavar) for both target segments, with an additional revenue path.

## 2. Actors and roles

| Actor | Role in the first proof | Notes |
|---|---|---|
| Shop operator / business owner | Operates the local shop system and approves catalog/price publication | Target segment `[OD-12 — TBD: traditional retailer moving online / digital-first business / both]` |
| Online-shop operator | Reviews staged items, owns storefront approval and publication | Khabavar-side actor |
| End user (calendar user) | Decides on suggested events, opts in/out of delivery | Only relevant if C is selected |
| Marketplace seller account (provider side) | Lists approved items on one external marketplace | Only relevant if B is selected |
| Owner | Gate approvals: journey, segment, scope, implementation authorization | Approves OD-11…OD-13 and I-1.5 |
| Operational/support owner (first proof) | Executes the runbook, owns incidents and evidence records | **d3l4var (owner)** — recorded 2026-12-24 |
| Implementer / reviewer | Builds and reviews product-repository PRs after the I-1.5 gate | No runtime access to customer data without consent |

## 3. Value hypothesis and measurable outcome

| Candidate | Value hypothesis | Smallest measurable outcome |
|---|---|---|
| A — Baaravar → Khabavar | Avoid re-entering catalog/price data; publish an approved subset online | An operator selects items in Baaravar, sees them in a reviewable Khabavar staging view with source attribution, approves, and a test storefront shows the same base prices; repeat runs converge with no duplicates |
| B — Khabavar → marketplace | Reach customers on a channel they already use without changing core operations | One controlled seller account, a small approved listing set, visible on the marketplace, reconcilable back to source — listing-only unless lifecycle is separately proven |
| C — Khabavar → Yadavar | Let verified business campaigns reach interested users in their calendar | One verified publisher creates one campaign; one opted-in test cohort sees an attributable event that can be updated, cancelled and expires correctly |

Success measures are fixed per candidate in §6 and the execution/test documents once OD-11 is chosen.

## 4. Scope of the first release — journey A selected 2026-12-24 (B, C and D blocks retained but not selected)

Selection record: OD-11 = A (issue #3), OD-12 = both segments without sequencing (issue #4), OD-13 = the §4.1 scope block (issue #5), recorded in KEY-GOV-002 §4.1. Blocks §4.2, §4.3 and §4.4 are not part of this release; they stay in the document for future journeys.

### 4.1 ACTIVE — A: Baaravar catalog/base-price publication

- **In scope:** read-only projection of selected products, sellable units and base sale prices from a Baaravar installation to Khabavar; source identity (`source_instance_id`, product, product-unit); immutable snapshot with paging; consumer-side mapping/staging; operator review and explicit publish; repeatability and tombstone handling. Contract reference: `CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.2.md` (conditional design candidate).
- **Out of scope:** stock availability or reservation, orders, accounting entries, marketplace publishing, Yadavar events, automatic public price publication, purchase cost/margin/contact/customer data.
- **Prerequisite:** Baaravar installation identity implemented and verified (I-1.5 PR) — today only specified.

### 4.2 NOT SELECTED — B: one marketplace channel

- **In scope:** one provider chosen by the owner (OD-14), one controlled seller account, a small approved listing set, mapping of listing fields and categories, reconciliation of the listing result.
- **Out of scope:** multi-vendor marketplace operation, order/fulfillment/return/accounting automation unless separately evidenced and approved, multiple providers, paid promotion inside the marketplace.
- **Prerequisite:** official provider access and sandbox eligibility evidence (P) — currently only public docs scanned for Basalam; Digikala unknown.

### 4.3 NOT SELECTED — C: verified campaign event

- **In scope:** one verified publisher, one time-bounded campaign with explicit start/end and update/cancel, one opted-in test cohort, delivery to Yadavar as an attributable event with lifecycle handling; event taxonomy decided in OD-15.
- **Out of scope:** broad publisher onboarding, paid placement or ranking effects, private calendar/task/note disclosure, general-purpose notification platform.
- **Prerequisite:** publisher verification and consent policy design (OD-15) and a product-level decision on event semantics.

### 4.4 NOT SELECTED — D: bounded discovery

No product scope is opened; the deliverables are completed interviews and evidence entries per KEY-DISC-003, then a re-review of this brief.

## 5. Rules and constraints (apply to every candidate)

1. Product autonomy: no product may depend on another product's runtime or on Keyavar (D-1); Baaravar core stays local-first and offline-capable (D-2).
2. No direct cross-product database access; only versioned, scoped contracts (D-3).
3. One owner per data item; `source_system + source_instance_id + source_product_id + source_product_unit_id` is the identity tuple where applicable.
4. Money is integer rial (IRR); no floats; no Toman conversion in payloads. Unit conversion is an exact positive rational; equal unit labels are not evidence of equivalence.
5. Timestamps are UTC and end in `Z`; identifiers are non-space printable ASCII; idempotent creates; immutable snapshots; cursors opaque.
6. Privacy/consent: opt-in delivery, immediate revocation, no private calendar content to publishers; no customer/contact/accounting data in integration payloads.
7. Organic relevance is independent of payment; sponsored content is always labelled and is out of scope for the first proof.
8. Fail closed on missing/malformed installation identity for partner surfaces; local core operations continue.
9. Secrets are hashed, never logged, never returned in generic settings responses; TLS mandatory at network boundaries.
10. Claims in any artifact must be classified (R/O/C/P/A); design and CI are never proof of runtime.

## 6. Success and acceptance framework (numbers fixed in the execution/test documents)

| Dimension | Acceptance shape (draft) |
|---|---|
| Functional correctness | The candidate's minimum proof boundary works end-to-end in the agreed test environment with the recorded operator steps |
| Data semantics | Rial/unit/identity rules hold; negative cases rejected (contract validator green is a precondition, not proof) |
| Idempotency/replay | Replaying the same operation yields no duplicate records; conflicts surfaced, not silently overwritten |
| Failure behaviour | Auth/scope/installation failures fail closed; partial failures quarantined and visible; rollback path documented |
| Privacy/consent | No out-of-scope data exported; consent/revocation recorded where user data is involved |
| Auditability | Producer and consumer audit events exist with correlation IDs and no secrets |
| Operability | Setup, backup/restore, upgrade and rollback steps executed by a named operator from the runbook |
| Performance | Latency/throughput/limits fixed per journey (contract defaults: page 200, max 500, ≤100k items/snapshot); targets **TBD** in the execution documents |

## 7. Non-goals (all candidates)

Website builder, plugin marketplace/third-party extensions, paid ranking/advertising, customer/contact data transfer, payments, SMS, cloud dependency for local operations, production activation, multi-store per Baaravar installation, generic integration runtime in Keyavar, and any change to Yadavar/Baaravar/Khabavar `main` before the I-1.5 gate.

## 8. Assumptions, dependencies and risks

| Item | Type | Disposition |
|---|---|---|
| Real customer/operator willing to test and supply sanitized data | Dependency (C) | Open — owner/team must recruit (KEY-DISC-004 §11) |
| Provider access/sandbox if B | Dependency (P) | Open — Basalam public docs confirmed; eligibility unverified; Digikala docs unconfirmed |
| Installation identity implementation if A | Dependency (design accepted, code not authorized) | Behind I-1.5; T-0 closed |
| Staging/provenance fields in Khabavar if A | Gap (R evidence) | No `source_*`/provenance columns or staging tables exist; must be designed in the development documents |
| Publisher verification/consent policy if C | Gap | Must be decided in OD-15 and designed |
| Secret-scanning gate failing in Khabavar CI | Risk | Investigate before any Khabavar release claim |
| Stale product docs vs code | Risk | Always cite SHA; refresh evidence before use |
| Scope creep into website builder/plugins | Risk | Deferred by OD-07/OD-08; out of scope here |

## 9. Open decisions — status at v1.0 approval (2026-12-24)

Resolved by the owner on 2026-12-24 (recorded in KEY-GOV-002 §4.1): **OD-11 = A** (journey), **OD-12 = both segments without sequencing**, **OD-13 = the §4.1 scope block**. **OD-16** is deferred (not a prerequisite for the first proof). **OD-14** and **OD-15** are not applicable to journey A and remain open for future B/C work. Customer/provider evidence (D7) was not collected before the selection; this is recorded as an explicit owner risk acceptance and the interviews remain a validation task during the first proof.

| Decision | Status | Issue |
|---|---|---|
| OD-11 — journey A/B/C/D | **Resolved: A** | #3 closed |
| OD-12 — first segment | **Resolved: both segments without sequencing** | #4 closed |
| OD-13 — first-release boundary & non-goals | **Resolved: §4.1 block** | #5 closed |
| OD-14 — marketplace provider | N/A for journey A; open for future B | #6 open |
| OD-15 — Yadavar event semantics | N/A for journey A; open for future C | #7 open |
| OD-16 — commercial model | Deferred — not a prerequisite for the first proof | #8 open |

## 10. Traceability

- Governance: KEY-GOV-001 (lifecycle, approved), KEY-GOV-002 (OD register), KEY-GOV-003 (matrix), KEY-GOV-004 (mission v1.0), KEY-GOV-006 (document pack register).
- Discovery: KEY-DISC-001…005 (brief, journey brief, evidence register, interview guide, record template).
- Architecture/design: KEY-ARCH-003 (SAD v0.1), KEY-ARCH-001/002, KEY-INT-001, KEY-INT-I1 v0.2 + OpenAPI + JSON Schema, KEY-ADR-BAARAVAR-ID-001 / KEY-SPEC-BAARAVAR-ID-001.
- Audits: KEY-AUD-REPO-001, KEY-AUDIT-BAARAVAR-I1-001.

## 11. Change log

- 2026-12-24 — Created v0.1 scope-conditional Initial Product Brief per owner's document-pack direction; no journey, segment or scope selected; no implementation authorization.
- 2026-12-24 — Approved v1.0 for journey A: OD-11=A, OD-12=both segments, OD-13=§4.1 block; §4.1 marked ACTIVE, §4.2–§4.4 NOT SELECTED; operational owner recorded; file renamed from `INITIAL_PRODUCT_BRIEF_v0.1.md`.
