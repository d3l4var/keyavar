# Keyavar — Ecosystem Discovery Brief

| Field | Value |
|---|---|
| Document ID | KEY-DISC-001 |
| Version | 0.1 |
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

### Recorded direction (verify against owner intent)
- Product autonomy and Baaravar local-first operation.
- Yadavar is intended to have Android Native and Responsive Web clients.
- Khabavar is intended as the first reference commerce implementation.
- Organic and sponsored opportunities must be distinguishable; payment must not falsify relevance.
- Cross-product data access must be mediated by explicit contracts rather than direct database sharing.

### Assumptions requiring evidence
- The four named product/platform areas are the correct ecosystem boundaries.
- The first commercially valuable workflow should be Baaravar → Khabavar catalog/price publication.
- Khabavar is sufficiently representative to validate marketplace and Yadavar event flows.
- The same identity, organization and authorization abstractions can serve all products without harming local-first behavior.

### Unknowns
- Which user segment and business problem should be served first?
- What is the first release boundary and what must explicitly wait?
- Which end-to-end journey has the highest value and lowest validation cost?
- What is the business model and which capabilities are paid, free, optional or self-hosted?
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
- [ ] The ecosystem mission is stated in one concise, owner-approved paragraph.
- [ ] Target users and first priority segment are identified.
- [ ] The top problems are evidenced and ranked.
- [ ] Desired outcomes and measurable success indicators are defined.
- [ ] First-release scope and explicit non-goals are agreed.
- [ ] Candidate journeys are prioritized.
- [ ] Assumptions, risks and unknowns have owners and dispositions.
- [ ] The owner approves transition to initial product documentation.

## 11. Owner decision record

No decisions are pre-filled here. The owner review should explicitly confirm, reject or amend:
- ecosystem mission and target users;
- first priority problem and journey;
- role of Khabavar as reference commerce;
- product boundaries and autonomy principles;
- first-release scope and exclusions;
- business and operational constraints.

Until this review is complete, this brief remains Draft and downstream work must not be treated as implementation-ready.
