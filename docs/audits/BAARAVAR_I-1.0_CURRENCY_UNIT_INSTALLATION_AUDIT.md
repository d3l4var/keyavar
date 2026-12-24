# I-1.0 Baaravar Currency, Unit & Installation Identity Audit

| Field | Value |
|---|---|
| Document ID | KEY-AUDIT-BAARAVAR-I1-001 |
| Audit date | 2026-12-23 |
| Repository | `d3l4var/baaravar` |
| Audited ref | `main` |
| Audited main SHA | `1166fce1f4f629b31b0ef7b090157e87477c8ae9` |
| Scope | persisted money semantics, product unit conversion, installation identity |
| Method | source inspection only; no local database or runtime test was executed. T-0 identifier search (2026-12-24) ran read-only on a local checkout of `main@1166fce1` verified against the live branch head. |

## Executive result

| Question | Finding | Confidence |
|---|---|---|
| Monetary currency | RIAL | High |
| Monetary storage scale | Integer rial, no decimal minor-unit scale | High |
| Display conversion | Toman = rial / 10; Toman input × 10 | High |
| Product unit conversion | Exact positive rational numerator/denominator relative to base unit | High |
| Stable installation ID | Not found anywhere in the tracked tree at `main@1166fce1` (T-0 full-repo search completed 2026-12-24; §3.1) | High |
| Store profile as installation identity | Not valid; shop name/contact/address are editable business profile fields | High |

## Evidence

### 1. Money representation

**File:** `internal/core/money/money.go`  
**Blob SHA:** `cdde5cd624eff3907f93da181845dc65ca29f776`

- Package comment explicitly states that amounts are stored as INTEGER in rial.
- `type Money int64` is the domain type.
- `New(rial int64)` accepts rial.
- `FromToman(toman int64)` multiplies by 10.
- `ToToman()` divides by 10.
- `Rial()` returns the stored integer.
- Float is explicitly prohibited by the package comment and ADR-006.

**File:** `migrations/0001_settings_units_fiscal_periods.sql`  
**Blob SHA:** `92f791a97d2ad8dd0fe2048e8c12b6ef59208c84`

- System setting `general.currency` is seeded as `RIAL`.
- This corroborates the domain package and confirms the persisted base currency configuration.

**File:** `internal/core/money/money_test.go`  
**Blob SHA:** `84fee695bcef9aa2c363470b3fe228bc7d299ce6`

- Tests verify Toman input is multiplied by ten and Rial output is divided by ten.
- Overflow and exact integer arithmetic are tested.

**Conclusion:** Baaravar's product sale-price amount can be exported as integer IRR (rial) only. Do not divide or multiply by 10 when importing into Khabavar, whose pricing contract also uses IRR. Toman is a display/input conversion, not the storage unit.

### 2. Product unit conversion

**File:** `migrations/0003_products_categories_barcodes.sql`  
**Blob SHA:** `860faa28069d2688a7339115460aa10f9eea31d8`

- `product_units.factor_numerator` and `factor_denominator` are INTEGER and constrained to be positive.
- `product_units` has a unique pair `(product_id, unit_id)`.
- Each row identifies the sellable unit belonging to a product.

**File:** `internal/products/service.go`  
**Blob SHA:** `47840f37f4ee2664910727a53b453b8a62cc356d`

- Package comment defines all non-base units as an exact numerator/denominator fraction.
- Base unit is inserted with factor 1/1.
- `AddUnit` rejects non-positive numerator or denominator.
- Unit listing exposes product-unit row ID, unit ID/name, numerator, denominator and unit-specific sale price.

**File:** `migrations/0001_settings_units_fiscal_periods.sql`  
**Blob SHA:** `92f791a97d2ad8dd0fe2048e8c12b6ef59208c84`

- Generic unit table has `unit_type` and `scale`; seeded examples include piece scale 1, kilogram scale 1000, gram scale 1 and liter scale 1000.

**Conclusion (source-level design finding):** The integration identity must include the Baaravar `product_units.id` row, not just `unit_id`, SKU or unit label. The fraction expresses the relationship to the product base unit. Any future Khabavar import must preserve this as source metadata and require an explicit conversion/mapping rule; equal unit names must not be assumed to imply equal dimensions or quantities. This is not an approved journey or implementation authorization.

### 3. Installation identity

**Files inspected:**
- `migrations/0001_settings_units_fiscal_periods.sql` — `settings` schema; no installation ID seed.
- `migrations/0026_shop_profile_settings.sql` — shop name, phone and address only.
- `internal/core/ids/ids.go` — random UUIDv4 with optional entity prefix.
- `internal/testsupport/db.go` — test database creation and random entity IDs.

Blob SHAs:
- migration 0001: `92f791a97d2ad8dd0fe2048e8c12b6ef59208c84`
- migration 0026: `b124f5aad64f8f1d1ed85b4b809447537e28c0aa`
- ids utility: `8ff1359ae12703ab846862aadb007873e71f848e`
- test DB helper: `4522c770f278056e77624320e98f1b443c190f4f`

No stable application-installation identity was identified in these inspected sources. The UUID utility creates IDs for entities but does not itself persist a singleton installation identity. Shop name/phone/address are mutable profile data and must not be used as identity.

### 3.1 T-0 definitive full-repository identifier search — completed 2026-12-24

**Method:** read-only `git grep -I -i -l -E` over every tracked file of `main@1166fce1f4f629b31b0ef7b090157e87477c8ae9` (225 tracked files), excluding the untracked local directories `dist/`, `data/`, `backups/`. Live `main` was confirmed at the same SHA on 2026-12-24, so the audited revision has not drifted. `main` has not moved since the 2026-12-23 inspection.

**Terms searched:** `installation`, `install_id`, `installation_id`, `device_id`, `machine_id`, `fingerprint`, `hostid`, `instance_id`, `node_id`, `os.Hostname`, `hostname`, `serial`, `activation`, `license`, `شناسهٔ نصب`, `شناسه نصب`, `شناسه دستگاه`, `اثر انگشت`.

**Result on `main@1166fce1`:** zero matching files for every installation/device/host identifier term. What did match was unrelated and is recorded here so it is not re-discovered as identity evidence later:
- `serial` only matches `TestEmptyListsSerializeAsArrays` (JSON serialization test).
- `activation` only matches account deactivation/reactivation tests in `tests/review/consistency36_test.go`.
- `license` only matches `LICENSE`, README, project docs and `frontend/package-lock.json`.
- `hostname` / `os.Hostname` / Persian "installation identity" phrases: zero matches.

**Other inspected revisions (for completeness, not audit targets):**
- Draft PR #5 branch `fix/p0-financial-integrity` @ `1df055ef6f`: the only `fingerprint` hits are the frontend request-payload fingerprint used for idempotency keys (`frontend/src/api.ts`, `docs/05-management/BARAVAR_P0_EXECUTION_PLAN.md`); no device or installation identity.
- Draft PR #6 branch `docs/optional-ecosystem-integrations` @ `1d6807deb5`: `installation_id` appears once, in the planned field list of `docs/02-architecture/COMMERCE_REFERENCE_INTEGRATION_TEST_PLAN.md`; no implementation.

**Additional verified source facts (same SHA):**
- `ids.New("")` returns the plain lowercase dashed UUIDv4 (`crypto/rand`, version nibble `4`, variant `8/9/a/b`), with no prefix; `ids.New(prefix)` only prepends `prefix-`.
- `settings` schema and its 6 seeded rows in migration `0001` (currency, calendar, language, backup auto/interval/max) match the specification; `settings` service comment confirms `is_system=1` rows cannot be deleted but their value can be changed — consistent with the ADR review-gate note that `is_system` is metadata, not enforcement.
- Backup uses `VACUUM INTO` (`internal/backup/service.go`); restore replaces the DB file via `os.Rename` from a temporary path.
- `main@1166fce1` has 44 migrations (`0001`–`0044`). The unmerged Draft PR #5 branch already carries `0045`–`0060` (16 new migrations) at `1df055ef6f`; the installation-identity migration number MUST be re-checked at implementation time (0045 or later depending on merge order).

**Conclusion (T-0 closed):** at `main@1166fce1` Baaravar persists no installation identity anywhere in the tracked source, migrations or configuration. The residual Medium-confidence gap from the initial audit is closed. The finding does not change the accepted ADR/spec and proves no identity exists yet; the I-1.5 implementation gate remains required.

**Historical conclusion at initial audit:** installation identity was an implementation gap. The subsequent read-only lifecycle review and owner decision superseded the proposal stage; the current accepted design and implementation requirements are recorded in the ADR and Implementation Spec linked below. The following bullets record the original design requirements, not proof of implementation:
- a random immutable `installation_id` created once per new database;
- a separate `store_id` only if a future installation may manage multiple stores;
- explicit backup/restore/clone semantics (restoring the same logical installation should preserve identity; creating a copied independent store must have an explicit re-key workflow);
- no fingerprint derived from hostname, MAC, user name, path or other unstable/personal device identifiers.

## Contract impact

The initial audit recommended that a future Catalog/Price Snapshot candidate state:
- `currency = IRR` and `amount_minor = integer rial` (the field name should avoid implying a decimal minor unit; use `amount_rial`).
- No Toman conversion in the integration payload.
- Unit mapping key includes source product ID and source product-unit row ID.
- Include rational conversion fields `factor_numerator` and `factor_denominator`; require dimension/unit mapping validation before accepting a non-base unit.
- `source_instance_id` is a required future field but is **blocked pending a persisted installation ID**.

## Risks and follow-up

1. Do not reuse the shop profile name or mutable contact fields as source instance identity.
2. Do not publish an item if currency/unit metadata is missing or inconsistent.
3. No stock quantity or availability guarantee is part of I-1.
4. This audit does not prove the actual live database has the expected seed/settings; it proves the current main source and migration definitions.
5. **Historical next action — superseded:** inspect app bootstrap and data lifecycle, backup/restore tests, settings seeding and desktop installation path, then propose an installation-ID ADR before implementation. This source-level inspection and ADR proposal/review have since been documented. The definitive full-repository identifier search T-0 was completed on 2026-12-24 (§3.1). Remaining pre-implementation work is the independent I-1.5 implementation gate; no runtime lifecycle test is claimed.

## Updated status and next action (2026-12-23)

The startup/database and backup/restore lifecycle trace is complete at source-inspection level. The proposed lifecycle ADR is recorded in [BAARAVAR_INSTALLATION_ID_LIFECYCLE_ADR_PROPOSAL_v0.1.md](../architecture/BAARAVAR_INSTALLATION_ID_LIFECYCLE_ADR_PROPOSAL_v0.1.md), and its owner decision requirements are summarized in [BAARAVAR_INSTALLATION_ID_ADR_REVIEW_GATE_v0.1.md](../architecture/BAARAVAR_INSTALLATION_ID_ADR_REVIEW_GATE_v0.1.md).

**Current status:** The owner selected Option 1 (Approve with clarifications) on 2026-12-23; the lifecycle ADR is **Accepted with clarifications** for documentation/design purposes. The implementation specification is the reference for future planning, but Baaravar code changes remain blocked until the separate I-1.5 implementation gate and owner-approved PR. The full-repository identifier search (T-0) was completed on 2026-12-24 (§3.1): no installation identity exists at `main@1166fce1`. Source inspection is not runtime verification; lifecycle behavior still requires implementation and tests.
