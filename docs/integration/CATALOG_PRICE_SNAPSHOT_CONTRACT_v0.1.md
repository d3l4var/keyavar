# Catalog & Price Snapshot Contract — v0.1

| Field | Value |
|---|---|
| Status | Proposed read-only contract; not implemented |
| Date | 2026-12-23 |
| Scope | Baaravar → Khabavar catalog and approved/base price projection |
| Related | Khabavar R-20, Baaravar COMMERCE_REFERENCE_INTEGRATION_TEST_PLAN, Keyavar Reference Commerce Validation |

## 1. Decision

The first executable integration milestone is a **read-only, opt-in catalog and price snapshot**. It does not create orders, reserve stock, deduct inventory, or write financial documents.

The integration must use versioned HTTP contracts and explicit credentials. Neither product may read the other product's database. Existing internal APIs are not automatically partner APIs.

## 2. Evidence from current main branches

### Baaravar

- The local API mounts GET /api/products, GET /api/products/{id}/detail, GET /api/products/{id}/units, and POST /api/products/{id}/prices.
- The API applies its existing bearer-token gate to /api/*; the current route surface is a local application API, not a scoped partner API.
- Product service exposes SKU/name/base unit, active product units, and current sale price. Price history is held in product_prices.
- Inventory records stock movements and updates rebuildable stock_balances. Negative inventory is an explicitly permitted local business state.
- No partner identity, organization-scoped integration credential, catalog export cursor, reservation endpoint, or public stock snapshot contract was verified in the inspected route surface.

### Khabavar

- Catalog has products and sellable variants; variant SKU is unique. Product publication has data-quality gates.
- Pricing exposes a live storefront price only when an approved price record is valid in its time window. Currency is IRR (rial).
- Inventory has internal reservation service methods and admin routes. Those routes are not a partner API and do not establish a Baaravar integration.
- The worker has a transactional outbox dispatcher, but the inspected registrations are commerce/fulfillment notification events; no Baaravar catalog consumer or partner webhook was found.
- Public storefront product and price reads are presentation APIs, not a stable partner snapshot contract.

These are source-code observations, not runtime test results.

## 3. Ownership and mapping

| Data | Source of truth | Target projection |
|---|---|---|
| Product identity, SKU, base unit | Baaravar | Khabavar external mapping |
| Sellable unit / variant identity | Baaravar product_units | Khabavar product_variants |
| Product title and public content | Khabavar | Never overwritten by snapshot |
| Base sale price | Baaravar, subject to explicit currency/unit agreement | Khabavar price proposal/import staging |
| Approved storefront price | Khabavar pricing approval workflow | Khabavar remains authoritative for publication |
| Physical stock | Baaravar | Not part of I-1 publication guarantee |

Mapping must use a stable pair (source_system, source_product_id, source_unit_id); SKU is a business attribute, not the sole immutable key. Khabavar product and variant IDs remain local IDs.

## 4. Proposed snapshot envelope

Every response is versioned and carries:
- contract_version: 1.0
- snapshot_id: unique ID for this export
- source_system: baaravar
- source_instance_id: stable installation identifier
- generated_at: UTC RFC3339 timestamp
- items: array of product/unit records
- next_cursor: opaque continuation token or null

Each item carries:
- source_product_id, source_unit_id
- sku, product_name, unit_name
- is_active
- sale_price_amount
- currency and price_unit (required; unresolved until Baaravar's persisted currency semantics are confirmed)
- price_valid_from where available
- source_updated_at where available

Do not export purchase cost, margin, supplier/contact details, accounting identifiers, customer data, or financial documents.

## 5. Consistency and replay rules

1. Export is read-only and must not mutate either product.
2. Pagination uses a stable cursor; offset-only pagination is not acceptable for a changing catalog.
3. Replaying the same snapshot/item must update the same mapping, not create duplicate products or variants.
4. A missing item in a partial page is not a deletion. Deactivation requires an explicit tombstone or a completed full-snapshot reconciliation.
5. The receiver records snapshot_id, item source IDs, source timestamps, and import result for audit/reconciliation.
6. If currency, unit conversion, duplicate SKU mapping, or product identity is ambiguous, quarantine the item; never guess.
7. Khabavar content fields are preserved. Imports may populate only explicitly mapped source-owned fields.
8. No event/webhook delivery is assumed in v0.1. A future push mechanism requires an authenticated, retryable, idempotent event contract.

## 6. Availability is explicitly out of scope

A catalog/price snapshot is not a stock guarantee. Baaravar currently permits negative stock and the inspected inventory service has no reservation primitive. Therefore:
- do not expose snapshot stock as available_to_sell;
- do not accept or confirm online orders against this snapshot;
- do not derive reservation from a stock read;
- mark stock availability as unknown/not-integrated until a separate reservation contract is implemented and concurrency-tested.

## 7. Security requirements before implementation

- Introduce a dedicated partner integration credential, not reuse the local bearer token.
- Scope access to read-only catalog/price data and one installation/organization.
- Store only a hash of revocable credentials; support rotation and immediate revoke.
- Enforce TLS at the deployment boundary, request size limits, rate limits, audit records, and tenant/installation isolation.
- Return only allowlisted fields. No generic database query or arbitrary field selection.
- Do not put credentials in query strings or logs.

## 8. Acceptance tests for I-1

- Same snapshot replay produces no duplicate mapping.
- Cursor pagination over concurrent catalog updates has deterministic reconciliation behavior.
- Product/unit rename and SKU change preserve identity mapping.
- Deactivation/tombstone is distinguished from an item missing in a partial page.
- Invalid currency/unit and duplicate mapping are quarantined.
- Khabavar editorial content is not overwritten.
- Unauthorized, revoked, wrong-scope, and wrong-installation requests fail closed.
- Sensitive cost/accounting/customer fields are absent from every response.
- Snapshot reads do not write stock, accounting, or commerce records.

## 9. Explicit non-goals

No stock reservation, order ingestion, marketplace publishing, campaign notification, customer data transfer, payment, SMS, cloud dependency, or production activation is included.

## 10. Blocking decisions

Before implementation, confirm Baaravar's persisted monetary unit/currency semantics and stable installation ID strategy. Then define the exact OpenAPI schema and implement the partner read endpoint plus contract tests on a dedicated branch.