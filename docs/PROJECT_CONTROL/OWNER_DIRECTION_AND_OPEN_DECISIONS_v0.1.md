# Keyavar — Owner Direction & Open Decisions Register

| Field | Value |
|---|---|
| Document ID | KEY-GOV-002 |
| Version | 0.1 |
| Status | Draft register — factual capture of owner-provided direction; OD-10 and OD-17 resolved 2026-12-24; scope, journey and segment still pending |
| Date | 2026-12-23 |
| Scope | Ecosystem direction, product roles, sequencing and unresolved owner decisions |
| Implementation authority | None |

## 1. Purpose

This register prevents repeated discovery of decisions the owner has already communicated, while keeping assumptions and unresolved choices visible. It is a record of owner statements in project conversations, not a substitute for explicit approval of the final mission, first release, commercial journey or technical design.

Status vocabulary:

- **Owner direction recorded:** explicitly stated by the owner; usable as a planning constraint, but not necessarily a complete approved product requirement.
- **Open decision:** the owner has not selected or confirmed a final answer.
- **Evidence required:** cannot be resolved responsibly by architecture review alone.
- **Proposed principle:** present in project drafts but not yet explicitly approved as policy.

## 2. Owner direction recorded

| ID | Direction | Planning consequence | Status |
|---|---|---|---|
| OD-01 | Keyavar coordinates a family of products including Baaravar, Yadavar and Khabavar. | Treat these as the initial ecosystem focus; do not begin by replacing them with one unified product. | Owner direction recorded |
| OD-02 | The target includes both traditional/physical retailers moving into online sales and businesses seeking a digital presence from the outset. | Discovery must consider both segments; first launch segment and acquisition sequence remain open. | Owner direction recorded |
| OD-03 | Initial execution focus is the three existing products and their repositories, updated according to each product's architecture and development structure. | Audit and evolve the existing codebases; do not assume a greenfield rewrite. | Owner direction recorded |
| OD-04 | Baaravar serves Iranian shops and can create additional value through connections to online shops and Iranian marketplaces such as Basalam and Digikala. | Treat channel expansion as a strategic use case; provider-specific access and first marketplace remain to be evidenced. | Owner direction recorded |
| OD-05 | Yadavar is the smart calendar and may display events published by businesses and online shops. | Treat verified business events as a candidate cross-product journey; event semantics, trust, consent and lifecycle remain open. | Owner direction recorded |
| OD-06 | Khabavar is the first online shop developed by the owner and can be used to test marketplace distribution and time-bounded campaigns such as seasonal sales or Black Friday. | Use Khabavar as the initial commerce reference/testbed; do not claim these integrations already work. | Owner direction recorded |
| OD-07 | Plugins may later connect existing online-shop platforms to Baaravar and enable businesses to publish events to Yadavar. | Record plugin opportunities as hypotheses; defer plugin architecture and implementation until workflows are validated. | Owner direction recorded |
| OD-08 | After Khabavar commerce and integration flows are proven, reusable patterns may be extracted into a website-builder product for customized customer sites. | Keep website-builder as a later stage; Khabavar remains a specialist commerce reference until evidence justifies generalization. | Owner direction recorded |
| OD-09 | Keyavar may become an additional revenue plan through product improvements and optional capabilities. | Evaluate packaging, pricing, support and revenue allocation after value and delivery costs are evidenced. | Owner direction recorded |

## 3. Proposed principles requiring explicit confirmation

These principles appear in architecture/governance drafts or are inferred as sensible constraints; they must not be silently upgraded to owner-approved policy:

- Each product remains independently useful; optional integrations should not make core operations depend on a central runtime.
- No direct cross-product database access; integrations use explicit versioned contracts.
- Source-of-truth ownership is preserved and public-facing changes use review/approval where needed.
- User consent, publisher verification, revocation, auditability and data minimization govern Yadavar business-event delivery.
- Marketplace listing success is not treated as proof of order, payment, fulfillment, return or accounting flows.
- Website Builder is extracted only after repeated, supportable commerce patterns are proven.

## 3.1 Gate records after the original register (2026-12-24)

The original register above listed OD-01…OD-17. The following gate records and later owner decisions are kept here so the register stays the single canonical record.

| Record | Date | Decision | Basis |
|---|---|---|---|
| OD-10 | 2026-12-24 | Mission ratified as KEY-GOV-004 v1.0 with wording option b+c+d (names three products, both segments, embeds OD-09 revenue) | Ready-to-apply packet comment 8021857775; owner replied «ادامه بده» selecting the recommended option; amendable on request |
| OD-17 | 2026-12-24 | KEY-GOV-001 lifecycle/document-gate policy approved | Same packet/comment, D6=yes |
| OD-11 | 2026-12-24 | Journey A selected (Baaravar → Khabavar catalog/base-price publication) | Decision list of 2026-12-24 (§4 items 1–10, recommended A for parallel progress); owner replied «ادامه بده»; **explicit deviation:** customer/provider evidence (category C/P) was not collected before selection — recorded as an owner risk acceptance; interviews remain a validation task during the first proof and D stays the fallback if the proof fails |
| OD-12 | 2026-12-24 | Both target segments without sequencing | Same decision list item 2 (recommended) |
| OD-13 | 2026-12-24 | First-release boundary = KEY-PROD-001 v1.0 §4.1 (journey A block) | Same decision list item 3 (recommended) |
| Document set | 2026-12-24 | KEY-ARCH-003, KEY-PROD-001, KEY-REQ-001, KEY-SEC-001, KEY-FAIL-001, KEY-EXEC-001, KEY-RUN-001 approved v1.0 for journey A; NFR-09…NFR-12 numeric targets approved | Same decision list items 4 and 9 |
| Operational owner | 2026-12-24 | First-proof operational/support owner: d3l4var (owner) | Same decision list item 5 |
| I-1.5 implementation authorization | 2026-12-24 | Authorized for journey A work packages WA-01…WA-05 in `d3l4var/baaravar` and `d3l4var/khabavar`, each as a PR referencing its spec/contract and acceptance tests; merge remains owner-approved; no `main` push outside a PR | Same decision list item 9; KEY-GOV-001 §7 Definition of Ready satisfied by the approved v1.0 document set |

Open decisions after these records: OD-14 (#6, only if B), OD-15 (#7, only if C), OD-16 (#8, deferred). External evidence (D7) remains an obligation of the owner/team and is recorded in KEY-DISC-003.

## 3.2 Proposed journey-A acceptance packet — awaiting owner signature (2026-12-24)

**Status: accepted 2026-12-24 — see §3.3.** The proposal text below is retained as originally presented; the owner acceptance and resulting directions are recorded in §3.3.

### A. Criteria summary (detail: KEY-EXEC-001 §3.1)

| # | Criterion | Status |
|---|---|---|
| 1 | Candidate block frozen/approved; NFR targets filled | Met |
| 2 | Requirements tested on named CI runs on exact SHAs | Met (local); NFR 9/10/12 measured locally (KEY-DISC-003 §13) |
| 3 | Contract validator passes on implemented payloads incl. negatives; schema/OpenAPI/implementation agree | Met |
| 4 | Negative/failure matrix incl. auth, replay, expiry, malformed input, downtime/retry exhaustion, crash/restart | Met (local drills, KEY-DISC-003 §12) |
| 5 | Security checklist KEY-SEC-001 §7 complete; no secret in tree/log/output; secret scanning green | Met (local evidence, KEY-SEC-001 §7.1); independent security review absent |
| 6 | Operator walkthrough in target test environment; backup/restore and rollback demonstrated | Partially met — local runbook walkthrough incl. backup/restore/rollback done; independent environment + second operator pending |
| 7 | Evidence in KEY-DISC-003 with environment identity, sanitized results, named operator, classification; no claim exceeds execution | Met — KEY-DISC-003 §11, §12, §13 |
| 8 | Owner records acceptance and the next gate | **Not met — this section proposes the record** |

### B. Implementation SHAs covered by the evidence

- Baaravar: `d4c8000` (partner API, WA-02) and `3569c25` (log-capture test).
- Khabavar: `82112f6` (consumer base, PR #8) with follow-up fixes/tests `31f63bf`, `90ab0b1`, `76c640a`, `6cf7f29`, `7f76c35`, `7ae7c3c`, `a270dce`, `542f2c9`, `2e33512` (migrations up to `000018`).
- Keyavar: this repository's `main` (documentation and contract validator; WA-04 fixture matrix `4a0e3d3`).

### C. Known gaps before any production claim

- No persistent staging/production host; NFR numbers are local-loopback indicative only (KEY-DISC-003 §13 limits).
- Criterion 6: independent environment and second-operator walkthrough not executed.
- No independent security-reviewer sign-off (KEY-SEC-001 §7.1 is a self-assessment against tests/CI).
- D7 customer/operator validation interviews not yet collected (open risk acceptance from 2026-12-24).
- Baaravar Draft PR #5 still carries migrations 0045–0060; migration-renumber policy undecided.

### D. Proposed acceptance wording (optional; owner may edit freely)

> WA-01…WA-05 for journey A (Baaravar → Khabavar catalog/price snapshot) is accepted on the evidence recorded in KEY-DISC-003 §11–§13, with criteria 1/2/3/4/5/7 met, criterion 6 partially met (local runbook walkthrough + backup/restore/rollback; independent environment pending) and criterion 8 completed by this record. The next gate covers: a persistent staging environment and independent second-operator runbook walkthrough; D7 validation interviews; an independent security review; and resolution of the migration-renumber policy before any further Baaravar migration work is merged. I-1.5 scope is extended to defect fixes found during these activities only.

### E. Open owner decisions (listed in order of dependency)

1. Accept, amend or reject the proposed record in D and state the next gate (criterion 8).
2. Migration-renumber policy if Baaravar Draft PR #5 (0045–0060) is to merge.
3. KEY-SPEC §6 identity-exception list (system keys such as UI/calendar settings).
4. Name the target environment and second operator for the runbook walkthrough, and the independent security reviewer.
5. Start D7 interviews (KEY-DISC-004 / KEY-DISC-005) for validation evidence.

## 3.3 Owner acceptance and directions recorded — 2026-12-24

Owner message on 2026-12-24 («عیب یابی کن و ادامه بده بترتیب پیشنهادات») accepted the proposal in §3.2 D and directed execution of the open items in listed order. Records:

1. **WA-05 acceptance (criterion 8 of KEY-EXEC-001 §3):** journey A WA-01…WA-05 is accepted on the evidence in KEY-DISC-003 §11–§13 with criteria 1/2/3/4/5/7 met, criterion 6 partially met (local runbook walkthrough including backup/restore/rollback; independent environment and second operator pending) and criterion 8 completed by this record. The next gate covers: a persistent staging environment with an independent second-operator runbook walkthrough; D7 validation interviews; an independent security review; and the migration-renumber policy below. I-1.5 scope is extended to defect fixes found during these activities only.
2. **Migration-renumber policy:** WA-01 (`0045_installation_identity`) and WA-02 (`0046_partner_catalog_snapshots`) remain as merged on baaravar main. Draft PR #5, which currently carries `0045`–`0049`, MUST rebase and renumber its migrations to start at `0047` before any merge; future baaravar migrations take numbers above the highest applied on main.
3. **KEY-SPEC §6 exception list:** approved editable `is_system = 1` keys: `ui/calendar`, `ui/language`, `backup/auto_enabled`, `backup/interval_hours`, `backup/max_versions`, `general/shop_name`, `general/shop_phone`, `general/shop_address`. Every other `is_system = 1` row — including `general/currency`, `general/installation_id` and any future system key — MUST be rejected until explicitly added to this list. Implemented in baaravar PR #12 → main `3326887` (generic guard in `internal/settings`Service.Set plus extended `guard_test.go`); KEY-SPEC-BAARAVAR-ID-001 §6 amended in this same PR.
4. **Not yet assigned (owner action):** the target environment for the independent runbook walkthrough, the second operator, and the independent security reviewer.
5. **Not yet scheduled (owner/team action):** D7 validation interviews using KEY-DISC-004 / KEY-DISC-005; results registered in KEY-DISC-003.

## 4. Open owner decisions

Each open decision is tracked as a GitHub issue labelled `owner-decision` on `d3l4var/keyavar`: OD-10 #2, OD-11 #3, OD-12 #4, OD-13 #5, OD-14 #6, OD-15 #7, OD-16 #8, OD-17 #9. The issues track status only; the register below remains the canonical record, and closing an issue requires recording the decision here.

| ID | Decision needed | Why it matters | Required input |
|---|---|---|---|
| OD-10 | Approve one concise Keyavar mission and intended outcomes. | Becomes the authority for product briefs and prioritization. | **Resolved 2026-12-24** — mission ratified with option b+c+d in [KEY-GOV-004 v1.0 §5](ECOSYSTEM_MISSION_CHARTER_v1.0.md); issue #2 closed |
| OD-11 | Choose the first commercial proof journey: A Baaravar→Khabavar catalog/price; B Khabavar→one marketplace; C Khabavar→Yadavar campaign; or D bounded discovery before selection. | Determines which workflow receives the first product brief and evidence effort. | **Resolved 2026-12-24: A (Baaravar → Khabavar catalog/base-price publication)** — §4.1; issue #3 closed |
| OD-12 | Select the initial priority segment or explicitly launch discovery across both without sequencing. | Determines onboarding, sales motion and first acceptance criteria. | **Resolved 2026-12-24: both segments without sequencing** — §4.1; issue #4 closed |
| OD-13 | Define the first release boundary and explicit non-goals across the three products. | Prevents an unbounded ecosystem program. | **Resolved 2026-12-24: journey A scope block** (KEY-PROD-001 v1.0 §4.1) — §4.1; issue #5 closed |
| OD-14 | Choose the first marketplace provider, if journey B is selected. | Provider API, account eligibility and sandbox constraints materially change the design. | Not applicable to journey A; open for future B — issue #6 stays open |
| OD-15 | Confirm what constitutes a Yadavar event versus an offer, advertisement, reminder or recommendation. | Changes consent, display, ranking, expiry and calendar behavior. | Not applicable to journey A; open for future C — issue #7 stays open |
| OD-16 | Define the commercial model for product plans, plugins and future website-builder delivery. | Determines entitlement, support, billing and operational ownership. | **Deferred** 2026-12-24 — not a prerequisite for the first proof; issue #8 stays open |
| OD-17 | Approve the formal development lifecycle/gate policy in KEY-GOV-001. | Establishes mandatory document and implementation gates across workstreams. | **Resolved 2026-12-24** — KEY-GOV-001 approved (its §10 approval record); issue #9 closed |

## 5. Evidence status at this revision

- Owner-provided direction OD-01 through OD-09 is recorded from project conversation.
- No customer/operator interviews or workflow observations are evidenced in the repository at this revision.
- No provider sandbox/access confirmation is evidenced for Basalam, Digikala or another marketplace.
- No operational end-to-end proof is established for Baaravar↔Khabavar, Khabavar↔marketplace or Khabavar→Yadavar.
- Repository contracts, schemas, tests and CI are repository evidence only; they do not close customer, provider or operational evidence gaps.

## 6. Gate sequence

1. ~~Confirm or amend OD-01 through OD-09 and ratify the concise mission (OD-10; draft text in KEY-GOV-004).~~ **Done 2026-12-24:** mission ratified as KEY-GOV-004 v1.0 (wording b+c+d, §5); OD-01…OD-09 remain as recorded owner direction.
2. ~~Gather comparable customer/operator evidence across both intended segments.~~ **Not completed before OD-11:** owner selected A without C/P evidence and recorded the risk acceptance in §3.1; interviews using KEY-DISC-004/005 continue during the first proof as validation; D is the fallback if the proof fails.
3. ~~Compare A/B/C using customer urgency, commercial consequence, proof feasibility, failure containment and operational ownership; select D if evidence is insufficient.~~ **Bypassed by owner decision 2026-12-24** (§3.1).
4. ~~Owner selects the first journey (OD-11), initial segment and release boundary (OD-12/OD-13).~~ **Done 2026-12-24:** OD-11=A, OD-12=both segments, OD-13=KEY-PROD-001 §4.1 block (§3.1).
5. ~~Produce and approve the Initial Product Brief and journey-specific requirements.~~ **Done 2026-12-24:** KEY-PROD-001 v1.0 and KEY-REQ-001 v1.0 approved for journey A.
6. ~~Only then produce development/design specifications, execution/test documents and runbooks in the lifecycle order defined by KEY-GOV-001.~~ **Done 2026-12-24:** SAD KEY-ARCH-003 v1.0, security KEY-SEC-001 v1.0, failure KEY-FAIL-001 v1.0, execution/test KEY-EXEC-001 v1.0, runbook KEY-RUN-001 v1.0 approved for journey A.
7. ~~Implementation remains blocked until all applicable gates and the explicit implementation authorization pass.~~ **I-1.5 authorized 2026-12-24 for journey A WA-01…WA-05** (§3.1): product-repository PRs may proceed under the approved specs; merges remain owner-approved; execution and evidence still required for acceptance.

## 7. Change log

- 2026-12-23 — Initial capture of owner direction and open decisions. No implementation authority granted.
- 2026-12-24 — OD-10 ratification target linked to mission charter KEY-GOV-004 (ECOSYSTEM_MISSION_CHARTER_v0.1). No new owner decision recorded.
- 2026-12-24 — Open decisions OD-10…OD-17 linked to tracking issues #2–#9 (label `owner-decision`). No decision recorded; all eight remain open.
- 2026-12-24 — OD-10 resolved: mission ratified as KEY-GOV-004 v1.0 (wording option b+c+d recorded in its §5); issue #2 closed. OD-11…OD-17 remain open.
- 2026-12-24 — OD-17 resolved: KEY-GOV-001 approved (see its §10 approval record); issue #9 closed.
- 2026-12-24 — §3.1 added: OD-11=A, OD-12=both segments, OD-13=A scope block, document set v1.0 approved, NFR targets approved, operational owner d3l4var, I-1.5 authorized for WA-01…WA-05; OD-14/OD-15 N/A for A (open for future B/C), OD-16 deferred; evidence-gate deviation recorded as owner risk acceptance; issues #3, #4, #5 closed.
- 2026-12-24 — §3.2 added: proposed journey-A acceptance packet (criteria summary, covered SHAs, gaps, optional acceptance wording, open owner decisions) — awaiting owner signature; no decision recorded.
- 2026-12-24 — §3.2 accepted via §3.3: WA-05 acceptance recorded (criterion 8), migration-renumber policy (Draft PR #5 renumbers to 0047+), KEY-SPEC §6 exception list approved and implemented (baaravar `3326887`); items 4–5 (environment/operator/reviewer, D7) remain open.
