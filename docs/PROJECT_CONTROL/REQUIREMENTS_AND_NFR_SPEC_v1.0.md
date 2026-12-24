# Keyavar — Requirements & NFR Specification v0.1 (scope-conditional draft)

| Field | Value |
|---|---|
| Document ID | KEY-REQ-001 |
| Version | 1.0 |
| Status | **Approved for journey A** — 2026-12-24; requirement set A (FR-A-01…FR-A-16) is normative for the first release, B/C sets retained for future releases |
| Date | 2026-12-24 |
| Scope | Requirements and non-functional targets for the first commercial proof of the selected journey |
| Implementation authority | None |

This document is the development/design-stage requirement specification required by `DEVELOPMENT_LIFECYCLE_AND_DOCUMENT_GATES_v1.0.md` (KEY-GOV-001). It is anchored on the SAD (`SOFTWARE_ARCHITECTURE_DOCUMENT_v0.1.md`, KEY-ARCH-003) and the Initial Product Brief (`INITIAL_PRODUCT_BRIEF_v0.1.md`, KEY-PROD-001). Requirement sets are written per candidate; only the block of the selected journey is normative. Each requirement carries a verification method; design details remain in the contract/SAD and the security and failure addenda (`SECURITY_PRIVACY_DESIGN_v0.1.md` KEY-SEC-001, `FAILURE_REPLAY_DESIGN_v0.1.md` KEY-FAIL-001).

## 1. Global requirements (apply to every candidate)

| ID | Requirement | Verification |
|---|---|---|
| GR-01 | Product core operations MUST work without network access; any integration failure MUST NOT block local sales, purchase or accounting operations. | Product-level offline test; failure-injection test |
| GR-02 | No cross-product database access; every exchange uses a versioned, scoped contract over HTTPS. | Architecture review + code review of the implementation PR |
| GR-03 | Each data item has exactly one owning product; consumer-side data is never authoritative for producer-owned fields. | Data-ownership review against KEY-ARCH-003 §5.4 |
| GR-04 | Every created resource accepts an `Idempotency-Key`; replays with the same key and body return the original result; a different body returns `409`. | Contract negative cases + integration test |
| GR-05 | Money is integer rial (IRR); no floats; no Toman conversion in interchange. Unit conversion is an exact positive rational pair. | Validator + unit/integration tests |
| GR-06 | Timestamps are UTC RFC 3339 ending in `Z`; identifiers are non-space printable ASCII. | JSON Schema + validator negative cases |
| GR-07 | Secrets MUST be hashed at rest, never logged, never returned in generic settings or list/detail APIs; TLS is mandatory at network boundaries. | Security review + log-capture test |
| GR-08 | Producer and consumer MUST emit audit records with actor/integration, installation, correlation ID and outcome, excluding secrets, cursor values and out-of-scope business data. | Audit payload test |
| GR-09 | Every claim in delivered artifacts is classified R/O/C/P/A; CI-green is never reported as runtime proof. | Review checklist |
| GR-10 | No `main` change in the product repositories without the recorded I-1.5 implementation authorization. | Gate check per PR |

## 2. Candidate A — Baaravar → Khabavar catalog/base-price publication (if selected)

Normative contract: `CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.2.md` (KEY-INT-I1) with its OpenAPI 3.1 and JSON Schema 2020-12. Requirement IDs follow its sections.

| ID | Requirement | Contract ref | Verification |
|---|---|---|---|
| FR-A-01 | A Baaravar installation exposes a partner endpoint that creates an immutable catalog/price snapshot and returns its first page. | §4.1, §4.4; OpenAPI `createCatalogPriceSnapshot` | Contract test against schema; integration test |
| FR-A-02 | Snapshot creation MUST NOT mutate products, prices, stock, accounting, orders or storefront data and MUST be materialized from one consistent source read. | §4.1 | Integration test with concurrent source updates |
| FR-A-03 | Pages are ordered by `(source_product_id, source_product_unit_id)`; pagination uses opaque cursors bound to snapshot, installation, integration, scopes, contract version, page size and expiry; offset pagination is forbidden. | §4.2 | Cursor tamper/expiry negative tests |
| FR-A-04 | Page size defaults to 200, allowed range 1–500, fixed for the snapshot; max 100,000 items per snapshot; rejection before any partial snapshot is exposed. | §4.3, §4.2 | Boundary tests (page 0/1/500/501, item count limit) |
| FR-A-05 | Each item carries the identity tuple (`source_system`, `source_instance_id`, `source_product_id`, `source_product_unit_id`), `source_unit_id`, name fields, nullable `sku` (not empty string), `item_state`, positive `factor_numerator`/`factor_denominator`, price object, `source_updated_at`, `deactivated_at`. | §5; JSON Schema | Schema meta-validation + negative cases |
| FR-A-06 | Price is `priced` (integer rial string, `IRR`, validity bounds) or `unpriced` (amount null); `valid_until` must not precede `valid_from`; unpriced items never create publishable price proposals. | §5; §10.12 | Validator semantic checks + consumer tests |
| FR-A-07 | Inactive items are explicit tombstones (`item_state=inactive`, `deactivated_at` set); missing items/pages/failed requests are never tombstones. | §5, §6 | Consumer reconciliation tests |
| FR-A-08 | `source_instance_id` is the canonical Baaravar installation UUIDv4; missing/malformed/unverified identity fails closed for partner surfaces; no hostname/fingerprint/path substitution. | §3; KEY-SPEC-BAARAVAR-ID-001 | Unit + integration tests; T-0 closed |
| FR-A-09 | A dedicated partner credential bound to one installation and one consumer integration is required, with scopes `catalog:read` and `price:read`; local user tokens are never reused. | §7 | Auth/scope negative tests |
| FR-A-10 | The consumer (Khabavar) stores mappings keyed by the full source tuple and preserves audit history; imported data lands in a staging surface that cannot publish without explicit operator approval and never overwrites editorial content. | §3, §6, §10.11 | Khabavar-side integration tests + review of staging design |
| FR-A-11 | Replaying a page or snapshot converges without duplicate mappings or price proposals; page import and cursor advancement are atomic at the receiver. | §6 | Replay tests |
| FR-A-12 | Errors use RFC 9457 problem details with the status/code mapping of §8; stack traces, SQL, paths, secrets and cross-installation existence are never returned. | §8 | Negative tests per code |
| FR-A-13 | Cursor/snapshot expiry returns `410 snapshot_expired`; the consumer starts a new snapshot rather than mutating a cursor. | §4.2, §8 | Expiry test |
| FR-A-14 | Excluded fields (cost, margin, supplier/contact, customer, accounting identifiers, financial documents, stock) never appear in any payload. | §1, §10.14 | Allow-list test |
| FR-A-15 | Snapshot lifetime is at least 24 hours; idempotency key retention is at least the snapshot lifetime. | §4.3, §4.4 | Validator + integration test |
| FR-A-16 | Khabavar's product review/publish lifecycle (`DRAFT → DATA_REVIEW → APPROVED → PUBLISHED`) and editorial publish gate remain authoritative; import cannot bypass them. | Evidence §2.1; KEY-PROD-001 §4.1 | Staging integration review |

**Known implementation gap (from evidence audit):** Khabavar has no `source_*`/provenance columns and no staging/proposal tables today — FR-A-10 requires designing them in the implementation PR; Baaravar has no partner API and no installation identity (FR-A-08) yet.

## 3. Candidate B — Khabavar → one marketplace channel (if selected)

| ID | Requirement | Verification |
|---|---|---|
| FR-B-01 | Exactly one marketplace provider chosen by the owner (OD-14); no multi-provider abstraction in the first proof. | Scope review |
| FR-B-02 | Provider access MUST be evidenced (P) before design proceeds: official API/partner docs, account eligibility, sandbox/test account, rate limits, fees, automation terms. | Evidence register entry |
| FR-B-03 | Listings are created from approved catalog items only; published prices follow Khabavar's approved price, never a cost or inferred price. | Integration tests |
| FR-B-04 | Listing field/category mapping is explicit and recorded per item; unmatched categories are quarantined, not guessed. | Mapping tests |
| FR-B-05 | Every listing operation is idempotent and reconcilable (external ID ↔ local variant) with a recorded result. | Replay/reconciliation tests |
| FR-B-06 | The proof is listing-only unless order/cancellation/return lifecycle is separately evidenced and approved; no fulfillment/accounting claims. | Scope review |
| FR-B-07 | Provider rate limits and errors are honored; retries are bounded and never loop on auth failure. | Rate-limit/backoff tests |
| FR-B-08 | Credentials are stored as hashes/secrets per provider policy, revocable, never logged; no provider secret in the repository. | Secret scan + review |
| FR-B-09 | Removing or pausing a listing is a distinct, auditable operation; never silent deletion of editorial content. | State tests |
| FR-B-10 | Provider-side result must be independently verifiable (marketplace page or API read) before success is claimed. | Verification record |

## 4. Candidate C — Khabavar → Yadavar verified campaign event (if selected)

| ID | Requirement | Verification |
|---|---|---|
| FR-C-01 | Only a verified publisher may create a campaign; verification rules are defined by OD-15 and recorded per publisher. | Policy review + tests |
| FR-C-02 | A campaign is time-bounded with explicit `start_at`/`end_at`, status and expiry; supports update, cancel and revoke. | Lifecycle tests |
| FR-C-03 | Delivery lands in Yadavar as an attributable event (`source` + `event_origin=EXTERNAL`) only after explicit user opt-in; no delivery to non-consenting users. | Consent tests |
| FR-C-04 | Campaign identity is stable and deduplicated (source + source_event_id unique); replay/duplicate deliveries converge. | Dedup tests |
| FR-C-05 | Delivery is at-least-once with HMAC-signed payloads, bounded retry (5 attempts, 30/120/600/3600 s backoff), disable-on-failure and a terminal `webhook.delivery_failed` signal. | Retry/failure tests; matches Yadavar current behavior |
| FR-C-06 | Expiry is enforced: an expired campaign never creates new events; expiry/update/cancel propagate to Yadavar within a bounded window. | Expiry tests |
| FR-C-07 | Private calendar/task/note content is never exposed to the publisher; only minimal delivery status may return. | Data-allowlist test |
| FR-C-08 | Organic relevance is independent of payment; sponsored content is labelled if ever introduced; no paid ranking in the first proof. | Ranking review |
| FR-C-09 | Event taxonomy (event/offer/advertisement/reminder/recommendation) is implemented per OD-15; unknown enum values are quarantined. | Schema/negative tests |
| FR-C-10 | Generic Yadavar capabilities already present (webhooks, OAuth/service tokens, discovery sources) are reused; ingestion `suggested_events` flow is not claimed to be business campaign publishing until FR-C-01…C-06 are proven. | Gap review |

## 5. Non-functional requirements (draft targets; final numbers fixed in the execution/test documents)

| ID | Area | Requirement (draft) | Target | Verification |
|---|---|---|---|---|
| NFR-01 | Offline | Baaravar core works with no network; partner surfaces fail closed when identity/network absent. | Always | Offline + failure-injection tests |
| NFR-02 | Data integrity | rial integer round-trip exact; int64 bound enforced; rational factors in lowest terms; no floats. | Always | Validator + property tests |
| NFR-03 | Security posture | TLS mandatory; hashed secrets; least-privilege scopes; SSRF guard on outbound fetches; no secret in logs/errors. | Always | Security review + tests |
| NFR-04 | Privacy | No private user content leaves its owner; opt-in delivery; revocation effective for new deliveries immediately. | Always | Consent/revocation tests |
| NFR-05 | Robustness | Idempotency, retries with jitter, quarantine on invalid page/item, fail-closed identity, no partial snapshot presented as complete. | Always | Failure tests (KEY-FAIL-001) |
| NFR-06 | Auditability | Every accepted mutation and delivery has an audit/outbox record with correlation ID; retention per product policy. | Always | Audit payload tests |
| NFR-07 | Operability | Setup/upgrade/backup/restore/rollback executed from the runbook by a named operator. | Always | Dry-run record |
| NFR-08 | Capacity (A) | Snapshot ≤ 100,000 items; page 200 default (1–500); cursor/snapshot expiry ≥ 24 h. | Contract defaults | Boundary tests |
| NFR-09 | Latency (journey A) | Snapshot creation p95; page retrieval p95; staging import time. | **Snapshot create p95 ≤ 5 s (1,000 items) / ≤ 30 s (10,000 items); page fetch p95 ≤ 1.5 s (200 items); staging import ≤ 60 s per 10,000 items** — approved 2026-12-24 (journey A) | Benchmark on staging |
| NFR-10 | Throughput (journey A) | Concurrent snapshot creations; import throughput. | **2 concurrent snapshot creations per installation; 10,000 items per 60 s import** — approved 2026-12-24 (journey A) | Load/benchmark test |
| NFR-11 | Availability | Partner surface availability; local core unaffected by integration downtime. | **Local core = always (offline); partner surface best-effort in the first proof (no SLA)** — approved 2026-12-24 | Failure drill |
| NFR-12 | RPO/RTO | Backup/restore targets for each product store. | **RPO ≤ 24 h (plus manual backup before any migration); RTO ≤ 2 h** — approved 2026-12-24 | Restore drill |
| NFR-13 | Compatibility | Additive optional fields allowed; breaking change requires major contract version; unknown fields ignored, unknown enums quarantined. | Always | Schema tests |
| NFR-14 | Observability | Correlation/trace ID on every request; no sensitive payloads in logs. | Always | Log inspection test |
| NFR-15 | Accessibility/UX (C) | User-facing suggested/campaign event display follows Yadavar's existing UI conventions and consent model. | **N/A — journey C not selected**; retained for future use | UI review/e2e |

## 6. Traceability and acceptance mapping

| Source | Requirement linkage |
|---|---|
| Initial Product Brief §5 rules | GR-01…GR-10, NFR-01…NFR-14 |
| Contract v0.2 §10 acceptance criteria | FR-A-01…FR-A-16 |
| SAD §6 NFR baseline | NFR-01…NFR-15 |
| SAD §7 failure model | NFR-05, FR-A-06/07/11/12/13, FR-C-05/06 |
| Evidence register §3/§4/§5 gaps | FR-A-08/A-10/A-14, FR-B-02, FR-C-01/C-09 |

Each requirement maps to at least one test case in the execution/test documents (to be written) and to an implementation item in the WBS.

## 7. Change log

- 2026-12-24 — Created v0.1 scope-conditional requirements and NFR specification; no journey selected; implementation not authorized.
- 2026-12-24 — Approved v1.0 for journey A (OD-11/OD-12/OD-13 resolved): §2 FR-A set normative; NFR-09…NFR-12 numeric targets filled; NFR-15 marked N/A (C not selected); file renamed from `REQUIREMENTS_AND_NFR_SPEC_v0.1.md`.
