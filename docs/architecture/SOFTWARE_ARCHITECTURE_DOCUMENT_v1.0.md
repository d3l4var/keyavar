# Keyavar — Software Architecture Document (SAD) v0.1

| Field | Value |
|---|---|
| Document ID | KEY-ARCH-003 |
| Version | 1.0 |
| Status | **Approved architecture baseline for journey A** — 2026-12-24 (OD-11/OD-12/OD-13 resolved); B/C-conditional sections remain provisional |
| Date | 2026-12-24 |
| Scope | Target architecture for the Keyavar ecosystem (Yadavar, Baaravar, Khabavar) and the cross-product integration layer |
| Implementation authority | None |

This document is the software-architecture baseline required by `DEVELOPMENT_LIFECYCLE_AND_DOCUMENT_GATES_v1.0.md` (KEY-GOV-001). It consolidates the verified current-state facts and the proposed target architecture. It does **not** select the first commercial journey (OD-11), the first segment (OD-12) or the first-release boundary (OD-13), and it authorizes no implementation.

## 1. Purpose, scope and reading guide

- **In scope:** architectural drivers, current-state architecture of the three products, target ecosystem architecture, integration patterns and contracts, identity and security, failure/consistency model, deployment topology, and open architectural decisions.
- **Out of scope:** detailed requirement specifications, API field-level design beyond the referenced contracts, test plans, and product-specific runbooks — these are separate documents tracked in `DOCUMENT_PACK_REGISTER_v0.1.md` (KEY-GOV-006).
- **Conventions:** "MUST/MUST NOT/SHOULD/MAY" are normative. Verified current-state statements cite repository and SHA; proposals are labelled **Proposed**. Sections marked **(conditional)** apply only if the corresponding journey (A/B/C) is selected.

## 2. Architectural drivers and constraints

| ID | Driver | Source | Architectural consequence |
|---|---|---|---|
| D-1 | Runtime independence of every product | Owner direction OD-01, OD-03; README principle 1 | No product may require another product's runtime or the Keyavar repository to perform its core work; integrations are optional adapters |
| D-2 | Baaravar remains local-first, offline-capable, low-resource | README principle 2, OD-04 | Core accounting/POS stays in a local SQLite database; network features are additive and must degrade safely offline |
| D-3 | No direct cross-product database access | README principle 8; KEY-INT-001 | Every exchange uses versioned, scoped contracts over HTTP/events; each data item has one owning product |
| D-4 | Versioned, minimal, scoped data exchange | KEY-INT-001; Catalog/Price Snapshot v0.2 | Explicit contract versions, allow-listed fields, idempotency keys, correlation IDs, audit |
| D-5 | Privacy, consent, revocation and audit for user-facing delivery | OD-05; Yadavar architecture | Opt-in delivery, user decisions on suggested events, revocable tokens, no private-calendar disclosure |
| D-6 | Organic relevance separated from paid placement | README principle 6; OD-09 | Ranking inputs exclude payment; sponsored content is explicitly labelled if it ever exists |
| D-7 | Third-party extensions isolated from core processes | README principle 7 | Plugin/extension work is a later gate with isolation, permissions and security review |

## 3. System context

```
                    ┌──────────────────────────────────────────────┐
   shop operator ──▶│ Baaravar (local desktop/web, Go+SQLite)      │
                    │ products, units, prices, stock, accounting   │
                    └───────────────┬──────────────────────────────┘
                                    │ optional partner contract (read-only snapshot, proposed)
                                    ▼
   online customer ▶│ Khabavar (server, Go+PostgreSQL)             │◀── editorial & publication owner
                    │ catalog, pricing, commerce, content, outbox │
                    └───────────────┬──────────────────────────────┘
                                    │ optional verified event/campaign delivery (proposed)
                                    ▼
   end user       ▶│ Yadavar (NestJS API + PostgreSQL + Redis;   │
                    │ React web, planned Android; webhooks/OAuth)  │
                    └──────────────────────────────────────────────┘

   Keyavar repository: canonical architecture, contracts, decisions, audits, runbooks (documents only)
```

External actors not owned by Keyavar: payment providers, SMS/notification providers, Iranian marketplaces (candidate B), app stores. Each is integrated only through an approved contract and credential policy.

## 4. Current-state architecture (verified, read-only)

Facts below were verified on the recorded `main` SHAs (see `DISCOVERY_EVIDENCE_REGISTER_v0.1.md` §2.1 and `BAARAVAR_I-1.0_CURRENCY_UNIT_INSTALLATION_AUDIT.md` §3.1). They describe what exists; they do not assert production readiness.

### 4.1 Baaravar — `main@1166fce1f4`

- Go modular monolith with a SQLite database (STRICT tables); single-store, single-user shop operations; local-first.
- Domain modules include products/units, sales, purchasing, accounting, inventory, cash, reporting, fiscal periods, backup.
- Money is stored as integer rial (`int64`); Toman is a display/input conversion only.
- Product-unit conversion is an exact positive rational pair; base unit is 1/1.
- Backup uses `VACUUM INTO`; restore replaces the DB via temporary file and atomic rename.
- 44 migrations on `main`; Draft PR #5 branch carries migrations `0045`–`0060` and further P0 work (unmerged).
- No installation identity, no partner API and no snapshot export exist. The accepted installation-ID ADR/spec (`KEY-ADR-BAARAVAR-ID-001`, `KEY-SPEC-BAARAVAR-ID-001`) is design-only until the I-1.5 implementation gate.

### 4.2 Khabavar — `main@5078b1c064`

- Go server application with PostgreSQL; 16 `up` migrations covering identity, catalog, supplier, inventory, pricing, commerce, fulfillment, content, audit, DB roles, OIDC refresh tokens, outbox claim, order number sequence, idempotency, return requests.
- Catalog: `products`, `product_variants` (unique `sku`, status `DRAFT/ACTIVE/INACTIVE/DISCONTINUED`), attributes, media; lifecycle `DRAFT` → `DATA_REVIEW` → `APPROVED` → `PUBLISHED` (plus `PAUSED`, `DISCONTINUED`); only `PUBLISHED` products are publicly visible; publish is refused unless editorial fields exist (`ErrPublishGateMissing`).
- Pricing: `product_price_records` with `selling_price BIGINT` in `IRR`, `valid_from`/`valid_until`, `approved_by`.
- Editorial content in `topics` / `articles` tables; media in `media_assets` / `product_media`.
- Audit/events via a `domain_events` outbox and audit records; notifications are mock-oriented for OTP/order flows.
- No marketplace provider adapter (only proposed `ADR-ARCH-012-b2b-marketplace.md`), no partner snapshot consumer, and no import provenance or staging/proposal tables.
- Business identity is currently a specialist sleep-commerce shop; Draft PR #5 adds a reference-integration validation plan only.

### 4.3 Yadavar — `main@0aa2da8a38`

- NestJS backend with Prisma/PostgreSQL and Redis; React frontend; 27 Prisma migrations.
- Calendar domain: `events` with `source`, `event_origin` (`PERSONAL/EXTERNAL/SUGGESTED`), attendees, follow-ups, preparations; tasks, notes, planning, labels.
- Integration infrastructure: `webhook_subscriptions` (user-scoped URL, `events[]`, hashed signing secret, failure counter) and `webhook_deliveries` (per-attempt rows, `next_retry_at`); `WEBHOOK_EVENTS` includes `event.suggested`, `event.confirmed`, `change_set.proposed/applied`, `disruption.detected`, `daily_review.ready`; 5 attempts with 30/120/600/3600 s backoff, disabling the subscription on failure and emitting `webhook.delivery_failed`.
- OAuth 2.0 authorization-code tables (`oauth_clients` with redirect-URI and scope limits, `oauth_authorization_codes`, `oauth_tokens`) with scopes `tasks.*`, `calendar.*`, `notes.*`, `planning.*`; `service_tokens` per external source (hash, scopes, allowed IPs, expiry, revoke).
- External-event discovery subsystem: `discovery_sources` (`source_id` unique, `source_type`, `connector_type`, `is_user_authorized`, `rate_limit_per_hour`), `suggested_events` (`source_id`+`source_event_id` unique, `event_type` enum, price/discount fields, `user_decision` `PENDING/ACCEPTED/REJECTED/SAVED_FOR_LATER`), `discovery_ingestion_logs`; connectors `custom-http` and `eventbrite` with an SSRF guard.
- Not present: commercial publisher verification, campaign/offer lifecycle with update/cancel/expiry, paid-placement vs organic separation, consent policy model, and any Khabavar integration.

### 4.4 Keyavar — documents and gates only

- Contains architecture, governance, discovery instruments, contracts and audits; CI enforces `Docs Hygiene` and `Contract Validation` on every commit; `main` is protected.
- No runtime service, no database, no credentials, no deployment.

## 5. Target ecosystem architecture (Proposed)

### 5.1 Principles

1. Each product owns its data and exposes only scoped, versioned contracts; there is no shared database and no cross-product DB read (D-3).
2. Integration is an **optional adapter** in the consuming product, never a core dependency (D-1).
3. Every write-capable exchange is idempotent and auditable; read-only projections are preferred for the first proof (D-4).
4. Identity is per-installation, local-first, and never a network dependency for local operation (D-2, installation-ID ADR).
5. User-facing delivery is opt-in, revocable, and separated from ranking/paid placement (D-5, D-6).

### 5.2 Logical building blocks

| Block | Responsibility | Owner today | Status |
|---|---|---|---|
| Local shop core | Products, units, prices, stock, accounting, backup | Baaravar | Exists (Go/SQLite) |
| Catalog & storefront | Editorial catalog, variants, price approval, publication, orders, content | Khabavar | Exists (Go/PG) |
| Calendar & delivery | Personal calendar, events, suggestions, consents, notification delivery | Yadavar | Exists (NestJS/PG/Redis) |
| Partner contract surface | Versioned read APIs + signed events between products | Producer product (Baaravar or Khabavar) | Proposed — spec exists for A (`KEY-INT-I1` v0.2), nothing implemented |
| Installation identity | Immutable per-installation UUIDv4 inside the product DB | Baaravar (spec); analogues TBD for others | Spec accepted; not implemented |
| Credential & scope model | Partner credentials bound to one installation + integration; hashes only; rotation/revocation | Producer product | Proposed (contract §7); Yadavar has generic OAuth/service-token precedent |
| Event transport | Outbox in producer; webhook delivery with retries, HMAC signing, dead-letter handling | Producer + consumer | Khabavar has outbox pattern; Yadavar has webhook delivery; no cross-product wiring |
| Discovery/events domain | Suggested/verified events, user decisions, delivery control | Yadavar | Exists generically; no publisher/campaign lifecycle |
| Keyavar control plane | Decisions, contracts, audits, document gates | Keyavar (docs) | Exists |

### 5.3 Integration styles (normative for proposals)

- **Query/command (synchronous):** versioned partner REST over TLS with a dedicated partner credential, explicit scopes, `Idempotency-Key` on creates, and RFC 9457 problem details. The Catalog/Price Snapshot contract v0.2 and its OpenAPI/JSON Schema are the reference pattern, including immutable snapshots and opaque cursors.
- **Notifications (asynchronous):** transactional outbox in the producer; delivery to a consumer endpoint with HMAC-signed payloads, at-least-once semantics, bounded retry with backoff, and a terminal failure signal. Consumers MUST be idempotent and MUST tolerate duplicates, delays and out-of-order delivery.
- **Mapping tables live in the consumer**; the producer never stores consumer IDs. `external_mapping` tables are consumer-owned and follow the full identity tuple of the source.
- **No polling the producer database; no direct DB connection; no shared schema.**

### 5.4 Data ownership matrix

| Data | Owner | Consumers (proposed) | Notes |
|---|---|---|---|
| Product identity, sellable units, base unit, base sale price, stock | Baaravar | Khabavar (via contract) | Read-only projection only; cost/margin/supplier never exported |
| Storefront catalog, editorial content, media, publication state, orders, approved public price | Khabavar | Yadavar (events only, if C) | Khabavar approval workflow is authoritative for published price |
| User calendar, tasks, notes, personal context, consent and delivery decisions | Yadavar | none | Never exposed to producers; only delivery status may return |
| Shared contracts, decisions, audits | Keyavar | all | Documents only, no runtime data |

## 6. Cross-cutting non-functional requirements (baseline; numbers to be fixed in the product brief)

| Area | Requirement (draft) | Evidence / verification path |
|---|---|---|
| Availability / offline | Baaravar core operations MUST work with no network; integration failure MUST NOT block local sales or accounting | Product-level tests; failure-injection tests per journey |
| Security | TLS mandatory at every network boundary; credentials stored as hashes; least-privilege scopes; no secrets in URLs/logs/errors; SSRF guard on outbound fetches | Security review + negative tests per implementation PR |
| Privacy / consent | No private calendar content leaves Yadavar; opt-in delivery; revocation effective immediately | Consent tests; audit trail of decisions |
| Integrity | Money in integer rial (IRR), no floats; exact rational unit conversion; immutable snapshots; audit events for every accepted mutation | Contract validator + product tests |
| Robustness | Idempotency keys on creates; retries with bounded backoff; tombstones distinct from absence; fail-closed on missing/malformed identity | Contract negative cases + integration tests |
| Observability | Correlation/trace ID on every request; outbox/audit records; no sensitive payloads in logs | Audit event checks |
| Performance | Page sizes and rate limits bounded (contract defaults: page 200, max 500; records 100k max). Explicit latency/throughput targets are **TBD** pending product brief | Benchmark per journey after scope is fixed |
| Operability | Backup/restore and upgrade procedures documented per product; recovery tested | Runbooks (to be written once scope is fixed) |

## 7. Failure and consistency model

1. **Snapshot immutability:** exports are materialized once and read from that materialization; partial snapshots are never presented as complete.
2. **Tombstones:** inactive items are explicit `inactive` records with a deactivation timestamp; a missing item or failed page is never treated as a deletion.
3. **Idempotency:** repeated create requests with the same key and body replay the original result; the same key with a different body is a `409` conflict.
4. **Retries:** bounded exponential backoff with jitter; after the retry budget the subscription is disabled and a failure event is emitted (existing Yadavar behavior); dead-letter/quarantine handling is required at the consumer.
5. **Fail closed:** missing, malformed or unverified installation identity blocks partner surfaces while local operations continue.
6. **Outbox:** state change and event record commit in one transaction; delivery happens after commit; consumers deduplicate by event ID.
7. **Partial failure at the consumer:** a page that fails validation is quarantined and the reconciliation is not marked complete.

## 8. Security and authorization architecture

- **Authentication:** dedicated partner credentials (opaque bearer tokens bound to one installation and one consumer integration), OAuth 2.0 authorization-code for user-delegated third-party apps (Yadavar precedent), and per-source service tokens for inbound machine access (Yadavar precedent).
- **Authorization:** explicit scopes per credential (`catalog:read`, `price:read` for A; `tasks/calendar/notes/planning` read/write for Yadavar), enforced per request together with installation binding and integration status.
- **Secrets:** hashed at rest; never returned in list/detail APIs; never logged; rotation and immediate revocation supported; re-keying a copied installation disables copied credentials and requires re-consent (installation-ID ADR).
- **Network:** TLS at deployment boundaries; SSRF guard for outbound connectors; rate limits and size limits at the edge.
- **Audit:** producer and consumer audit events with actor/integration, installation, snapshot/correlation IDs and outcome; no secrets or cursor tokens in audit payloads.
- **Plugins (future gate):** third-party extensions run outside the core process with isolation and explicit permissions (D-7); no plugin architecture is designed here.

## 9. Deployment topology (current reality, target TBD per scope)

| Component | Current deployment reality | Notes |
|---|---|---|
| Baaravar | Local desktop app on the operator machine (Linux/Windows builds in CI); SQLite file in the data dir | Self-hosted, offline; any partner surface would be opt-in and locally configured |
| Khabavar | Server deployment with PostgreSQL (container/Dockerfile present); nginx/systemd not asserted here | Server-side commerce instance |
| Yadavar | Server-side NestJS + PostgreSQL + Redis; React web; nginx/systemd in its own repo | Planned Android native client is a Yadavar product decision |
| Keyavar | GitHub repository + CI only | No runtime |

Target topology for the first proof will be fixed in the Initial Product Brief and the execution documents once OD-11…OD-13 are resolved.

## 10. Architecture decisions and their status

| Decision | Document | Status |
|---|---|---|
| Installation identity lifecycle (Baaravar) | `BAARAVAR_INSTALLATION_ID_LIFECYCLE_ADR_PROPOSAL_v0.1.md` (KEY-ADR-BAARAVAR-ID-001) | Accepted with clarifications 2026-12-23; design-only until I-1.5 |
| Installation identity implementation spec | `BAARAVAR_INSTALLATION_ID_IMPLEMENTATION_SPEC_v0.1.md` (KEY-SPEC-BAARAVAR-ID-001) | Accepted basis for planning; T-0 closed; no PR authorized |
| Catalog/Price Snapshot contract | `CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.2.md` + OpenAPI + JSON Schema | Conditional design candidate; validator green; not implemented |
| Product boundaries & entitlements | `PRODUCT_BOUNDARIES_AND_ENTITLEMENTS_v1.0.md` (KEY-ARCH-002) | Proposed policy |
| Ecosystem architecture | `ECOSYSTEM_ARCHITECTURE_v1.0.md` (KEY-ARCH-001) | Proposed; this SAD supersedes it as the integration/architecture reference where they differ |
| Marketplace connectivity | Khabavar `ADR-ARCH-012-b2b-marketplace.md` | Proposed in Khabavar; no provider selected |
| Lifecycle & document gates | KEY-GOV-001 | Approved 2026-12-24 (OD-17) |

## 11. Open decisions that shape this architecture

| Decision | Effect on this document |
|---|---|
| OD-11 first journey (A/B/C/D) | Selects which integration contract becomes the first implementation target; §5.2 partner-surface row and §9 target topology stay provisional |
| OD-12 first segment | Drives onboarding, support and performance targets in the product brief |
| OD-13 first-release scope / non-goals | Fixes the boundary of the first release and the execution plan |
| OD-14 marketplace provider | Determines provider-specific constraints if B is chosen |
| OD-15 Yadavar event semantics | Determines the event/offer/reminder taxonomy and consent rules for C |
| OD-16 commercial model | Determines entitlement enforcement; not a prerequisite for the first proof |

## 12. Risks and mitigations

1. **Semantic mismatch across products** (units, currency, identity) — mitigated by contracts, validators and negative tests; audit evidence recorded in KEY-DISC-003.
2. **Temptation to share the database** — prohibited by D-3 and review gates.
3. **Unproven external dependencies** (marketplace APIs, campaign delivery) — must be evidenced (P/O) before they enter scope.
4. **Credentials/secret leakage** — hashes only, audit rules, secret-scanning gates in child repos; Khabavar's security gate failure is recorded as needing investigation before release claims.
5. **Stale product docs vs. code** — always cite repository + SHA; refresh before use.
6. **Scope creep into website builder/plugins** — explicitly deferred (OD-07, OD-08).

## 13. Traceability and verification status

- Every current-state statement above cites a verified SHA or a named repository document; runtime behavior is **not** claimed.
- Contract validation is automated (Contract Validation workflow: JSON Schema meta-validation, positive fixture, negative cases, OpenAPI 3.1 bundling).
- Governance and documentation consistency is automated (Docs Hygiene workflow: links, Document IDs, OD coverage, README coverage, handoff structure/header).
- This SAD itself requires owner review before it becomes an approved design document (KEY-GOV-001 gate).

## 14. Next documents (see KEY-GOV-006 for the full map)

1. Initial Product Brief (blocked on OD-11…OD-13; draft skeleton can be prepared).
2. Requirements and NFR specification for the selected journey.
3. Per-journey security/privacy and failure design addenda.
4. Execution and test documents: WBS, test matrix, environments, migration/rollout/rollback.
5. Runbooks: setup, deploy/upgrade, monitoring, recovery/support, credential rotation and revocation.
6. Implementation authorization (I-1.5) — explicit owner gate before any product-repository code change.

## 15. Change log

- 2026-12-24 — Created v0.1 draft. Consolidates verified current-state architecture and proposed target architecture; does not select a journey or authorize implementation.
- 2026-12-24 — Approved v1.0 baseline for journey A (OD-11/OD-12/OD-13 resolved); B/C-conditional sections remain provisional; file renamed from `SOFTWARE_ARCHITECTURE_DOCUMENT_v0.1.md`.
