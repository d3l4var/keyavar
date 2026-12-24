# Keyavar — First Commercial Proof Journey Decision Brief

| Field | Value |
|---|---|
| Document ID | KEY-DISC-002 |
| Version | 0.1 |
| Status | Draft — owner decision required |
| Date | 2026-12-23 |
| Scope | Compare candidate first end-to-end commercial proof journeys; no implementation authorization |

## 1. Purpose

This brief compares the three candidate journeys already raised in Discovery. It is intended to make the owner's first-priority decision explicit and evidence-based. It does not select a journey on the owner's behalf, approve a product scope, or authorize API, schema, plugin, migration, runtime, credential, or deployment work.

The comparison is qualitative. No numerical score is assigned because the relative importance of commercial value, validation cost, operational risk, and external access has not yet been set by the owner.

## 2. Candidate journeys

Repository-evidence pointer (2026-12-24): verified per-repository facts — schema, lifecycle gates, discovery subsystem and missing pieces — are recorded in KEY-DISC-003 §2.1; the hypotheses and comparison below are unchanged and no candidate is prioritized.

### A — Baaravar → Khabavar: publish selected catalog and base prices

**Customer problem hypothesis:** A shop that already maintains products and prices in its local shop/accounting system may need to publish selected items online without re-entering the same data and introducing avoidable inconsistencies.

**Smallest credible proof:** Select a limited set of products and sellable units in Baaravar; transfer a read-only, attributable catalog/price representation to a review/staging area in Khabavar; have an operator review and explicitly approve the storefront representation; verify that repeated synchronization is safe and traceable.

**Value if proven:** A concrete bridge from traditional retail operations to online presence. It creates a foundation for later channel expansion while preserving Khabavar's ownership of storefront content and publication approval.

**Dependencies and evidence still needed:**
- Confirm a real shop/operator willing to test the workflow and supply representative, sanitized catalog data.
- Confirm the actual Baaravar and Khabavar environments and supported access paths.
- Verify product/unit identity, price meaning, currency/scale, inactive-item handling, and source attribution against current code and real data.
- Confirm that Khabavar can stage imported data without silently overwriting editorial content or publishing unreviewed prices.
- Agree the manual fallback and reconciliation process.

**Main risks:** Incorrect unit or price interpretation; duplicate or stale catalog records; accidental overwrite/publication; implying stock availability when no stock synchronization is included.

**Explicit exclusions from this proof:** Order acceptance, inventory reservation/decrement, accounting entries, marketplace synchronization, and automatic public price publication.

**Proof difficulty (initial hypothesis):** Medium. The data flow can be bounded as read-only, but source semantics and staging behavior must be verified.

### B — Khabavar → one Iranian marketplace: prove a real external sales channel

**Customer problem hypothesis:** A shop operating its own storefront may want to expand reach through a marketplace without manually duplicating every listing and order operation.

**Smallest credible proof:** Select one marketplace only after confirming official partner access; publish or update a narrowly scoped set of eligible listings; observe an actual marketplace-side result; reconcile at least one supported lifecycle event using a controlled test account or sandbox.

**Value if proven:** Direct evidence of channel expansion and a reusable basis for marketplace adapters.

**Dependencies and evidence still needed:**
- Select a specific marketplace based on the owner's target customers and commercial relevance.
- Verify official API/partner documentation, account eligibility, sandbox availability, rate limits, fees, and permitted automation.
- Determine whether the initial proof covers listing publication only or also order/cancellation/return reconciliation.
- Establish who owns listing content, price, stock availability, and conflict resolution.
- Obtain test credentials through an approved, secure process.

**Main risks:** Provider restrictions or unavailable API access; changing external contracts; duplicate listings/orders; inconsistent stock or price; operational and support burden; marketplace-specific cancellation and return semantics.

**Explicit exclusions from a listing-only proof:** Treating marketplace listing success as proof of order, payment, fulfillment, return, or accounting integration.

**Proof difficulty (initial hypothesis):** High and provider-dependent. The external provider and its access model are unresolved.

### C — Khabavar → Yadavar: publish a verified, time-bounded campaign event

**Customer problem hypothesis:** A business may want its campaign or time-limited offer to reach people who find it relevant, while users need control over which business events enter their calendar.

**Smallest credible proof:** A verified Khabavar operator creates a campaign with explicit start/end time, destination, audience/eligibility and publication status; Yadavar receives one attributable event; an opted-in test user can inspect it, control its calendar treatment, and see an update or cancellation reflected without duplicates.

**Value if proven:** A visible cross-product experience that demonstrates the connection between commerce activity and Yadavar's event-discovery/calendar purpose. It can validate publisher trust, user control, provenance, expiry and event lifecycle.

**Dependencies and evidence still needed:**
- Define what qualifies as an event versus an advertisement, offer, reminder or recommendation.
- Define publisher verification and who can create, approve, update and revoke a campaign.
- Confirm user consent, notification preferences, targeting boundaries and calendar insertion behavior.
- Define event identity, deduplication, update, cancellation, expiry and delivery retry expectations.
- Confirm whether the initial proof is limited to one test user cohort and one campaign type.

**Main risks:** Unwanted calendar pollution; duplicate or stale events; misleading or expired offers; weak publisher verification; confusion between organic recommendations and paid placement; exposing private calendar context to a publisher.

**Explicit exclusions from this proof:** Personalized ranking at scale, paid promotion/auction, broad third-party publisher onboarding, and any access to private calendar/task/note content.

**Proof difficulty (initial hypothesis):** Medium. It avoids inventory/accounting mutation, but trust, consent and event lifecycle must be carefully defined.

## 3. Comparative view

| Dimension | A — Catalog to storefront | B — Marketplace channel | C — Campaign to calendar |
|---|---|---|---|
| Primary customer value | Reduce duplicate product/price maintenance and start online sales | Expand reach through an external sales channel | Discover relevant, trustworthy business events |
| Primary products | Baaravar + Khabavar | Khabavar + selected marketplace | Khabavar + Yadavar |
| External dependency | Access to both product environments | Marketplace partner/API access is decisive | Access to both product environments |
| Financial/inventory risk in minimum proof | Low only if strictly read-only and no stock claim | Potentially high once orders or stock are included | Low if no transaction or inventory mutation occurs |
| User-visible proof | Approved catalog item appears in storefront | Listing is verifiably present on marketplace | Campaign appears and lifecycle is controlled in Yadavar |
| Main hard problem | Product/unit/price semantics and safe staging | Provider-specific lifecycle and reconciliation | Publisher trust, consent, deduplication and expiry |
| Likely follow-on value | Order flow and multi-channel publication | Additional marketplace adapters | Business event publishers and relevant opportunities |
| Evidence gap | Real data + staging behavior | Provider, official API and sandbox | Event semantics + user/publisher policy |

These are directional assessments for discussion, not measured delivery estimates or claims of existing capability.

## 4. Decision criteria for the owner

The first journey should be selected using the following questions, in this order:

1. **Customer urgency:** Which problem is already painful for a real target customer, and what evidence demonstrates that?
2. **Commercial consequence:** Which successful proof most directly enables adoption, retention, revenue, or a credible next sale?
3. **Proof feasibility:** Can the team access real environments, representative data, partner accounts and a test user without waiting on an unknown third party?
4. **Failure containment:** Can the proof be safely bounded so a failure cannot corrupt stock, accounting, orders, public prices or a user's private calendar?
5. **Reuse:** Does the learning unlock a meaningful next journey without prematurely generalizing the architecture?
6. **Operational ownership:** Who will run the workflow, review exceptions, support users and handle revocation or reconciliation?

The owner may choose a journey that is not the easiest technically if its customer value is materially higher. Conversely, technical readiness alone is not a reason to prioritize a journey.

## 5. Provisional architectural guardrails common to all candidates

- Keep each product useful independently; do not make Keyavar a mandatory runtime dependency without a separately approved need.
- Preserve source-of-truth ownership. A consumer must not silently overwrite source data or editorial data owned by another product.
- Use explicit, purpose-limited authorization and revocation; do not reuse local-user credentials as partner credentials.
- Make retries, duplicate delivery, stale data, partial failure and recovery visible and testable.
- Separate a successful technical delivery from the business outcome it is intended to enable.
- Do not claim an integration is operational until a real end-to-end test has passed and its evidence is recorded.
- Start with a human-reviewable workflow where automatic action could affect public information, customer commitments, money, stock or a user's calendar.

These are proposed cross-journey guardrails and remain subject to the applicable product and architecture approval gates.

## 6. Discovery tasks after the owner chooses

For the selected journey only:

1. Identify one real target operator/user and document the current workflow and pain point.
2. Record the trigger, actors, preconditions, normal path, exception paths, cancellation/reversal path and manual fallback.
3. Collect sanitized representative data and repository-level evidence for every claimed existing capability.
4. Verify actual environment/API/provider access before designing around it.
5. Define the smallest proof boundary, explicit non-goals and measurable success/failure criteria.
6. Identify data ownership, consent/authorization, audit, retention and support responsibilities.
7. Produce the Initial Product Brief and journey specification for owner review.

Only after those product documents are approved may development/design documents be prepared. Execution plans, runbooks and implementation remain blocked until their respective gates pass.

## 7. Owner decision record

**Decision (2026-12-24): A — Baaravar → Khabavar catalog and base-price publication.** Recorded in KEY-GOV-002 §3.1 together with OD-12 (both segments) and OD-13 (scope block A of KEY-PROD-001 v1.0). The owner selected A before customer/provider evidence existed; this deviation from the evidence-gate rule is recorded as an explicit owner risk acceptance. Customer interviews (KEY-DISC-004/005) continue during the first proof as validation; D remains the fallback if the proof fails. Issue #3 closed.

Original options (kept for history):

- A — Baaravar → Khabavar: selected catalog and base-price publication.
- B — Khabavar → one Iranian marketplace: external channel proof.
- C — Khabavar → Yadavar: verified campaign event lifecycle.
- D — Defer selection: conduct targeted customer/provider discovery first.

**Why this matters now:** This choice determines which user problem, evidence set and first-release boundary the team validates. It does not by itself authorize implementation; implementation follows the I-1.5 gate recorded in KEY-GOV-002 §3.1.

## 8. Status and change control

Change log:
- 2026-12-23 — Created as the candidate comparison and owner decision brief.
- 2026-12-24 — Repository-evidence pointer added in §2 (KEY-DISC-003 §2.1 refresh). No candidate comparison, recommendation or decision changed.
- 2026-12-24 — §7 decision recorded: journey A selected (OD-11), with the evidence-gate deviation and owner risk acceptance noted.

This document is Draft. It records a comparison, not an owner decision. Do not convert the provisional technical exploration for Catalog/Price Snapshot into an implementation task merely because candidate A is listed here. Do not create or modify product-repository code, schemas, APIs, migrations, plugins, credentials or deployments until Discovery and all downstream gates are explicitly approved.
