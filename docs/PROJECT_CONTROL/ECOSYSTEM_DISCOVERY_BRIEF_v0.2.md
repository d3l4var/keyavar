# Keyavar — Ecosystem Discovery Brief

| Field | Value |
|---|---|
| Document ID | KEY-DISC-001 |
| Version | 0.2 |
| Status | Draft — owner validation required |
| Date | 2026-12-23 |
| Scope | Keyavar ecosystem as a whole; not an implementation specification |

## 1. Why this document exists

Before selecting technical solutions or implementing integrations, Keyavar needs one agreed description of the problem the ecosystem is intended to solve, the people it serves, the value expected from the products working together, and the boundaries that must remain independent.

This brief separates information already recorded in repository documents from hypotheses and unanswered questions. It is not an approval of every previously written architectural choice.

## 2. Current working understanding (to validate)

Keyavar is intended to coordinate a family of independently useful products under a coherent ecosystem:

- **Yadavar:** personal calendar, goals, planning, tasks, notes and relevant opportunities.
- **Baaravar:** local-first shop operations, including products, units, prices, sales, purchasing, inventory and accounting.
- **Khabavar / Commerce:** online storefront and commerce workflows; intended to act as the first reference implementation for proving commerce integrations.
- **Keyavar platform capabilities:** shared integration conventions and, only where justified, identity, organization, authorization, event delivery, consent, synchronization and audit capabilities.

The working hypothesis is that users should gain meaningful cross-product workflows without forcing every product to depend on a central service or surrender ownership of its core data.

**This is a summary of the current repository direction, not yet a validated final product charter.**

## 2.1 Owner-provided direction captured on 2026-12-23 (still subject to full Discovery approval)

The owner clarified the intended commercial direction:

- Keyavar should serve **both** (a) traditional/physical retailers that want to expand into online sales and (b) businesses that want to establish a digital presence from the outset. Both are target segments; their launch sequencing and first acquisition path remain open.
- The initial product focus is the three existing repositories: **Baaravar**, **Yadavar** and **Khabavar**. The intention is to improve and use these products according to their existing product architectures rather than starting with a new unified application.
- **Baaravar** serves Iranian shops through accounting and shop operations, with a future/optional path to online storefronts and Iranian marketplaces to expand sales channels.
- **Yadavar** is the smart calendar. A business or online shop may publish relevant events/campaigns for users to discover in Yadavar, subject to publisher trust, consent, relevance and user controls.
- **Khabavar** is the first online shop developed by the owner and is intended to be the initial commerce reference environment. It may publish campaigns (for example seasonal sales or Black Friday) and connect to Iranian marketplaces. These flows must be proven with real end-to-end tests before being treated as working capabilities.
- Reusable plugins may later connect existing online-shop platforms to Baaravar and allow verified businesses to publish events to Yadavar. This is a product opportunity, not an approved plugin architecture or implementation scope.
- After Khabavar's commerce and integration journeys have been validated, reusable patterns may be extracted into a **website-builder** product that can deliver customized sites for different businesses. This is a later-stage direction; Khabavar's current specialist domain must not be assumed to be a generic website-builder architecture.
- Keyavar may create additional revenue through product improvements, optional integrations/plugins and the later website-builder offering. Pricing, packaging, support and revenue allocation are still open.

This owner input narrows the Discovery direction but does not yet approve the complete mission, first journey, MVP boundary, business model or technical architecture.

## 3. Problem statements to validate

The following are candidate problem statements, not approved claims:

1. Shop owners may need to maintain product and price information across local accounting/POS and online sales channels without unsafe manual duplication.
2. Online orders and marketplace activity may need a reliable path into shop operations while preserving accounting and inventory integrity.
3. People may benefit from receiving relevant, trustworthy business events and offers in Yadavar without exposing private calendar, task or financial information.
4. Multiple independent products may need consistent integration, identity, consent, audit and recovery conventions without becoming one tightly coupled application.

For each statement, discovery must identify actual users, current workaround, frequency, cost/risk, evidence and priority.

## 4. Candidate ecosystem outcomes

These outcomes need owner prioritization and measurable targets:

- A shop can maintain a clear source of truth for products, units and base prices.
- A shop can publish and reconcile online catalog and order flows without duplicate or financially inconsistent effects.
- A user can receive timely, non-duplicated and controllable business notifications.
- A user can discover relevant opportunities with clear provenance, expiry and separation of organic versus sponsored content.
- Each product remains useful when other products, the internet or optional services are unavailable.
- Integrations can be revoked, recovered and audited without corrupting source data.

No target values, launch dates or service-level objectives are assumed in this draft.

## 5. Actors and stakeholders (candidate list)

- Individual Yadavar user
- Shop owner / operator using Baaravar
- Storefront owner / content manager using Khabavar
- Shop employee with restricted operational permissions
- Marketplace provider / channel operator
- Verified business or campaign publisher
- Ecosystem administrator / support operator
- Third-party extension developer (future capability)

Discovery must confirm which actors are real for the first release and which are future possibilities.

## 6. Candidate end-to-end journeys

These are discovery scenarios, not approved feature requirements:

1. Maintain a product and its sellable units in Baaravar; selectively publish a storefront representation in Khabavar.
2. Propose a price change from the source system; review and approve the public price in the storefront before publication.
3. Receive an online order; validate availability and safely record the accepted operation in the shop system.
4. Publish a campaign through Khabavar; deliver a verified, time-bounded event to opted-in Yadavar users.
5. Present a discounted product opportunity with reliable price provenance, canonical destination, expiry and user controls.
6. Connect a marketplace and reconcile listings, orders, cancellations and returns.
7. Continue core local shop operations during loss of internet or ecosystem services, then recover optional synchronization safely.

For each journey, discovery must specify trigger, actor, preconditions, normal path, alternate paths, failure path, data exchanged, consent/authorization, business effect and measurable success.

## 7. Candidate non-goals / boundaries

The following principles are already present in repository architecture and should be confirmed as product policy:

- Do not turn Keyavar into a mandatory central runtime dependency for local product operations.
- Do not allow direct database access across product boundaries.
- Do not let optional commerce subscriptions disable core accounting/POS workflows.
- Do not expose private Yadavar content or Baaravar financial/cost data to publishers or storefronts without explicit, purpose-limited authorization.
- Do not equate an advertisement, recommendation or click with a reservation, order or accounting transaction.
- Do not claim a marketplace, event, notification or synchronization integration works until it has passed real end-to-end verification.
- Do not execute untrusted third-party extension code inside a product's core process.

These are proposed constraints for owner confirmation, not permission to implement them without further design.

## 8. Existing decisions, assumptions and unknowns

### Owner direction already recorded (see KEY-GOV-002; full Discovery approval still pending)

- Keyavar coordinates the product family without replacing it with one unified application (OD-01); the initial execution focus is the three existing products: Baaravar, Yadavar and Khabavar, evolved in their own repositories according to their existing architectures (OD-03).
- Both traditional/physical retailers moving online and businesses seeking a digital presence from the outset are target segments; initial sequencing is open (OD-02).
- Khabavar is the first specialist online shop developed by the owner and the intended initial reference commerce/test environment (OD-06).
- Baaravar may connect to online shops and Iranian marketplaces (OD-04); Yadavar may display relevant business events (OD-05); plugins and a later website-builder are future opportunities, not approved implementation scope (OD-07, OD-08).
- Keyavar may create additional revenue through product improvements and optional capabilities (OD-09).
- The working draft mission text was maintained canonically in KEY-GOV-004; it was **ratified on 2026-12-24** as `ECOSYSTEM_MISSION_CHARTER_v1.0.md` (OD-10 resolved, wording option b+c+d; see its §5). The mission may now be cited as approved; it still grants no journey, scope or implementation authority.

### Proposed principles requiring owner confirmation (not recorded as approved owner decisions)

- Product autonomy and Baaravar local-first operation.
- Organic and sponsored opportunities must be distinguishable; payment must not falsify relevance.
- Cross-product data access should use explicit contracts rather than direct database sharing.
- Any shared identity, organization or authorization abstraction must not harm product autonomy or local-first behavior.
- Yadavar client/platform scope and the precise boundary of any shared Keyavar platform capabilities require confirmation against current product repositories and owner intent.

### Assumptions requiring evidence

- The first commercially valuable workflow may be Baaravar → Khabavar catalog/price publication; this is one candidate only and is not a selected priority.
- Khabavar is sufficiently representative to validate marketplace and Yadavar event flows.
- The same identity, organization and authorization abstractions can serve all products without harming their existing architectures.

### Unknowns

- Both traditional retailers moving online and businesses starting with a digital presence are target segments. Which segment or journey should be the first commercial entry point, and why?
- What is the first ecosystem release boundary, what must explicitly wait, and which of the three existing products anchors that first release?
- Which end-to-end journey has the highest value and lowest validation cost?
- What is the business model, how are products/plugins/site-builder packaged, and which capabilities are paid, free, optional or self-hosted?
- What level of offline operation and conflict handling is required for each product?
- Which data is personal, commercial-confidential, financial, public or derived?
- Who verifies publishers and handles disputes, abuse and takedown?
- What are the legal, tax, consumer-protection and marketplace obligations for target markets?
- What are the required languages, regions, currencies, hosting and data-residency constraints?
- What measurable reliability, latency, recovery and support targets are expected?
- Which integrations have real sandbox/API access and which are only conceptual?

## 9. Evidence required during discovery

For each prioritized problem:

- Interview notes or direct owner/user evidence;
- current workflow and system map;
- representative sample data with sensitive data removed;
- observed failure modes and operational costs;
- existing product capability audit with repository SHA and file-level evidence;
- competitor/market evidence where a market claim is relevant;
- explicit assumptions and confidence level.

Code search alone is not evidence of user need. A proposed architecture is not evidence of business value.

## 10. Discovery exit criteria

Discovery is complete only when:

- [x] The ecosystem mission is stated in one concise, owner-approved paragraph. — ratified 2026-12-24 in [KEY-GOV-004 v1.0 §5](ECOSYSTEM_MISSION_CHARTER_v1.0.md) (OD-10 resolved).
- [ ] Target users and first priority segment are identified.
- [ ] The top problems are evidenced and ranked.
- [ ] Desired outcomes and measurable success indicators are defined.
- [ ] First-release scope and explicit non-goals are agreed.
- [ ] Candidate journeys are prioritized.
- [ ] Assumptions, risks and unknowns have owners and dispositions.
- [ ] The owner approves transition to initial product documentation.

## 11. Owner decision record

No decisions are pre-filled here. The owner review should explicitly confirm, reject or amend:

- ~~ecosystem mission and target users (ratification target: mission charter KEY-GOV-004)~~ — **mission ratified 2026-12-24** (KEY-GOV-004 v1.0, OD-10 resolved); target users named in the ratified text, first priority segment still OD-12;
- first priority problem and journey;
- role of Khabavar as reference commerce;
- product boundaries and autonomy principles;
- first-release scope and exclusions, including the boundary between Khabavar's current specialist shop and a future generic website builder;
- business and operational constraints.

Until this review is complete, this brief remains Draft and downstream work must not be treated as implementation-ready.
