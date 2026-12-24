# Catalog & Price Snapshot Contract — v0.1

| Field | Value |
|---|---|
| Status | Superseded by v0.2 for design detail; retained as the initial decision record (not implemented) |
| Date | 2026-12-23 |
| Scope | Baaravar → Khabavar catalog and price proposal projection |
| Audit evidence | [Baaravar I-1.0 currency/unit/identity audit](../audits/BAARAVAR_I-1.0_CURRENCY_UNIT_INSTALLATION_AUDIT.md) |

## 1. Candidate scope — conditional on Discovery decision A

A **read-only, opt-in catalog and price snapshot** is the proposed minimum proof boundary only if the owner selects candidate A (Baaravar → Khabavar) after customer and operational discovery. No first commercial journey has been selected yet. This document does not prioritize A over B, C or D, and it does not authorize implementation. If A is selected, this candidate proof does not create orders, reserve stock, deduct inventory, or write financial documents.

The integration uses versioned HTTP contracts and dedicated partner credentials. Neither product may read the other product's database. Existing local APIs are not automatically partner APIs.

## 2. Source-code evidence

### Baaravar

- Local API routes include product list/detail, product-unit list and local price mutation. They are not a scoped partner API.
- `internal/core/money.Money` is int64 stored in **RIAL**. `New` accepts rial; `FromToman` multiplies by 10; `ToToman` divides by 10.
- Migration 0001 seeds `general.currency=RIAL`.
- Product prices are INTEGER amounts. Product unit conversion uses positive integer numerator/denominator fractions.
- No stable installation ID was found in the inspected migrations, settings seed, shop profile migration or ID utility.
- Negative stock is permitted by the product requirements; stock snapshots cannot be treated as reservations.

### Khabavar

- Catalog has products and sellable variants; variant SKU is unique.
- Pricing exposes a live storefront price only when an approved price record is valid in its time window. Currency is IRR (rial).
- Inventory has internal reservation service methods and admin routes. Those routes are not a partner API.
- Worker Outbox/Dispatcher exists; a Baaravar catalog consumer or partner webhook was not found in inspected registrations.
- Public storefront product/price reads are presentation APIs, not a stable partner snapshot contract.

These are source-code observations, not runtime test results. Full evidence and blob SHAs are recorded in the linked audit.

## 3. Ownership and mapping

| Data | Source of truth | Target projection |
|---|---|---|
| Product identity, SKU, base unit | Baaravar | Khabavar external mapping |
| Sellable unit / variant identity | Baaravar `product_units` row | Khabavar product variant mapping |
| Product title and public content | Khabavar | Never overwritten by snapshot |
| Sale price amount | Baaravar, integer rial | Khabavar price proposal/staging |
| Approved storefront price | Khabavar approval workflow | Khabavar remains authoritative for publication |
| Physical stock | Baaravar | Not part of I-1 publication guarantee |

Mapping identity must include `source_system`, `source_instance_id`, `source_product_id`, and `source_product_unit_id`. SKU, unit name, and generic unit ID are mutable or insufficient as sole identity keys. Khabavar product and variant IDs remain local IDs.

For non-base units, include `factor_numerator` and `factor_denominator` relative to the product base unit. A unit/dimension mapping must be validated; matching labels do not prove equivalent units.

## 4. Proposed snapshot envelope

Every response is versioned and carries:
- `contract_version`: `1.0`
- `snapshot_id`: unique ID for this export
- `source_system`: `baaravar`
- `source_instance_id`: immutable persisted installation identifier (**blocked until implemented and verified**)
- `generated_at`: UTC RFC3339 timestamp
- `items`: array of product/unit records
- `next_cursor`: opaque continuation token or null

Each item carries:
- `source_product_id`, `source_product_unit_id`, `source_unit_id`
- `sku`, `product_name`, `unit_name`
- `is_active`
- `factor_numerator`, `factor_denominator`
- `amount_rial`: non-negative integer in rial; no Toman conversion
- `currency`: fixed `IRR` for this Baaravar source contract
- `price_valid_from` where available
- `source_updated_at` where available

Do not call the amount field `amount_minor`: Rial is the base unit, not a decimal minor-unit amount. Do not export purchase cost, margin, supplier/contact details, accounting identifiers, customer data, or financial documents.

## 5. Consistency and replay rules

1. Export is read-only and must not mutate either product.
2. Pagination uses a stable cursor; offset-only pagination is not acceptable for a changing catalog.
3. Replaying the same snapshot/item updates the same mapping, not duplicate products or variants.
4. A missing item in a partial page is not a deletion. Deactivation requires an explicit tombstone or completed full-snapshot reconciliation.
5. Receiver records snapshot ID, source item IDs, source timestamps, and import result for audit/reconciliation.
6. If unit/dimension conversion, duplicate mapping, price or product identity is ambiguous, quarantine the item; never guess.
7. Khabavar content fields are preserved. Imports may populate only explicitly mapped source-owned fields.
8. No event/webhook delivery is assumed in v0.1. A future push mechanism requires authenticated, retryable, idempotent event contract.

## 6. Availability is explicitly out of scope

A catalog/price snapshot is not a stock guarantee. Baaravar permits negative stock and no partner reservation primitive has been verified. Therefore:
- do not expose snapshot stock as `available_to_sell`;
- do not accept or confirm online orders against this snapshot;
- do not derive reservation from a stock read;
- mark stock availability as unknown/not-integrated until a separate reservation contract is implemented and concurrency-tested.

## 7. Security requirements before implementation

- Introduce dedicated partner integration credentials; do not reuse the local bearer token.
- Scope access to read-only catalog/price data and one installation.
- Store only a hash of revocable credentials; support rotation and immediate revoke.
- Enforce TLS at deployment boundary, request size limits, rate limits, audit records, and installation isolation.
- Return only allowlisted fields. No generic database query or arbitrary field selection.
- Never put credentials in query strings or logs.

## 8. Acceptance tests for I-1

- Same snapshot replay produces no duplicate mapping.
- Cursor pagination over concurrent catalog updates has deterministic reconciliation behavior.
- Product/unit rename and SKU change preserve identity mapping.
- Deactivation/tombstone is distinguished from an item missing in a partial page.
- Invalid unit/dimension and duplicate mapping are quarantined.
- Khabavar editorial content is not overwritten.
- Unauthorized, revoked, wrong-scope, and wrong-installation requests fail closed.
- Sensitive cost/accounting/customer fields are absent from every response.
- Snapshot reads do not write stock, accounting, or commerce records.
- Rial amount round-trips exactly without Toman conversion.

## 9. Explicit non-goals

No stock reservation, order ingestion, marketplace publishing, campaign notification, customer data transfer, payment, SMS, cloud dependency, or production activation is included.

## 10. Blocking decisions

Money and unit semantics are resolved by source-code evidence: integer rial and exact rational product-unit conversion. The startup/database and backup/restore source trace is complete, and the installation-ID lifecycle is now **Accepted with clarifications** (owner decision 2026-12-23, [Review Gate §4.1](../architecture/BAARAVAR_INSTALLATION_ID_ADR_REVIEW_GATE_v0.1.md)). The reference design for identity migration/bootstrap/settings-guard/restore-clone-rekey/credential-lifecycle is the [Implementation Spec v0.1](../architecture/BAARAVAR_INSTALLATION_ID_IMPLEMENTATION_SPEC_v0.1.md). The `source_instance_id` envelope field stays **blocked until the identity is implemented and verified in Baaravar**; contract work on schema/envelope/cursor/tombstone/error semantics (I-1.1) may proceed in Keyavar. Baaravar code changes still require owner-approved PRs (I-1.5).
