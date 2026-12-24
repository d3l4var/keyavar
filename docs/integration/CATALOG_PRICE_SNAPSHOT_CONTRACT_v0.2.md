# Catalog & Price Snapshot Contract — v0.2

| Field | Value |
|---|---|
| Contract | KEY-INT-I1 |
| Version | 0.2 (conditional design candidate; review only if journey A is selected) |
| Status | Conditional proposal; not approved as the first journey; documentation only; not implemented |
| Date | 2026-12-23 |
| Producer | Baaravar |
| Consumer | Khabavar / Reference Commerce |
| Supersedes | Clarifies v0.1; does not authorize runtime integration |
| Normative API | [OpenAPI 3.1](openapi/catalog-price-snapshot.v1.yaml) |
| Normative payload schema | [JSON Schema 2020-12](schemas/catalog-price-snapshot-page.v1.schema.json) |

## 1. Purpose and scope

If the owner selects candidate A after Discovery, I-1 would transfer a bounded, immutable, read-only projection of Baaravar product/unit identity and base sale price to Khabavar. Until that decision, this is a conditional design candidate and does not establish A as the first commercial journey. Khabavar may create or update external mappings and price proposals in staging. It remains authoritative for editorial storefront content and approval/publication of storefront prices.

This contract does not create orders, reserve or deduct stock, write accounting documents, publish marketplace listings, or send Yadavar notifications. It does not expose purchase cost, margin, supplier/contact data, customer data, accounting identifiers, or financial documents.

The contract is a design artifact. No endpoint, credential, snapshot store, event publisher, or runtime behavior is claimed to exist.

## 2. Normative language and compatibility

The terms MUST, MUST NOT, SHOULD, SHOULD NOT, and MAY are normative.

- The HTTP API is versioned under \`/partner/v1\`.
- JSON is UTF-8. Timestamps are RFC 3339 UTC values ending in \`Z\`.
- Unknown response fields MUST be ignored by consumers; unknown enum values MUST be quarantined rather than guessed.
- Removing or changing the meaning/type of a field requires a new major contract version.
- Additive optional fields may be introduced without changing the major version.
- Monetary amounts are integer rial. The currency code is \`IRR\`. No Toman conversion or floating-point amount is permitted.
- Identifiers and timestamps MUST be non-space printable ASCII (0x21–0x7E); \`snapshot_id\` MUST NOT contain whitespace.
- Product/unit conversion is an exact positive rational pair; labels are not evidence of dimensional equivalence.

## 3. Identity and ownership

The mapping key is the complete tuple:

\`source_system + source_instance_id + source_product_id + source_product_unit_id\`

- \`source_system\` is fixed to \`baaravar\`.
- \`source_instance_id\` is the canonical installation UUID, not a credential and not a store/customer identifier.
- Product, product-unit, and unit IDs are opaque source identifiers. Consumers MUST NOT parse or regenerate them.
- SKU, barcode, product name, unit name, and display labels are mutable attributes, never identity keys.
- Khabavar product and variant IDs remain local to Khabavar.
- Baaravar owns product identity, sellable-unit identity, base unit, and source sale price.
- Khabavar owns editorial title/description/media, storefront publication state, and approved public price.

**Installation identity gate:** \`source_instance_id\` is required by the target schema but is not eligible for production use until Baaravar implements the accepted Installation ID ADR and passes its migration, bootstrap, immutability, backup/restore, clone/re-key, and audit acceptance tests. Until then, I-1 remains design-only. A missing, malformed, or unverified installation ID MUST fail closed; consumers MUST NOT substitute a hostname, machine fingerprint, database path, SKU, or generated receiver-side value.

## 4. Snapshot lifecycle and consistency

### 4.1 Create once, page many

The producer creates a materialized immutable snapshot through:

- \`POST /partner/v1/catalog/snapshots\` — create a snapshot and return its first page.
- \`GET /partner/v1/catalog/snapshots/{snapshot_id}/pages?cursor=...\` — retrieve a subsequent page from that exact snapshot.

The POST creates only export metadata and an immutable projection. It MUST NOT mutate products, prices, stock, accounting, orders, or storefront data.

A database-consistent source read MUST be used while materializing the snapshot. All pages MUST be served from that immutable materialization, not from live product tables. This is required because a long-lived SQLite read transaction cannot be assumed to span independent HTTP requests. A watermark plus keyset pagination over mutable live rows alone is insufficient to guarantee a consistent multi-page export.

### 4.2 Deterministic ordering and cursor

- Items are ordered by the binary/ordinal tuple \`(source_product_id, source_product_unit_id)\`; the ordering is stable for the lifetime of a snapshot.
- Offset pagination MUST NOT be used.
- Page size is 200 by default; allowed range is 1–500. The selected size is fixed for the snapshot.
- A cursor is opaque, integrity-protected, and bound to snapshot ID, source installation, consumer integration, granted scopes, contract version, page size, last ordering key, and expiry.
- Consumers MUST store and replay the cursor exactly as received. They MUST NOT decode, edit, synthesize, or log it.
- Repeating a page request with the same valid cursor returns the same page representation.
- Cursor expiry or snapshot expiry returns \`410 snapshot_expired\`; the consumer starts a new snapshot rather than trying to repair the cursor.

### 4.3 Snapshot bounds

- Snapshot lifetime: 24 hours minimum; the producer MAY retain it longer.
- Maximum materialized item count: 100,000 per snapshot in v1.
- The producer MUST reject a request that exceeds a documented limit before exposing a partial snapshot.
- A snapshot is either fully materialized and readable or failed; partial materialization MUST NOT be presented as complete.
- Snapshot IDs are opaque random identifiers. They are not authorization credentials.

### 4.4 Idempotent creation

Every create request MUST include an \`Idempotency-Key\` header (1–128 printable ASCII characters excluding space, i.e. bytes 0x21–0x7E; the OpenAPI schema enforces the same range).

- Same key + same authenticated principal + same canonical request body returns the original snapshot; the replay response MUST include \`Idempotency-Replayed: true\`.
- Same key with a different canonical request body returns \`409 idempotency_conflict\`.
- Key retention MUST be at least 24 hours and no shorter than snapshot lifetime.
- A replay after the snapshot expires returns \`410 snapshot_expired\`; it MUST NOT silently create a replacement snapshot.

## 5. Item and price semantics

Each snapshot item represents one source product-unit pair.

Required identity and descriptive fields:
- \`source_product_id\`, \`source_product_unit_id\`, \`source_unit_id\`
- \`product_name\`, \`unit_name\`, \`sku\` (nullable where source data is absent; \`sku\` MUST be \`null\`, never an empty string, when absent)
- \`item_state\`: \`active\` or \`inactive\`
- \`factor_numerator\`, \`factor_denominator\`: positive integers relative to the product base unit; base unit is exactly 1/1
- \`source_updated_at\`

Price is represented as an object:
- \`price.status\`: \`priced\` or \`unpriced\`
- \`price.amount_rial\`: non-negative integer when priced; null when unpriced
- \`price.currency\`: \`IRR\`
- \`price.valid_from\` and \`price.valid_until\`: UTC timestamps or null when no validity bound is recorded; when both are present, \`valid_until\` MUST NOT precede \`valid_from\`

A consumer MUST NOT infer a price from purchase cost, margin, another unit, another currency, or a stale storefront price. An unpriced item may be mapped but MUST NOT create a publishable price proposal. Price proposals remain staging records until Khabavar's own approval workflow accepts them.

Inactive items are explicit tombstones. They retain the full source identity tuple, set \`item_state=inactive\`, and include \`deactivated_at\`. An inactive item is not a hard-delete instruction for Khabavar editorial content. The consumer may deactivate the source mapping/listing according to its own policy, but MUST preserve audit history and must not erase the Khabavar-owned product record.

## 6. Reconciliation and replay

- Importing the same snapshot/item more than once MUST converge on the same mapping and staging state; it MUST NOT create duplicate products, variants, or price proposals.
- The receiver records snapshot ID, source identity tuple, source update timestamp, contract version, import result, and completion time.
- A missing item on a page, a missing page, a failed request, or an expired cursor is never a tombstone.
- Full reconciliation is allowed only after every page has been fetched and validated, the terminal page has \`next_cursor=null\`, and the snapshot has \`include_inactive=true\`.
- If any page fails validation, the receiver quarantines the affected item/page and MUST NOT mark the snapshot reconciliation complete.
- Unit/dimension ambiguity, duplicate source identity, malformed price, unknown enum, or impossible conversion is quarantined. No heuristic matching is permitted.
- A retry may resume from the last durably committed page cursor. Page import and cursor advancement MUST be atomic at the receiver.

## 7. Security and authorization

- Dedicated partner credentials MUST be used; local user bearer tokens MUST NOT be reused.
- Required scopes: \`catalog:read\` and \`price:read\`.
- Each credential is bound to exactly one verified source installation and one consumer integration.
- Credentials are stored as hashes at the verifier; rotation and revocation are required. Secrets MUST NOT appear in URLs, logs, traces, snapshots, or error bodies.
- TLS is mandatory at the deployment boundary. Request/response size, page size, concurrency, and rate limits are enforced.
- Every request is checked for authentication, scope, installation binding, and integration status.
- Cross-installation resource lookups MUST fail closed without revealing whether another installation's snapshot exists.
- Only allowlisted fields in this contract may be returned.

## 8. Error contract

Errors use RFC 9457 Problem Details with stable extension fields:

- \`code\`: machine-readable stable code
- \`trace_id\`: opaque support correlation identifier
- \`retryable\`: boolean
- \`invalid_params\`: optional array of \`{name, reason}\`; never contains secret values

Minimum status/code mapping:

| HTTP | Code | Consumer behavior |
|---:|---|---|
| 400 | \`invalid_request\` | Correct request; do not retry unchanged |
| 401 | \`unauthenticated\` | Re-authenticate/rotate token; do not loop |
| 403 | \`insufficient_scope\` | Stop; require explicit re-consent/scope grant |
| 404 | \`resource_not_found\` | Treat as absent without cross-installation disclosure |
| 409 | \`idempotency_conflict\` | Stop and investigate key/body mismatch |
| 410 | \`snapshot_expired\` | Start a new snapshot; never mutate cursor |
| 413 | \`request_too_large\` | Reduce request/page size |
| 422 | \`snapshot_limit_exceeded\` | Narrow the export in a future contract or request operator action |
| 429 | \`rate_limited\` | Retry only after \`Retry-After\`, with jitter |
| 500 | \`internal_error\` | Retry only when \`retryable=true\`, bounded |
| 503 | \`temporarily_unavailable\` | Retry after \`Retry-After\`, with bounded exponential backoff |

A wrong-installation snapshot ID is reported as 404. A valid identity with insufficient scope is 403. The API MUST NOT return stack traces, SQL, filesystem paths, secrets, or cross-tenant existence details.

## 9. Audit requirements

Producer audit events:
- \`catalog_snapshot_created\`
- \`catalog_snapshot_page_served\`
- \`catalog_snapshot_expired\`
- \`catalog_snapshot_rejected\`

Consumer audit events:
- \`catalog_snapshot_import_started\`
- \`catalog_snapshot_page_committed\`
- \`catalog_snapshot_item_quarantined\`
- \`catalog_snapshot_import_completed\`
- \`catalog_snapshot_import_failed\`

Audit records include actor/integration ID, source installation ID, snapshot ID, contract version, timestamp, outcome, counts, and trace/correlation ID. They MUST NOT include credentials, cursor values, full request authorization headers, or excluded business data. Audit retention and operator access are defined by each product's security policy.

## 10. Acceptance criteria

1. A snapshot is materialized from one consistent source read and remains immutable across pages.
2. Deterministic ordering and cursor replay return no duplicate or skipped items.
3. Concurrent source updates after materialization do not change the snapshot pages.
4. Same idempotency key/body returns the same snapshot; same key/different body returns 409.
5. Cursor tampering, cross-installation use, scope mismatch, and expiry fail closed.
6. Replaying a page or snapshot produces no duplicate mapping or price proposal.
7. SKU/name changes preserve identity mapping.
8. Explicit inactive tombstones are distinct from missing pages/items.
9. Full reconciliation cannot complete before all pages validate and the terminal cursor is null.
10. Invalid unit/dimension, duplicate identity, unknown enum, and malformed prices are quarantined.
11. Khabavar editorial content is never overwritten by the import.
12. Unpriced items never create publishable price proposals.
13. Rial amounts round-trip exactly as canonical decimal integer strings; floating-point and Toman conversion are absent. Values outside signed 64-bit range are rejected.
14. Cost, margin, supplier, customer, accounting, and financial-document fields are absent.
15. Snapshot operations have no stock, order, reservation, accounting, or publication side effects.
16. Audit records are complete and contain no secrets/cursor tokens.
17. Installation ID is canonical, immutable, and verified before any runtime integration is enabled.

## 11. Explicit non-goals and later gates

No stock/availability guarantee, reservation, order ingestion, marketplace publishing, campaign notification, Yadavar event, customer data transfer, payment, SMS, cloud dependency, or production activation is part of I-1.

- I-1.1: contract, schema, OpenAPI, error, cursor, tombstone, and audit design — this document set.
- I-1.2: Khabavar mapping/staging model and migration proposal.
- I-1.3: partner credential, scopes, rotation, revocation, and audit design.
- I-1.4: contract-test and failure/replay matrix.
- I-1.5: implementation in product repositories, only through separately owner-approved PRs.

## 12. Evidence and implementation status

This document set defines intended behavior only. It does not prove that either product currently exposes these endpoints, stores snapshots, issues partner credentials, or passes the acceptance tests. The Installation ID ADR was accepted with clarifications on 2026-12-23, but Baaravar implementation and its tests remain a hard prerequisite for runtime use of \`source_instance_id\`.

The v0.1 contract remains available as the initial decision record. This v0.2 set is a conditional I-1.1 design candidate. It must not be treated as the selected journey or an approved implementation contract unless A is explicitly selected and the applicable product/design gates are approved.

## 13. Revision history

- 2026-12-23 — Initial v0.2 design candidate (supersedes v0.1 for design detail).
- 2026-12-24 — Validation-gap corrections with no design change: enforce the §2 UTC-`Z` timestamp requirement in the JSON Schema, enforce the §4.3 24-hour minimum snapshot lifetime as a semantic check in the CI validator, and align the §4.4 `Idempotency-Key` charset wording with the OpenAPI pattern (0x21–0x7E).
- 2026-12-24 — Schema tightened to match §2/§5 (owner decision D4): `snapshot_id` restricted to non-space printable ASCII, `sku` must be null rather than empty, and `valid_until` before `valid_from` is rejected by the validator; schema `$id` moved to the stable URN `urn:keyavar:schema:catalog-price-snapshot-page:v1` (owner decision D5).
