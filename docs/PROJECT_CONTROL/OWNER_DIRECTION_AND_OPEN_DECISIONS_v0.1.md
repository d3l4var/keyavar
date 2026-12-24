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

## 4. Open owner decisions

Each open decision is tracked as a GitHub issue labelled `owner-decision` on `d3l4var/keyavar`: OD-10 #2, OD-11 #3, OD-12 #4, OD-13 #5, OD-14 #6, OD-15 #7, OD-16 #8, OD-17 #9. The issues track status only; the register below remains the canonical record, and closing an issue requires recording the decision here.

| ID | Decision needed | Why it matters | Required input |
|---|---|---|---|
| OD-10 | Approve one concise Keyavar mission and intended outcomes. | Becomes the authority for product briefs and prioritization. | **Resolved 2026-12-24** — mission ratified with option b+c+d in [KEY-GOV-004 v1.0 §5](ECOSYSTEM_MISSION_CHARTER_v1.0.md); issue #2 closed |
| OD-11 | Choose the first commercial proof journey: A Baaravar→Khabavar catalog/price; B Khabavar→one marketplace; C Khabavar→Yadavar campaign; or D bounded discovery before selection. | Determines which workflow receives the first product brief and evidence effort. | Customer/operator and operational/provider evidence plus owner choice |
| OD-12 | Select the initial priority segment or explicitly launch discovery across both without sequencing. | Determines onboarding, sales motion and first acceptance criteria. | Comparative customer evidence |
| OD-13 | Define the first release boundary and explicit non-goals across the three products. | Prevents an unbounded ecosystem program. | Approved journey and scope |
| OD-14 | Choose the first marketplace provider, if journey B is selected. | Provider API, account eligibility and sandbox constraints materially change the design. | Customer usage evidence and official provider confirmation |
| OD-15 | Confirm what constitutes a Yadavar event versus an offer, advertisement, reminder or recommendation. | Changes consent, display, ranking, expiry and calendar behavior. | User/publisher research and product policy |
| OD-16 | Define the commercial model for product plans, plugins and future website-builder delivery. | Determines entitlement, support, billing and operational ownership. | Value proposition, cost-to-serve and pricing research |
| OD-17 | Approve the formal development lifecycle/gate policy in KEY-GOV-001. | Establishes mandatory document and implementation gates across workstreams. | **Resolved 2026-12-24** — KEY-GOV-001 approved (its §10 approval record); issue #9 closed |

## 5. Evidence status at this revision

- Owner-provided direction OD-01 through OD-09 is recorded from project conversation.
- No customer/operator interviews or workflow observations are evidenced in the repository at this revision.
- No provider sandbox/access confirmation is evidenced for Basalam, Digikala or another marketplace.
- No operational end-to-end proof is established for Baaravar↔Khabavar, Khabavar↔marketplace or Khabavar→Yadavar.
- Repository contracts, schemas, tests and CI are repository evidence only; they do not close customer, provider or operational evidence gaps.

## 6. Gate sequence

1. ~~Confirm or amend OD-01 through OD-09 and ratify the concise mission (OD-10; draft text in KEY-GOV-004).~~ **Done 2026-12-24:** mission ratified as KEY-GOV-004 v1.0 (wording b+c+d, §5); OD-01…OD-09 remain as recorded owner direction.
2. Gather comparable customer/operator evidence across both intended segments.
3. Compare A/B/C using customer urgency, commercial consequence, proof feasibility, failure containment and operational ownership; select D if evidence is insufficient.
4. Owner selects the first journey (OD-11), initial segment and release boundary (OD-12/OD-13).
5. Produce and approve the Initial Product Brief and journey-specific requirements.
6. Only then produce development/design specifications, execution/test documents and runbooks in the lifecycle order defined by KEY-GOV-001.
7. Implementation remains blocked until all applicable gates and the explicit implementation authorization pass.

## 7. Change log

- 2026-12-23 — Initial capture of owner direction and open decisions. No implementation authority granted.
- 2026-12-24 — OD-10 ratification target linked to mission charter KEY-GOV-004 (ECOSYSTEM_MISSION_CHARTER_v0.1). No new owner decision recorded.
- 2026-12-24 — Open decisions OD-10…OD-17 linked to tracking issues #2–#9 (label `owner-decision`). No decision recorded; all eight remain open.
- 2026-12-24 — OD-10 resolved: mission ratified as KEY-GOV-004 v1.0 (wording option b+c+d recorded in its §5); issue #2 closed. OD-11…OD-17 remain open.
- 2026-12-24 — OD-17 resolved: KEY-GOV-001 approved (see its §10 approval record); issue #9 closed.
