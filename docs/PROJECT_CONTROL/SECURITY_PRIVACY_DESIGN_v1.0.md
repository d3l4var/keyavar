# Keyavar — Security & Privacy Design v0.1 (scope-conditional draft)

| Field | Value |
|---|---|
| Document ID | KEY-SEC-001 |
| Version | 1.0 |
| Status | **Approved for journey A** — 2026-12-24; candidate C controls are not in the first release and are retained for future use |
| Date | 2026-12-24 |
| Scope | Threat model, trust boundaries, authentication/authorization, secrets, privacy/consent and audit for the first commercial proof |
| Implementation authority | None |

This addendum expands SAD §8 (`SOFTWARE_ARCHITECTURE_DOCUMENT_v0.1.md`) and the requirements in KEY-REQ-001. It is a design document: it claims no implemented control. Where a control already exists in a product, it is cited with its repository fact; otherwise it is marked Proposed.

## 1. Assets and trust boundaries

| Asset | Owner | Sensitivity |
|---|---|---|
| Baaravar local database (products, prices, stock, accounting, financial documents) | Baaravar | High — financial and business data; customer/supplier data never leaves |
| Partner credentials / signing secrets | Producer (Baaravar/Khabavar) and consumer | High — compromise allows data export or forged events |
| Installation identity (`installation_id`) | Baaravar | Medium-high — stable source identifier, not a credential |
| Khabavar catalog, editorial content, price approvals, outbox | Khabavar | Medium-high — business content; only approved parts are public |
| Yadavar user calendar, tasks, notes, personal context | Yadavar | High — personal data; must never reach publishers |
| OAuth clients/tokens, service tokens, webhook signing keys | Yadavar | High |
| Keyavar repository | Keyavar | Low — documents and contracts only; still no secrets |

Trust boundaries: (1) operator machine ↔ network; (2) Baaravar ↔ Khabavar partner interface; (3) Khabavar ↔ external marketplace (if B); (4) Khabavar/Yadavar delivery interface (if C); (5) product servers ↔ their databases; (6) users ↔ Yadavar API. Each boundary crosses only through an authenticated, authorized, versioned contract.

## 2. Threat table (proposed controls)

| Threat | Affected boundary | Control (requirement) | Status |
|---|---|---|---|
| Stolen partner token used to export catalog | A | Dedicated revocable credential bound to one installation + integration; scope check per request; hashed at rest; rotation; audit | Proposed (contract §7); must be implemented |
| Local user token replayed against partner API | A | Partner credentials only; local user tokens rejected (FR-A-09) | Proposed |
| Cross-installation data access (IDOR) | A/B/C | 404 for wrong-installation resources; no existence disclosure (contract §8) | Proposed |
| Cursor tampering / replay to read other data | A | Integrity-protected opaque cursor bound to snapshot, installation, integration, scopes, contract version, page size, expiry (contract §4.2) | Proposed |
| Forged webhook event to Yadavar | C | HMAC-signed payloads with per-subscription secret; secret hashed at rest (Yadavar already hashes subscription secrets); replay/dedup by event identity | Partially exists (Yadavar webhook signing); cross-product use Proposed |
| SSRF via customer-provided URLs | B connectors, C sources | SSRF guard + IP allow-listing for outbound fetches | **Exists in Yadavar** (`discovery/connectors/ssrf-guard.ts`, `safe-fetch.ts`); reuse pattern |
| Secret leakage via logs/errors/generic settings APIs | all | Allow-listed response fields; error bodies without SQL/paths/secrets; installation identity excluded from generic settings responses; `service_tokens` store hashes only | Partially exists (Yadavar token tables hash); Proposed for Baaravar |
| Malicious/abusive publisher flooding users with events | C | Verified publisher only; rate limits per publisher; opt-in per user; per-subscription failure disable | Proposed (OD-15 policy) |
| Credential reuse after DB clone | A | Installation-ID re-key disables copied credentials and marks re-consent required (ADR §3.5) | Accepted design; not implemented |
| Secret committed to repository | all | Secret scanning gate in product CI; repo policy | Gate exists in Khabavar CI — currently failing; needs investigation before release claims |
| Marketplace account takeover / API misuse | B | Provider-issued credentials scoped to one seller account; no sharing; revocable | Proposed |
| Insecure plugin code executing in core | future | Out-of-process plugins with isolation and explicit permissions (D-7) | Out of scope for the first proof |

## 3. Authentication and authorization

- **Partner API (A):** opaque bearer credential (`partnerBearer`) issued per installation + consumer integration; scopes `catalog:read`, `price:read`; every request checks authentication, scope, installation binding and integration status (contract §7).
- **User-delegated third-party apps (C, future):** OAuth 2.0 authorization code with redirect-URI allow-listing and scopes (`tasks.*`, `calendar.*`, `notes.*`, `planning.*` — Yadavar precedent); PKCE/consent screens are a product decision to confirm in design.
- **Machine ingest (C):** per-source `service_tokens` with hashed value, scopes, allowed IPs, expiry and revocation (Yadavar precedent) for inbound event sources.
- **Instance admin/console access:** local operator only; remote admin surfaces out of scope for the first proof.
- **Auth failures:** 401 for missing/invalid/revoked credential; 403 for valid credential with insufficient scope; 404 for cross-installation resources; never disclose whether another installation's resource exists.

## 4. Secrets and credential lifecycle

1. Credentials are generated by the producer, shown once to the operator, stored as hashes; plaintext is never retrievable.
2. Rotation: issuing a new credential invalidates the old one after an overlap window (design decision per producer); revocation is immediate.
3. Webhook signing keys: per-subscription secret; receiver verifies HMAC; secret stored hashed by Yadavar today.
4. Re-key of an installation (clone/repair) disables copied partner credentials and requires re-consent (ADR).
5. Secrets never appear in URLs, logs, traces, snapshots, error bodies, audit records or repository content. Secret scanning is a required CI gate in every product repository.
6. Offline honesty: central revocation is queued until the next authenticated connection; local isolation completes offline (ADR §3.5).

## 5. Privacy and consent

| Rule | Applies | Note |
|---|---|---|
| Data minimization: only allow-listed fields cross a boundary; cost, margin, supplier/contact, customer, accounting identifiers never leave Baaravar | A | Contract §1, §10.14 |
| Purpose limitation: imported catalog data is used only for the storefront mapping/staging flow | A | FR-A-10 |
| Consent: Yadavar events/campaigns are delivered only to users who opted in / accepted the suggested event; decision recorded on the suggestion (`user_decision`) | C | FR-C-03; Yadavar `suggested_events.user_decision` exists |
| Revocation: a user can reject/save/remove a suggested event and disable a subscription; revocation affects new deliveries immediately | C | Existing Yadavar discovery + webhook disable behavior |
| No private content disclosure: publisher sees only delivery status, never calendar/task/note contents | C | FR-C-07 |
| Transparency: an event shows its source/publisher attribution in Yadavar | C | `events.source`, `event_origin=EXTERNAL` |
| Retention: audit records keep IDs and outcomes, not payload secrets or cursor tokens | all | Contract §9 |
| No customer/contact data in integration payloads | all | GR-08/FR-A-14 |

The legal/consent wording and retention periods are product-owner decisions recorded in OD-15 for C; they are not invented here.

## 6. Logging, audit and monitoring

- Structured logs with correlation/trace ID; no secrets, tokens, cursor values, full authorization headers or out-of-scope business data.
- Producer audit events (A): `catalog_snapshot_created`, `catalog_snapshot_page_served`, `catalog_snapshot_expired`, `catalog_snapshot_rejected`.
- Consumer audit events (A): `catalog_snapshot_import_started`, `catalog_snapshot_page_committed`, `catalog_snapshot_item_quarantined`, `catalog_snapshot_import_completed`, `catalog_snapshot_import_failed`.
- Yadavar emits `webhook.delivery_failed` and disables failing subscriptions; these feed operator alerts.
- Monitoring signals (draft): auth failure rate, 4xx/5xx by code, rate-limit hits, snapshot create/import failures, webhook delivery failure rate, quarantine counts.

## 7. Security acceptance checklist (per implementation PR)

1. AuthZ tests: missing/expired/revoked credential, wrong scope, wrong installation, cross-installation ID.
2. Secret tests: response allow-list; log capture asserting the token/UUID value never appears.
3. Input tests: malformed IDs, oversized payloads, negative/overflow numbers, invalid timestamps, unexpected fields.
4. Outbound-fetch test where connectors exist: SSRF guard blocks private ranges.
5. Audit payload tests: required fields present; cursor/secret absent.
6. Secret-scanning CI gate green in the touched repository (currently failing in Khabavar — to be investigated before any release claim).


### 7.1 Journey A evidence evaluation — 2026-12-24

Status of the six checklist items for the journey-A implementation (baaravar `d4c8000`, khabavar `82112f6`/`31f63bf`/`90ab0b1`/`76c640a`), based only on executed tests and gates; gaps are listed, not waived.

| # | Item | Status | Evidence / gap |
|---|---|---|---|
| 1 | AuthZ tests: missing/expired/revoked credential, wrong scope, wrong installation, cross-installation ID | **Met** | Producer: `TestUnauthenticatedAndScope`, `TestCursorBindingAndTampering`, `TestIdentityFailClosed`, `TestCredentialLifecycle` (baaravar `internal/partner`). Consumer/operator surface: 401 without staff token, permission-mapped admin routes, live revoked-credential drill → `502 partner_auth_failed` (KEY-DISC-003 §12 drill C), page-header rejection when `source_instance_id` changes within a snapshot (unit test) |
| 2 | Secret tests: response allow-list; log capture asserting the token/UUID value never appears | **Met** | Producer: response allow-list in `TestSnapshotCreateHappyPathAndPagination` + log-capture `TestPartnerLogsNeverContainTokenOrCursor` (baaravar main `3569c25`): the mounted `/partner/v1` handler is driven through `api.Server`, log output captured, asserts request logger ran, logs carry path only, and never the bearer token, Authorization header, cursor or query string. Consumer: audit payload leak assertion (`TestPG_ImportAuditRowsPersist`, no cursor/`pcred_` in `partner.import.*` rows) + `TestPartnerClientErrorsNeverLeakTokenOrCursor` (khabavar main `6cf7f29`): `HTTPPartner` error strings and captured slog output never contain token/cursor |
| 3 | Input tests: malformed IDs, oversized payloads, negative/overflow numbers, invalid timestamps, unexpected fields | **Met** | Producer: `TestRequestValidation`, `TestSnapshotLimitExceeded`, `TestRateLimit` (413/400/429). Consumer: `TestValidateItemQuarantinesInvalid` (leading zeros, int64 overflow, negative, non-UTC timestamps, unknown enums, oversized factors, null/empty fields), `TestValidatePageHeader` (model/paging/contract mismatches), `TestAdminMutationsRejectOversizedBody` (16 KiB cap → 413 `payload_too_large`), `TestPartnerPageIgnoresUnknownFields`; unknown JSON fields are ignored by the consumer decoder (lenient client) while the producer rejects unexpected fields per contract schema |
| 4 | Outbound-fetch test where connectors exist: SSRF guard blocks private ranges | **N/A for journey A** | No third-party connector in this proof; the only outbound call is the operator-configured Baaravar base URL (`KH_BAARAVAR_BASE_URL`), not user-controlled input; gosec G704 annotated with that rationale |
| 5 | Audit payload tests: required fields present; cursor/secret absent | **Met** | Producer: `TestAuditEventsCompleteAndClean` (event, actor/credential id, integration, installation, snapshot, contract version, outcome, trace id). Consumer: `TestPG_ImportAuditRowsPersist` (started/page_committed rows present with `entity_id` NULL + `snapshot_id`, exact counts, no cursor/credential in payloads) |
| 6 | Secret-scanning CI gate green in the touched repository | **Met** | baaravar `gitleaks` CLI job green on `d4c8000`; khabavar `security` job green on `82112f6`, `31f63bf`, `90ab0b1`, `76c640a`; keyavar documentation checks green. The earlier Khabavar red gate mentioned in §7 was resolved before journey-A code merged |

Remaining before any production claim: independent environment/operator sign-off (KEY-EXEC-001 §3.1 #6), owner acceptance (#8), independent security review sign-off (this table is a self-assessment against executed tests/gates).

## 8. Change log

- 2026-12-24 — Created v0.1 security/privacy design addendum; no journey selected; no control claimed as implemented beyond cited repository facts.
- 2026-12-24 — Approved v1.0 for journey A (OD-11/OD-12/OD-13 resolved): partner-credential, snapshot, allow-list and Baaravar/Khabavar controls normative; candidate C rows retained but not in the first release; file renamed from `SECURITY_PRIVACY_DESIGN_v0.1.md`.
- 2026-12-24 — Added §7.1 journey-A evaluation of the security acceptance checklist (1/3/5/6 met; 2 partially met — log-capture test missing; 4 N/A) with evidence pointers and explicit gaps.
- 2026-12-24 — §7.1 item 2 moved to Met after log-capture tests on both sides (baaravar `3569c25`, khabavar `6cf7f29`); remaining note now lists independent environment/operator sign-off, owner acceptance and independent security review only.
- 2026-12-24 — §7.1 item 3 adds `TestAdminMutationsRejectOversizedBody` (khabavar `2e33512`, PR #20).
