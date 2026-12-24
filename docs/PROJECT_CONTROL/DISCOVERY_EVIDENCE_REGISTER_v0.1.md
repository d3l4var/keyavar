# Keyavar — Discovery Evidence Register

| Field | Value |
|---|---|
| Document ID | KEY-DISC-003 |
| Version | 0.1 |
| Status | Draft — evidence collection plan; owner review required |
| Date | 2026-12-23 |
| Scope | Candidate first commercial proof journeys A/B/C and deferral option D |
| Implementation authority | None |

## 1. Purpose and evidence discipline

This register tracks what is actually known, what is only inferred from repository material, and what must be collected from real operators, customers, environments or providers before a first journey can be selected.

Evidence classes:

- **R — Repository evidence:** source code, tests, architecture documents, CI and repository metadata at a named revision. It can establish that an artifact or capability exists in a codebase; it does not prove a customer need or a working external integration.
- **O — Operational evidence:** a repeatable test in a real running environment, with environment identity, sanitized inputs, logs/results and a named operator.
- **C — Customer evidence:** direct observation or interview with a target customer/operator, including current workflow, frequency, pain, workaround and consequence.
- **P — Provider evidence:** current official API/partner documentation, account eligibility, written access confirmation and sandbox/production test conditions.
- **A — Approval evidence:** explicit owner decisions on problem, scope, non-goals, risk acceptance and gate transitions.

No candidate is selected by this register. No repository code, API, schema, migration, plugin, credential or deployment work is authorized.

## 2. Current cross-journey baseline

| Topic | What is established | What is not established | Evidence class |
|---|---|---|---|
| Product roles | Baaravar is shop/accounting operations; Khabavar is the first specialist online shop/reference commerce; Yadavar is the smart calendar | First customer segment, first release boundary and launch sequence | R + owner direction; A pending |
| Baaravar → Khabavar | Product/catalog and storefront concepts exist; provisional contract and schema drafts exist in Keyavar | A real shop's willingness, representative data, safe staging, operator approval and repeatable sync | R only; C/O missing |
| Khabavar → marketplace | Marketplace integration is discussed in an ADR and plans | Selected provider, official partner access, approved API, sandbox and any real listing lifecycle | R only; P/O missing |
| Khabavar → Yadavar | Generic webhook/OAuth infrastructure is documented and generic probes are reported in Yadavar | Campaign-specific publisher/consumer, user consent, deduplication, update/cancel/expiry and end-to-end delivery | R only; O/C missing |
| Discount opportunity chain | Proposed plans connect Baaravar prices, Khabavar offers and Yadavar opportunities | Provenance, price freshness, canonical destination, expiry, consent and full E2E behavior | R only; O missing |
| Existing shop plugins | Strategic direction recorded | Target platform, customer demand, plugin lifecycle/security model and support economics | Owner direction only; C/P missing |
| Website Builder | Later-stage extraction from proven Khabavar patterns is the intended direction | Generic capability boundary and customer requirements | Owner direction only; discovery deferred |

### 2.1 Repository-evidence refresh — 2026-12-24 (read-only audit, main branches)

Verified by source inspection on `main` at the SHAs below; no runtime test was executed. This refresh adds R-class detail only — it closes no C/O/P gap and selects no journey.

| Repository @ main SHA | Verified facts | Not found |
|---|---|---|
| `d3l4var/baaravar` @ `1166fce1f4` | `products`, `product_units` (positive integer rational factors), money as `int64` rial; 44 migrations (`0001`–`0044`); `settings` schema with 6 seed rows; `VACUUM INTO` backup + atomic rename restore (I-1.0 audit §3.1) | installation identity; partner-scoped API; snapshot export/consumer |
| `d3l4var/khabavar` @ `5078b1c064` | 16 `up` migrations; `products`, `product_variants` (`sku` unique, status `DRAFT/ACTIVE/INACTIVE/DISCONTINUED`), `product_price_records` (`selling_price BIGINT` IRR, `valid_from`/`valid_until`, `approved_by`); transactional outbox pattern in audit/catalog/commerce modules | any marketplace provider adapter (only proposed `ADR-ARCH-012-b2b-marketplace.md`); partner snapshot consumer; any `baaravar`/`installation_id` reference |
| `d3l4var/yadavar` @ `0aa2da8a38` | 27 Prisma migrations; `webhook_subscriptions` (user-scoped `url`, `events[]`, hashed secret, failure counter) with `webhook_deliveries` (per-attempt rows, retry scheduling; `WEBHOOK_EVENTS` includes `event.suggested`/`event.confirmed`, 5 attempts, 30/120/600/3600 s backoff, disable + `webhook.delivery_failed`); `oauth_clients` / `oauth_authorization_codes` / `oauth_tokens` with scopes tasks/calendar/notes/planning read/write; `service_tokens` (per-source token hash, scopes, allowed IPs, expiry, revoke); **discovery subsystem**: `discovery_sources` (`source_id` unique, `source_type`, `connector_type`, `is_user_authorized`, `rate_limit_per_hour`), `suggested_events` (`source_id`+`source_event_id` unique, `event_type` CINEMA/EXHIBITION/MEETING/CONCERT/CLASS/SOCIAL/OTHER, price, `user_decision` PENDING/ACCEPTED/REJECTED/SAVED_FOR_LATER), `discovery_ingestion_logs`, connectors `custom-http` + `eventbrite` with SSRF guard | commercial publisher verification, campaign/offer lifecycle with update/cancel/expiry, paid-placement vs organic separation, a consent policy model, any Khabavar reference or integration |

## 3. Candidate A — Baaravar → Khabavar catalog and base-price publication

### Repository-level evidence already recorded
- Baaravar contains local product, unit and price operations.
- Khabavar contains catalog/product/variant and storefront price concepts.
- Refreshed 2026-12-24 at `khabavar@5078b1c064`: `products` (000002_catalog), `product_variants` with unique `sku` and status enum including `INACTIVE`/`DISCONTINUED`, `product_price_records` with `selling_price BIGINT` in `IRR` and `valid_from`/`valid_until`/`approved_by` (000005_pricing).
- The reviewed code paths did not establish a partner-scoped Baaravar API or a Khabavar consumer for Baaravar snapshots. Refreshed 2026-12-24: `khabavar@5078b1c064` has zero references to `partner/v1`, `baaravar`, catalog snapshot consumption or `installation_id`; `baaravar@1166fce1` has no partner API surface.
- Refreshed 2026-12-24 at `khabavar@5078b1c064` (staging/publication side of candidate A): the product lifecycle already has a review gate — statuses `DRAFT` → `DATA_REVIEW` → `APPROVED` → `PUBLISHED` (plus `PAUSED`, `DISCONTINUED`), variants `DRAFT/ACTIVE/INACTIVE/DISCONTINUED`, only `PUBLISHED` products are publicly visible, and publishing is refused unless editorial fields exist (`ErrPublishGateMissing` names `sleep_relevance`, `spec_source`, `spec_last_reviewed_at`). Price records carry `approved_by` and a validity window; editorial content lives in separate `topics` / `articles` tables and media in `media_assets` / `product_media`. **Missing for A:** no `source_*` / `external_*` / provenance columns exist in the catalog or pricing migrations and there are no staging/proposal tables (zero matches for staging/proposal across migrations and internal code), so import attribution and a non-publishing staging surface would have to be added.
- The provisional Keyavar contract is explicitly design-only and must not be treated as an approved interface.

### Missing customer and operational evidence
1. One named shop/operator from the intended customer segment agrees to test the workflow.
2. Current product/price maintenance process is observed, including duplicate entry, error rate, update frequency and business consequence.
3. A sanitized representative catalog is supplied, covering variants, sellable units, inactive products, missing prices and ambiguous units.
4. Actual Baaravar and Khabavar versions/environments are identified; authorized access paths are confirmed.
5. Khabavar staging behavior is demonstrated: imported records are attributable, reviewable, non-destructive to editorial content and not publicly published without approval.
6. Repeated export/import, stale records, partial failure and manual reconciliation are demonstrated safely.

### Minimum proof boundary to validate
Read-only source extraction → attributable staging → human review/approval → visible test storefront result. No order, stock reservation/decrement, accounting entry or automatic public price update.

### Evidence that closes the gap
- Customer workflow observation/interview notes (C).
- Sanitized sample data and mapping notes (C/R).
- Environment/version/access record (O).
- Recorded staging and approval walkthrough with repeat-run results (O).
- Explicit owner approval of the problem and proof boundary (A).

## 4. Candidate B — Khabavar → one Iranian marketplace

### Repository-level evidence already recorded
- Khabavar has commerce/catalog capabilities.
- Marketplace integration remains a proposed architecture decision; no provider adapter was verified in the reviewed source. Refreshed 2026-12-24: the only marketplace material at `khabavar@5078b1c064` is `docs/adr/ADR-ARCH-012-b2b-marketplace.md` marked «پیشنهادی — منتظر تأیید مالک»; no provider name, adapter code or credentials appear.
- Selling Khabavar's own goods through a marketplace is distinct from operating a multi-vendor marketplace.

### Provider public-documentation scan — 2026-12-24 (partial P evidence only)

Read-only public web check from this workstation; no account was created, no credential obtained. This is a starting point for OD-14, not access proof.

- **Basalam:** a public developer platform exists at `developers.basalam.com` (`/docs` title "SalamAPI Docs"); its navigation lists sections for authentication (user, stall/غرفه, product), product, order, order tracking, search, file upload, chat, wallet, webhooks, Python/PHP SDKs, app-store payment gateway and MCP server, with a developer panel at `/panel`. This confirms public API documentation and SDKs exist; it does **not** confirm that a given seller account is eligible, that listing/pricing automation is approved for a normal stall, or what rate limits, fees and sandbox conditions apply.
- **Digikala:** `seller.digikala.com` is the seller-center web app ("مرکز فروشندگان"), reachable and account-gated; common developer-portal paths (`developers.digikala.com`, `/api-docs`, `/api/v1`, `api.digikala.com/docs`) returned no public documentation, and `/developer` returned 403. Public API documentation for sellers was **not confirmed**; access terms would need verification through a real seller account or official contact.
- **Still missing for P evidence (both providers, unchanged):** official written eligibility/access confirmation, sandbox or test account, rate limits, fees, automation/terms permission, and a controlled listing test. No provider adapter or credential work is authorized by this scan.

### Missing provider and customer evidence
1. Identify the target seller/customer and the marketplace they actually need.
2. Select exactly one marketplace based on customer demand, not assumed popularity.
3. Obtain current official partner/API documentation and confirm the account is eligible.
4. Confirm whether an API, partner program, sandbox, test account or approved manual process exists.
5. Record listing fields, category mapping, image rules, price/stock semantics, rate limits, fees and update/delete behavior.
6. Determine whether the provider permits automation and what credentials/scopes are issued.
7. Clarify whether the proof is listing-only or includes order/cancellation/return reconciliation; do not infer lifecycle coverage from a successful listing.

### Minimum proof boundary to validate
One provider, one controlled seller account, a small approved listing set and an independently verifiable marketplace-side result. No order/payment/fulfillment/return/accounting claim unless separately tested.

### Evidence that closes the gap
- Customer/provider selection rationale (C).
- Official provider documentation and written eligibility/access evidence (P).
- Sandbox/test-account confirmation (P).
- Controlled listing test with reconciliation evidence (O).
- Explicit owner approval of provider, scope and non-goals (A).

## 5. Candidate C — Khabavar → Yadavar verified campaign event

### Repository-level evidence already recorded
- Yadavar documents generic inbound/outbound integration and webhook/OAuth infrastructure.
- Refreshed 2026-12-24 at `yadavar@0aa2da8a38`: `webhook_subscriptions` (user-scoped `url`, `events[]`, hashed secret, failure counter) with `webhook_deliveries` (event type, payload, attempt, status, `next_retry_at`), and OAuth 2.0 authorization-code tables (`oauth_clients` with redirect URI + scope limits, `oauth_authorization_codes`, `oauth_tokens`). `events` carries `source` and `event_origin`.
- **Corrected 2026-12-24** (earlier line said "zero matches" for publisher/consent/opportunity models; the search terms missed the actual naming): Yadavar already has an external-event discovery subsystem — `discovery_sources` (`source_id` unique, `source_type`, `connector_type`, `is_user_authorized`, `rate_limit_per_hour`), `suggested_events` (`source_id`+`source_event_id` unique, `event_type` enum, price/discount fields, `user_decision` PENDING/ACCEPTED/REJECTED/SAVED_FOR_LATER), `discovery_ingestion_logs`, and connectors `custom-http` + `eventbrite` with an SSRF guard. A `service_tokens` table provides per-source scoped tokens (hash, scopes, allowed IPs, expiry, revoke). `WEBHOOK_EVENTS` includes `event.suggested`, `event.confirmed`, `change_set.proposed/applied`, `disruption.detected`, `daily_review.ready`, with 5 attempts and 30/120/600/3600 s backoff, disabling the subscription and emitting `webhook.delivery_failed`.
- **What is still absent (R):** commercial publisher verification, a campaign/offer lifecycle with update/cancel/expiry, paid-placement vs organic separation, a consent policy model, and any Khabavar reference or integration. The existing `suggested_events` path is user-scoped event ingestion, not verified business campaign publishing.
- Generic webhook/security probes do not prove the Khabavar campaign journey.
- Khabavar notification paths reviewed in the baseline are not evidence of production campaign publishing to Yadavar.

### Missing customer, publisher and user evidence
1. Identify a real Khabavar operator who creates and owns campaigns.
2. Define a campaign's business meaning: offer, event, advertisement, reminder or recommendation.
3. Identify who verifies the publisher and who may create, approve, update, cancel or revoke a campaign.
4. Identify a test-user cohort and obtain explicit opt-in for campaign delivery/calendar treatment.
5. Define start/end time, timezone, eligibility/audience, destination, status and expiry.
6. Demonstrate stable event identity, deduplication, retry, update, cancellation and expiry.
7. Confirm that private calendar/task/note content is never exposed to the publisher.
8. Define the distinction between organic relevance and paid placement.

### Minimum proof boundary to validate
One verified publisher → one explicitly approved campaign → one opted-in test cohort → one attributable Yadavar event with controlled update/cancel/expiry. No broad publisher onboarding, paid ranking or private-calendar disclosure.

### Evidence that closes the gap
- Publisher/operator workflow and responsibility record (C).
- Test-user consent and calendar-treatment walkthrough (C/O).
- Campaign lifecycle test evidence including retries and duplicate suppression (O).
- Privacy and publisher-verification policy decision (A).
- Explicit owner approval of event semantics and scope (A).

## 6. Option D — targeted discovery before selection

Choose this option if no candidate has enough customer/provider evidence to justify prioritization. D is not a failure or a permanent pause; it is a bounded evidence-gathering phase.

Suggested activities:
- Interview a small, deliberately varied set of physical retailers and online-first businesses about catalog duplication, marketplace operations and campaign/event distribution.
- Observe at least one current workflow rather than relying only on feature requests.
- Ask each candidate customer to rank the business consequence of the problem and show the current workaround.
- For marketplace interest, contact only the provider(s) customers actually use and request official partner-access information.
- For Yadavar events, test the user value and consent expectations with real prospective users before designing campaign delivery.
- Record negative evidence and reasons a journey should not be pursued.

D exit criteria: comparable evidence exists for A/B/C; customer urgency, commercial consequence, proof feasibility, failure containment and operational ownership can be discussed using facts rather than assumptions.

## 7. Common interview and evidence capture template

The per-interview fill-in sheet is `DISCOVERY_INTERVIEW_RECORD_TEMPLATE_v0.1.md` (KEY-DISC-005); the canonical field list is CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1 §6.

For every interview or observed workflow, record:

- Date, participant role and business type (avoid unnecessary personal data).
- Current tools and workflow, from trigger to completion.
- Frequency and approximate volume.
- Where duplication, delay, errors or lost opportunities occur.
- Current workaround and its cost/risk.
- What the participant would consider a successful outcome.
- Existing systems, versions and access constraints.
- Who can authorize a test and who operates/supports it.
- Sanitized artifacts supplied and their provenance.
- Direct quotes only with permission; otherwise paraphrase.
- Contradictory evidence, confidence and open questions.

Do not collect passwords, live secrets, unnecessary customer records or unredacted financial/personal data in this register.

## 8. Selection gate

A, B or C may be recommended only when the corresponding minimum evidence set is available. The owner makes the selection. Technical convenience alone is not a selection criterion.

**Recorded 2026-12-24:** the owner selected A before any C/P/O evidence existed (KEY-GOV-002 §3.1). This selection gate is therefore not satisfied; the gap is recorded as an explicit owner risk acceptance. Customer interviews collected during the first proof remain validation evidence and may still stop the journey; D stays the fallback if the proof fails.

Before transition to initial product documents, the owner must explicitly approve:
- the target customer/user and evidenced problem;
- the first journey and proof boundary;
- measurable success and failure criteria;
- non-goals and risk limits;
- data ownership, authorization/consent and operational support;
- whether discovery is complete enough to proceed.

## 9. Current decision

**Candidate A selected 2026-12-24** (OD-11; KEY-GOV-002 §3.1). B and C remain hypotheses; D remains the fallback if the first proof fails. Customer evidence (C), operational evidence (O) and provider evidence (P) are still absent for A — the selection was made with a recorded risk acceptance, and the interviews remain a validation task during the proof.

**Implementation status:** I-1.5 authorized 2026-12-24 for journey A work packages WA-01…WA-05 (KEY-GOV-002 §3.1). Execution follows KEY-EXEC-001 v1.0; no runtime capability is claimed until tests and evidence exist. This register remains a discovery instrument only.

## 10. Change log

- 2026-12-23 — Created evidence register for journeys A/B/C and option D.
- 2026-12-24 — Repository-evidence refresh on the three `main` branches (read-only): §2.1 table added with verified schema facts and explicit not-found lists; per-journey repository bullets updated with SHAs. No C/O/P evidence added; no journey selected; implementation still blocked.
- 2026-12-24 — Provider public-documentation scan for candidate B (partial P evidence only): Basalam public developer docs/SDKs confirmed at `developers.basalam.com`; Digikala public seller API docs not confirmed. Eligibility, sandbox, fees and written access remain unverified; OD-14 stays open.
- 2026-12-24 — Corrected the candidate C repository-evidence line: Yadavar does have an external-event discovery subsystem (`discovery_sources`, `suggested_events`, `discovery_ingestion_logs`, `custom-http`/`eventbrite` connectors, `service_tokens`) and retryable webhooks with `event.suggested`/`event.confirmed`; what is still absent is publisher verification, campaign/offer lifecycle, paid-placement separation and consent policy. No C/O/P evidence added; OD-11 and OD-15 stay open.
- 2026-12-24 — Added candidate A publication-side repository facts for `khabavar@5078b1c064`: product review/publish lifecycle with an editorial publish gate, price approval and validity window, separate editorial/media tables; still absent are import provenance (`source_*`/`external_*`) fields and any staging/proposal tables. R-class only; no journey selected.
- 2026-12-24 — Owner selected journey A (OD-11) with an explicit evidence-gate risk acceptance recorded (§8, KEY-GOV-002 §3.1); I-1.5 authorized for WA-01…WA-05 (§9). No C/O/P evidence added; validation interviews continue during the proof.

## 11. Journey A staging E2E proof (WA-05) — 2026-12-24

**Classification:** O — observed in a local staging-equivalent environment (not a production/staging server deployment). Operator: `d3l4var`. No C/P evidence is added by this record.

**Environment identity**
- Host: Linux (Manjaro), local loopback; temporary PostgreSQL 16 cluster; Baaravar SQLite staging database.
- Baaravar instance: build of `d3l4var/baaravar` main `d4c8000`; migration 0001–0046 applied; installation identity created on first migrate (`outcome=created`); partner credential issued via `baravar partner-credential issue --integration khabavar --scopes catalog:read,price:read` (token not recorded here).
- Khabavar instance: build of the tree merged as `d3l4var/khabavar` main `31f63bf` (PR #9; base `82112f6`/PR #8); migrations 000001–000017 applied; `KH_PARTNER_ADAPTER=baaravar`, `KH_BAARAVAR_BASE_URL` pointed at the local Baaravar, `KH_ROLE=api`.
- Seeded catalog (staging data): 205 products in Baaravar — 1 unpriced (prd-0002), 1 inactive/tombstone (prd-0205), 1 empty SKU (prd-0203), sale prices 100000+i rial for the rest. Khabavar seeded with operator admin (`STORE_MANAGER` role), one DRAFT product + ACTIVE variant, and one cost record (80000 rial) for that variant.

**First run finding (fixed before this evidence):** on `82112f6`, run-level audit rows (`partner.import.started`, `partner.import.page_committed`) were silently dropped because `audit_logs.entity_id` is UUID while `snapshot_id` is text and the service ignored audit errors. Fixed in `khabavar` PR #9 → main `31f63bf`: run-level audits use `entity_id` NULL with `snapshot_id` in `new_values`, audit errors are propagated, and a PG regression test with the real audit recorder was added.

**Executed steps (17/17 PASS)**
1. `POST /api/v1/admin/partner-catalog/imports` → 201, state IN_PROGRESS, page 1: 200 items imported, cursor committed.
2. `POST .../imports/{snapshot}/continue` → 200, page 2: run state COMPLETED; totals: pages 2, items imported 205, items tombstoned 1, items quarantined 0, `completed_at` set.
3. `GET .../imports/{snapshot}` → 200 COMPLETED; `GET .../quarantine` → 200 `[]`.
4. `GET .../source-items?page=1&page_size=5` → 200, `meta.total=205`, first tuple `prd-0001/pu-0001`, unmapped, `price_status=priced`, `price_amount_rial=100001`.
5. `PATCH .../source-items/{id}/mapping` with the seeded variant → 200, `mapped_variant_id` set (explicit operator mapping; nothing was auto-mapped before).
6. `GET .../proposals?status=PENDING` (paged) → 203 pending proposals (active+priced only; unpriced/tombstone items produced none); matched proposal for the mapped item: 100001 rial.
7. `GET /api/v1/variants/{variant}/price` before approval → 404 (no price exposed).
8. `POST .../proposals/{id}/decision` approve → 200 APPROVED; the pricing boundary created a price record with `selling_price=100001`, `approved_by IS NULL` (PENDING).
9. Second decision on the same proposal → 409 `proposal_decided`.
10. `POST /api/v1/admin/price-records/{id}/approve` → 200; `approved_by` now set; `GET /api/v1/variants/{variant}/price` → 200 `selling_price=100001` (price becomes visible only through the pricing approval gate).
11. Audit rows: `partner.import.started`=1, `partner.import.page_committed`=2, `partner.import.item_mapped`=1, `partner.import.proposal_decided`=1; 3 run-level rows have `entity_id IS NULL` and carry `snapshot_id` in `new_values`.

**Repeat-run convergence:** a second import (new snapshot) completed the same way (pages 2, 205 items); afterwards `source_items` total stayed 205, proposals stayed 203 PENDING + 1 APPROVED + 0 REJECTED — no duplicates, no resurrected decisions.

**Live wire compatibility (Keyavar validator against the running Baaravar partner API, WA-04 close-out):** 3 live pages (page_size=5, `include_inactive=true`) validated against the v1 JSON Schema and the semantic checks in `.github/scripts/validate_contracts.py` — all schema-valid and semantically valid; `source_instance_id` equals the Baaravar installation identity; negatives behaved per contract: missing `Idempotency-Key` → 400 `urn:keyavar:problem:invalid_request`, no token → 401 `application/problem+json`, unknown snapshot → 404 `application/problem+json`.

**What this does NOT prove / still open**
- Not executed on a persistent staging or production infrastructure; no NFR/latency measurement (WA-05 acceptance numbers in REQUIREMENTS_AND_NFR_SPEC v1.0 are not measured here).
- Customer validation interviews (D7) remained uncollected at the time of this record (open risk acceptance, KEY-GOV-002 §3.1).
- Runbook dry-run (KEY-RUN-001 §9) on a separate machine/operator is still pending.
- Secrets used in the run (partner credential, staff session token, signing key) were temporary local values and were not recorded here; they are not valid outside the temporary cluster.

- 2026-12-24 — Journey A staging E2E proof (WA-05) executed locally and recorded in §11 (17/17 checks + repeat-run convergence + live contract validation); revealed and fixed the run-level audit drop (`khabavar` main `31f63bf`, PR #9).

**Follow-up (same-day debug pass on repeat-run evidence).** Re-checking the repeat-run result exposed two proposal-reconciliation defects in the WA-03 consumer: (a) a price change while a PENDING proposal existed was silently dropped (the pending-unique index swallowed the new row), and (b) an identical price already APPROVED/REJECTED was re-proposed on every new snapshot (this explains the earlier repeat-run count of 203 PENDING + 1 APPROVED). Fixed in `d3l4var/khabavar` PR #10 → main `90ab0b1`: proposals now reconcile across snapshots (pending follows changed amount/validity/snapshot; identical decided prices are never re-proposed; a revert to a decided price drops the stale pending row). Regression evidence: `TestPG_ProposalReconcile` (7 snapshots: change → approve → replay → new price → reject → revert → new price) red before, green after; the live staging re-run was not repeated and the expected repeat-run counts after the fix are 202 PENDING + 1 APPROVED for the same catalog.
- 2026-12-24 — Post-WA-05 debug pass: proposal-reconciliation defects found (pending price change dropped; decided price re-proposed) and fixed in khabavar `90ab0b1` (PR #10) with `TestPG_ProposalReconcile`; §11 addendum records corrected repeat-run behavior. Acceptance criteria evaluation added to KEY-EXEC-001 §3.

## 12. WA-05 runbook/failure drills (downtime, crash, credentials, backup/restore, rollback) — 2026-12-24

**Classification:** O — observed in a local staging-equivalent environment; operator `d3l4var`. Fresh staging PostgreSQL DB; Baaravar `d4c8000` staging SQLite (205 seeded products, same catalog as §11); Khabavar built from main `76c640a` (base `90ab0b1`); partner credential re-issued for the drills (revoked credential id suffix `176f`, rotated credential suffix `281d` — full values not recorded).

**Drill A — partner downtime, retry exhaustion and resume (adjacent FAIL-A cases)**
- Start import → 201, page 1 committed (200 items, cursor durable, state IN_PROGRESS).
- Baaravar stopped; `continue` attempted 3 times → `502 partner_unavailable` each time; `GET import` still IN_PROGRESS with `pages_committed=1` and the committed cursor present (retries exhausted, no state corruption, no partial page).
- Baaravar restarted → `continue` → 200 COMPLETED (2 pages, 205 items, 1 tombstone).

**Drill B — consumer crash between commit points**
- Start import (new snapshot) → page 1 committed; Khabavar killed with SIGKILL.
- Khabavar restarted → `GET import` reports IN_PROGRESS, `pages_committed=1`, cursor present (state survives crash; not in memory).
- `continue` → 200 COMPLETED. Totals after: runs 2 (both COMPLETED), `catalog_source_items` 205 (no duplicates), proposals 203 PENDING (cross-snapshot reconciliation held), quarantine 0, partner audit rows 6.

**Drill C — credential revocation and rotation (runbook §1/§6)**
- `baravar partner-credential revoke --id <cred>` → next import start returns `502 partner_auth_failed`.
- `baravar partner-credential issue` (new token) → Khabavar restarted with the new token → import 201 IN_PROGRESS → `continue` 200 COMPLETED.

**Drill D — backup and restore**
- `pg_dump` of the staging DB restored into a fresh `khabavar_restore` database: counts identical before/after (runs 3/COMPLETED 3, source items 205, proposals 203 PENDING, quarantine 0, `partner.import.*` audit rows 9).
- Baaravar SQLite backup (sqlite3 backup API): products 205; installation identity value identical in original, backup and after running `baravar migrate up` on the restored copy — bootstrap outcome `verified`, i.e. restore does **not** re-key (matches WA-01 spec).

**Drill E — rollback/disable partner adapter (runbook §6)**
- A second Khabavar instance started with `KH_PARTNER_ADAPTER=mock` (no Baaravar URL/token) served an import (201, `snap-mock-…` snapshot) while the real instance stayed ready — partner integration is disabled by configuration alone; storefront/product data untouched.


**Follow-up concurrency guard (same-day debug pass).** Probing the consumer's retry surface showed that two simultaneous `continue` requests on the same run could both commit the same page: item upserts converged, but `items_imported` and `partner.import.page_committed` audit rows were inflated. Fixed in `d3l4var/khabavar` PR #14 → main `37fc89d`: `CommitPage` now applies only when the run still has the observed `pages_committed` (`ExpectedPages`); the losing transaction rolls back atomically and maps to `409 run_conflict` (documented in ADR-ARCH-013, the runbook and OpenAPI). Regression evidence: `TestPG_ConcurrentContinueDoesNotInflate` (two goroutines released together inside the partner fetch → exactly one success + one `ErrRunConflict`, `pages_committed=2`, `items_imported=2`, exactly 2 page audits, 2 staged items). Live re-run of the staging flow was not repeated for this fix.

**Log-capture evidence (KEY-SEC-001 §7.2), same day.** Producer: `TestPartnerLogsNeverContainTokenOrCursor` in baaravar (`internal/api`, main `3569c25`, PR #10) drives the mounted `/partner/v1` surface through `api.Server` with a real credential and a page cursor, captures the log output and asserts the request logger ran, logs hold path-only lines, and never contain the bearer token, the Authorization header, a `pcred_` value, the cursor or a `cursor=` query. Consumer: `TestPartnerClientErrorsNeverLeakTokenOrCursor` in khabavar (`internal/modules/catalogimport`, main `6cf7f29`, PR #12) asserts `HTTPPartner` error strings and captured `slog` output never contain the token, the cursor or credential wording; Khabavar's API logs only listen/startup events (no request-line logger), so cursor/token cannot enter request logs by construction.


**Ordered debug pass after WA-05 close-out (same day).** Baseline gates re-run on the latest mains: khabavar `37fc89d` (before this pass) gofmt/vet clean, `go test ./...` with real PostgreSQL 16 green, all audit scripts green (pg-coverage 99.1%), Spectral clean; baaravar `3569c25` vet clean and `go test ./...` green; keyavar `74d14bc` documentation and contract validators green. Two ordered probes, no new defect found: (1) Producer idempotency under concurrency (local staging SQLite, Baaravar `3569c25`): four simultaneous `POST /partner/v1/catalog/snapshots` with the same `Idempotency-Key` produced one `201` and three `200` with `Idempotency-Replayed: true`, all returning the same snapshot id; a sequential replay returned `200` replay; four concurrent distinct keys produced four `201` with distinct snapshots. (2) Consumer audit graph with the real `audit.Recorder` (`TestPG_AuditGraphWithRealRecorder`, khabavar PR #15 → main `77bf7a7`): the operator mapping survives a later snapshot; audit rows for `partner.import.*` are `started=3`, `page_committed=3`, `failed=1`, `item_mapped=1`, `proposal_decided=1`, every row carries the admin actor, run-level rows use NULL `entity_id` + `snapshot_id` in `new_values`, the decision row carries the price record id, and no payload contains a cursor or credential.


**FR-A-06 stale-proposal probe (same day).** Probing proposal lifecycle found that a `PENDING` price proposal survived a later snapshot in which the item became `unpriced` or a tombstone — the operator could still approve a price the source no longer publishes. Fixed in `d3l4var/khabavar` PR #18 → main `a270dce`: `CommitPage` drops the item's single `PENDING` proposal whenever the item is not `active+priced` (decided proposals and price records untouched; repricing opens a fresh proposal). Regression evidence: `TestPG_UnpricedOrTombstoneDropsPendingProposal` (red before, green after: priced → unpriced → repriced → tombstone). Also added `TestPartnerPageIgnoresUnknownFields` (NFR-13 additive-field compatibility: unknown fields ignored, unknown enums still quarantined).


**Approval-race probe (same day).** Two simultaneous approvals of the same `PENDING` proposal both called the pricing boundary and created two price records before one decision update lost — a duplicate-record path against FR-A-16. Fixed in `d3l4var/khabavar` PR #19 → main `542f2c9`: migration `000018` adds `approval_claimed_at` (partial index); approval claims the proposal atomically (stale claims >5 minutes can be taken over), creates the pending price record, and clears the claim on the final decision; a pricing failure releases the claim; rejection requires no active claim (`409 proposal_in_progress`). Evidence: `TestPG_ConcurrentApproveCreatesSinglePriceRecord` (red before: 2 price records; green after: exactly 1 and one conflict) and `TestPG_ProposalClaimLifecycle` (claim, second claim, reject-while-claimed, release/idempotent release, stale takeover, decided/unknown errors). Live staging re-run was not repeated for this fix.


**Admin input-bound and crash-window notes (same day).** The two catalog-import JSON mutations now cap request bodies at 16 KiB through `http.MaxBytesReader` and answer `413 payload_too_large` (malformed small bodies stay `400 invalid_body`): `d3l4var/khabavar` PR #20 → main `2e33512`, `TestAdminMutationsRejectOversizedBody` (SEC §7.1 item 3). The approval claim leaves an accepted residual risk, now documented in the runbook and ADR-ARCH-013: a crash exactly between creating the pending price record and finalizing the decision can leave an unlinked `PENDING` price record; it is never auto-published and is rejectable from the pricing pending list.

**Limits:** executed on the same local host by the same operator; no independent target environment sign-off; temporary credential/staff-token files were deleted after the drills and the temp PostgreSQL cluster was stopped. Backup restoration was verified at the data layer (counts/identity), not by booting a full stack against the restored database.
- 2026-12-24 — WA-05 runbook/failure drills recorded in §12 (partner downtime + retry exhaustion, consumer SIGKILL crash/restart, credential revoke/rotate, PostgreSQL + SQLite backup/restore, adapter-mock rollback); khabavar `76c640a` (PR #11) adds the audit-payload leak assertion (no cursor/credential in `partner.import.*` audit rows).
- 2026-12-24 — Log-capture tests added on both sides (baaravar `3569c25`, khabavar `6cf7f29`) closing KEY-SEC-001 §7.1 item 2; §12 records the tests and their assertions.

## 13. Local NFR-09/NFR-10 measurement (journey A) — 2026-12-24

**Classification:** O — local loopback host measurement (not staging infrastructure): Baaravar `d4c8000` binary serving SQLite databases seeded with 1,000 and 10,000 priced products; Khabavar `b131eba` binary with `KH_PARTNER_ADAPTER=baaravar` on a fresh PostgreSQL 16 database; clients on the same host; single run per size.

| Target (approved NFR-09/NFR-10) | Measured | Verdict |
|---|---|---|
| Snapshot create p95 ≤ 5 s (1,000 items) | p95 0.054 s (samples 0.036–0.054 s, n=5) | within target |
| Snapshot create p95 ≤ 30 s (10,000 items) | p95 0.287 s (samples 0.253–0.287 s, n=3) | within target |
| Page fetch p95 ≤ 1.5 s (200 items) | 1k: p95 0.012 s (n=4 pages); 10k: p95 0.013 s (n=5 pages) | within target |
| Staging import ≤ 60 s per 10,000 items | 10,000 items in 10.632 s across 50 pages (COMPLETED, 0 quarantine); 1,000 items in 0.952 s across 5 pages | within target (~940 items/s) |
| 2 concurrent snapshot creations per installation | both returned 201: 1k 0.039/0.069 s; 10k 0.289/0.563 s | within target |


**NFR-12 backup/restore at 10,000-item scale (same day, local loopback).** On the §13 benchmark databases (10,000 staged items / 1 run / 10,000 proposals / 51 `partner.import.*` audit rows in `khabavar_bench10k`; 10,000 products in the Baaravar SQLite bench DB): PostgreSQL `pg_dump` 0.322 s (6.2 MB) and restore into a fresh database 1.743 s with identical row counts before/after; Baaravar SQLite online backup 0.171 s (19.8 MB) and `baravar migrate up` on the restored copy 0.434 s with `outcome=verified` and identical installation identity. 
**Functional restore check (same day).** The §13 restoration gap ("data layer only, no stack boot") was closed on the 10,000-item copies: Khabavar (main `37fc89d`) booted against the restored `khabavar_restore_big` database (`/readyz` 200) and served the restored run (GET import → COMPLETED, 50 pages, 10,000 items), `source-items` total 10,000 and `proposals?status=PENDING` total 10,000; Baaravar booted against the restored 10,000-product SQLite copy (`/api/health` 200), a credential issued on the restored copy and `POST /partner/v1/catalog/snapshots` returned 201 with 200 items on page 1 and `has_more=true`. A temporary admin row/session was added to the restored Khabavar copy for the read check; the restored copies were discarded afterwards.

Both operations are far inside the RTO ≤ 2 h target on local data; RPO ≤ 24 h is a backup-schedule commitment, not a measurable code property, and the restore was initially verified at the data layer only — see the functional restore check below for the stack-boot follow-up.


**100,000-item capacity boundary run and rate-limit retry fix (same day).** First attempt (khabavar `77bf7a7`, NFR-08 maximum catalog): the producer's default rate limit (120 requests/minute per credential) returned `429 rate_limited` with `Retry-After` at about request 120 of 501, and the consumer surfaced a generic `502 partner_unavailable` without retrying — the run stayed `IN_PROGRESS` with its cursor intact (resumable) but the import stalled. Defect against contract §8 (429 → retry only after `Retry-After` with jitter; 503 → bounded exponential backoff; 500 → only when `retryable=true`). Fixed in `d3l4var/khabavar` PR #16 → main `7f76c35`: `HTTPPartner` retry loop (budget 4) honoring `Retry-After` + 0–20% jitter for 429, bounded backoff for 503/retryable 500 with request-body rewind; exhausted 429 → `429 partner_rate_limited` and the run remains `IN_PROGRESS`. Unit tests: `TestHTTPPartnerRetriesRateLimitAfterRetryAfter`, `TestDefaultJitterBounds`, `TestHTTPPartnerRetryBoundsAndClassification`, `TestHTTPPartnerRetryable500Recovers`, `TestWriteImportErrRateLimited`. **Re-run on main `7f76c35`:** 100,000 seeded products (SQLite 45.9 MB, seed 4.9 s); snapshot create `201` in 3.09 s; staging import `COMPLETED` over 500 pages with 100,000 items, 0 quarantined, wall 250.5 s (~399 items/s) — wall time dominated by four rate-limit windows (501 requests at 120/min), not by processing. NFR-08 capacity maximum boundary exercised locally; NFR-09 10k targets unchanged.


**NFR-14 correlation evidence (same day).** The platform had trace helpers (`log.WithTrace/TraceFrom`) but no middleware attached a correlation id to requests, so journey-A admin responses/audit carried none. Added in `d3l4var/khabavar` PR #17 → main `7ae7c3c`: `internal/platform/log.TraceHeaders` generates a UUID when the inbound `X-Trace-Id` is missing/invalid (otherwise preserves it), stores it in the request context and echoes it as `X-Trace-Id`; wired outermost in `serve()`. The catalog-import error bodies now include `trace_id` when a trace is present, and `partner.import.*` audit payloads carry the same `trace_id` (copy-on-write merge in the service audit helper). Evidence: middleware unit tests (`trace_http_test.go`: preserved valid inbound; generated for empty/malformed input), `TestWriteImportErrRateLimited` (no `trace_id` without context; present with context), `TestPG_AuditRowsCarryTraceID` (all 3 run audit rows carry the request trace id). Existing log hygiene tests still pass.

**Limits:** local loopback, warm caches, one measurement run per size, no concurrent other load, no WAN/TLS overhead, SQLite and PostgreSQL on the same host; numbers are indicative only and are not a staging-host or production benchmark. NFR-12 RTO/RPO were measured separately (10,000-item copies, see addenda below). The 100,000-item run is a single local capacity run; it is not a throughput benchmark on staging hardware. NFR-11 partner downtime behavior was exercised by drill A (§12); NFR-14 log hygiene by the log-capture tests (§12).
- 2026-12-24 — Local NFR-09/10 measurement recorded in §13 (snapshot create, page fetch, staging import, concurrent creates — all within approved targets on local loopback; caveats listed); khabavar `b131eba` FR-A-07 omission test; FR-A traceability matrix added to KEY-EXEC-001 §2.1.
- 2026-12-24 — §13 addendum: NFR-12 backup/restore measured at 10,000-item scale locally (pg_dump 0.322 s, restore 1.743 s, counts identical; SQLite backup 0.171 s, bootstrap after restore 0.434 s `outcome=verified`).
- 2026-12-24 — Concurrency probe: concurrent `continue` could inflate counters/audit rows; fixed with optimistic `pages_committed` guard + `409 run_conflict` (khabavar `37fc89d`, PR #14, `TestPG_ConcurrentContinueDoesNotInflate`); recorded in §12 addendum.
- 2026-12-24 — §13 addendum: functional restore check — Khabavar and Baaravar both booted against the restored 10,000-item copies and served reads/partner snapshot (6/6 checks).
- 2026-12-24 — Ordered debug pass: baseline gates green on all three mains; producer idempotency concurrency probe (1×201 + 3×200 replay, distinct keys 4×201) and consumer real-audit graph test (khabavar `77bf7a7`, PR #15) recorded in §12; no new defect.
- 2026-12-24 — 100k capacity run exposed missing contract §8 retry semantics (429/503/retryable 500); fixed in khabavar `7f76c35` (PR #16) with unit tests; re-run completed 100,000 items over 500 pages in 250.5 s (0 quarantine); §13 addendum records both.
- 2026-12-24 — NFR-14: X-Trace-Id middleware + trace_id in import error bodies and partner.import.* audit rows (khabavar `7ae7c3c`, PR #17); §13 addendum records tests.
- 2026-12-24 — FR-A-06 probe: stale PENDING proposal survived unpriced/tombstone snapshots; fixed khabavar `a270dce` (PR #18) + `TestPG_UnpricedOrTombstoneDropsPendingProposal`; NFR-13 compat test `TestPartnerPageIgnoresUnknownFields`.
- 2026-12-24 — Approval-race probe: concurrent approve created two price records; fixed khabavar `542f2c9` (PR #19, migration 000018 approval claim, 409 proposal_in_progress) with `TestPG_ConcurrentApproveCreatesSinglePriceRecord` + `TestPG_ProposalClaimLifecycle`.
- 2026-12-24 — Admin mutation bodies capped at 16 KiB (`413 payload_too_large`, khabavar `2e33512`, PR #20, `TestAdminMutationsRejectOversizedBody`); approval crash-window residual risk documented.
