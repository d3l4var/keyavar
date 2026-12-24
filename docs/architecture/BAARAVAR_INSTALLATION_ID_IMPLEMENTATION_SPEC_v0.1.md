# Baaravar Installation Identity — Implementation Specification v0.1

| Field | Value |
|---|---|
| Document ID | KEY-SPEC-BAARAVAR-ID-001 |
| Version | 0.1 |
| Date | 2026-12-23 |
| Status | Accepted basis for implementation planning; Baaravar code changes remain gated on owner-approved PRs (I-1.5) |
| Decision basis | [ADR Proposal v0.1](BAARAVAR_INSTALLATION_ID_LIFECYCLE_ADR_PROPOSAL_v0.1.md) — **Accepted with clarifications** (owner decision 2026-12-23) |
| Normative clarifications | [ADR Review Gate v0.1](BAARAVAR_INSTALLATION_ID_ADR_REVIEW_GATE_v0.1.md), sections 3.1–3.6 |
| Audit evidence | [I-1.0 currency/unit/installation audit](../audits/BAARAVAR_I-1.0_CURRENCY_UNIT_INSTALLATION_AUDIT.md) |
| Owner decision | Option 1 «Approve with clarifications», 2026-12-23, recorded in [Review Gate §4.1](BAARAVAR_INSTALLATION_ID_ADR_REVIEW_GATE_v0.1.md) |

Normative keywords MUST / SHOULD / MAY follow RFC 2119.

## 1. Purpose

This document converts the accepted installation-identity ADR into a concrete, testable design for Baaravar (Go + SQLite, local-first, STRICT tables). It is the single reference for the implementation PRs and their acceptance tests. It authorizes no merge, no release and no partner-surface activation; those remain behind the I-1.5 owner gate.

## 2. Verified source facts

Inspected read-only on 2026-12-23 against `main@1166fce1f4f629b31b0ef7b090157e87477c8ae9` (identical to the ref audited in I-1.0 — no drift).

| Fact | Evidence (file @ blob SHA) |
|---|---|
| `settings` schema: `id TEXT PK`, `category` CHECK-limited (includes `general`), `key`, `value`, `value_type` CHECK ('text','int','bool','json'), `description`, `is_system INTEGER`, epoch-millisecond timestamps, `UNIQUE(category, key)`, table is STRICT | `migrations/0001_settings_units_fiscal_periods.sql` @ `92f791a97d2ad8dd0fe2048e8c12b6ef59208c84` |
| DB-level `UNIQUE(category, key)` already guarantees at most one `installation_id` row; no extra index needed | same as above |
| `ids.New(prefix)` produces a lowercase dashed UUIDv4 from `crypto/rand`; `ids.New("")` is a plain canonical UUIDv4 without prefix; identifiers are TEXT per ADR-006 / ARCHITECTURE §8.3 | `internal/core/ids/ids.go` @ `8ff1359ae12703ab846862aadb007873e71f848e` |
| 44 migrations exist (`0001`–`0044`, latest `0044_cash_adjustment_type.sql`); the unmerged Draft PR #5 branch (`fix/p0-financial-integrity` @ `1df055ef6f`) already carries `0045`–`0060` — the next sequential number MUST be re-checked at PR time (0045 or later) | `migrations/` directory listing @ `1166fce1…`, re-verified 2026-12-24 |
| Existing DB-level trigger precedent in this codebase | `migrations/0027_db_integrity_triggers.sql` (pattern reference) |
| Backup via SQLite `VACUUM INTO`; restore replaces the DB via temp file + atomic rename; startup runs migrations after connect | lifecycle trace recorded in Master Handoff Change Log (source-level, prior session) |

GitHub code-search was inconclusive at first-audit time; task T-0 (§12) was completed read-only on 2026-12-24 against `main@1166fce1…`: no `installation` / `install_id` / `installation_id` / `device_id` / `machine_id` / `fingerprint` / `hostid` / `instance_id` / `node_id` identifier exists in any of the 225 tracked files. Details and false-positive notes are recorded in the [I-1.0 audit §3.1](../audits/BAARAVAR_I-1.0_CURRENCY_UNIT_INSTALLATION_AUDIT.md). `dist/`, `data/` and `backups/` are untracked local directories and not part of the repository.

## 3. Canonical representation (Gate 3.1)

- The canonical installation identifier is a **plain UUIDv4** in lowercase dashed form: 36 characters, 8-4-4-4-12 hex groups, version nibble `4`, variant nibble in `[89ab]`.
- Validation regex: `^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$`.
- **No application prefix.** The superseded ADR wording about a "prefix/format policy" is satisfied by `ids.New("")`.
- Equality is exact string equality; no case folding, no parsing to binary.

## 4. Data model (migration `0045_installation_identity.sql`)

Indicative SQL; the implementer MUST confirm exact column names against `migrations/0001` before coding. The migration stays pure-schema and idempotent.

1. **Control table** (single-row, transactional re-key window):
~~~sql
CREATE TABLE IF NOT EXISTS installation_rekey_control (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    reason TEXT NOT NULL,
    created_at INTEGER NOT NULL
) STRICT;
~~~
2. **Local identity audit** (append-only; survives re-key):
~~~sql
CREATE TABLE IF NOT EXISTS installation_events (
    id TEXT PRIMARY KEY,
    event TEXT NOT NULL CHECK (event IN ('identity_created','identity_rekeyed')),
    old_id TEXT,
    new_id TEXT NOT NULL,
    reason TEXT NOT NULL,
    created_at INTEGER NOT NULL
) STRICT;
~~~
3. **Immutability guard triggers** (defense-in-depth; closes direct-SQL write paths):
~~~sql
CREATE TRIGGER IF NOT EXISTS trg_settings_installation_id_update_guard
BEFORE UPDATE ON settings
WHEN OLD.category = 'general' AND OLD.key = 'installation_id'
     AND (SELECT COUNT(*) FROM installation_rekey_control) = 0
BEGIN
    SELECT RAISE(ABORT, 'installation_id is immutable; use the re-key procedure');
END;

CREATE TRIGGER IF NOT EXISTS trg_settings_installation_id_delete_guard
BEFORE DELETE ON settings
WHEN OLD.category = 'general' AND OLD.key = 'installation_id'
     AND (SELECT COUNT(*) FROM installation_rekey_control) = 0
BEGIN
    SELECT RAISE(ABORT, 'installation_id is immutable; use the re-key procedure');
END;
~~~
   The re-key transaction (§7) inserts the control row first and removes it before COMMIT; the mutation window exists **only inside one atomic transaction**. A crash rolls back the control row together with any partial change — no ambiguous state.
4. **No identity INSERT inside the migration itself.** Bootstrap (§5) creates the identity, so a fresh database generates it exactly once.

## 5. Bootstrap (identity provider)

- Runs once per process start: **after successful migrations, before the HTTP listener and any partner surface**.
- MUST NOT touch the network, license servers or cloud services.
- Algorithm (single connection, `busy_timeout` per project convention):
  1. `BEGIN IMMEDIATE`.
  2. `SELECT value FROM settings WHERE category='general' AND key='installation_id'`.
  3. Exactly one row and canonical → verify only; `COMMIT`; log the outcome, never the value.
  4. No row → generate `ids.New("")`; `INSERT OR IGNORE INTO settings (id, category, key, value, value_type, description, is_system, created_at, updated_at) VALUES ('set-installation-id','general','installation_id',<uuid>,'text','شناسهٔ نصب',1,<ts>,<ts>)`; re-`SELECT`; the re-selected value is authoritative — concurrent starters converge onto one row via the existing `UNIQUE(category,key)`; write `installation_events('identity_created', …)`.
  5. Malformed value → **fail closed**: typed `identity_malformed` diagnostic; no silent regeneration; the only repair path is §7 with `reason = repair`.
  6. Any write/lock error → fail closed with `identity_unwritable`; the process continues core-local accounting (local-first rule) but must never expose a partner surface while identity is unresolved.
- Logs contain outcome and counters only; **never the value**.

## 6. Settings guard and exposure (Gate 3.2)

- Enumerated write paths — the implementation PR MUST include this checklist as a reviewed file: settings service, HTTP settings handlers, desktop UI settings pages, import/restore utilities, administrative CLI. Each path MUST route through the guarded settings service; direct SQL writes to `settings` outside bootstrap/re-key are prohibited and blocked by the §4 triggers.
- The guarded settings service MUST reject update/delete of any `is_system = 1` row (generic rule); the identity row MUST additionally be excluded from generic settings list/detail responses (never returned over public APIs).
- **Exception list (owner decision 2026-12-24, KEY-GOV-002 §3.3):** the guarded settings service allows update of these `is_system = 1` keys only: `ui/calendar`, `ui/language`, `backup/auto_enabled`, `backup/interval_hours`, `backup/max_versions`, `general/shop_name`, `general/shop_phone`, `general/shop_address`. Every other `is_system = 1` row — including `general/currency`, `general/installation_id` and any future system key — MUST be rejected by the guarded service until it is explicitly added to this list. Implemented in baaravar `internal/settings` (main `3326887`) with `guard_test.go` coverage.
- The value MAY be displayed only in the local admin/diagnostics view (same-machine operator verification of re-key/repair). It MUST NOT appear in network APIs outside the future dedicated partner scope, in logs, error messages, exports or customer-facing documents.

## 7. Restore vs clone: the re-key procedure (Gates 3.4, 3.5, 3.6)

- **Restore (same logical store):** no code change; the current temp-file + atomic-rename restore preserves the identity. Tests only (§10). Ordinary restore MUST NOT re-key.
- **Clone / repair:** explicit operator intent via an offline administrative CLI, e.g. `baaravar-admin rekey-installation --reason "<text>" --confirm-new-store` (a GUI wizard MAY come later). No network requirement.
- Command preconditions: refuse while the control row exists; refuse an empty reason; print old→new identity and require explicit confirmation of the independent-store/repair semantics.
- Atomic re-key transaction:
  1. `BEGIN IMMEDIATE`.
  2. Insert the control row (reason, timestamp).
  3. Generate `ids.New("")`; `UPDATE settings` (the trigger permits because the control row exists).
  4. **Credential isolation:** when partner credential storage exists, copied credentials MUST be locally disabled and marked `requires_reconsent`. Today's Baaravar has none in the inspected paths, so this step is a normative hook for I-1.3; secrets are never logged.
  5. Insert `installation_events('identity_rekeyed', old_id, new_id, reason, ts)`; **audit history survives re-key** (nothing is deleted).
  6. Delete the control row; `COMMIT`.
- A copied database that has not been re-keyed MUST fail closed for any future partner-integration enablement; the enablement check (I-1.3) MUST verify a canonical identity and no pending re-consent state.
- Offline honesty (Gate 3.5): local isolation completes without network; central revocation, if a future registry exists, is queued for the next authenticated connection. Do not claim immediate central revocation while offline.

## 8. Credential lifecycle (forward contract, Gate 3.5)

Normative for I-1.3; no credential implementation exists in the inspected paths today.
- Every future partner credential MUST be bound to exactly one `installation_id`.
- Credentials are stored as hashes only; rotation and immediate revoke are supported when online.
- Re-key locally disables copied credentials and marks the connection `requires_reconsent`; central revoke/rebind is queued.
- The future partner registry MUST support server-side revoke and rebind per installation.

## 9. Failure taxonomy

| Code | Trigger | Behavior |
|---|---|---|
| `identity_missing` | no row and the bootstrap write attempt failed | fail closed for partner surfaces; bootstrap retries on next start |
| `identity_malformed` | value fails the canonical regex | fail closed everywhere; repair only via §7 with `reason = repair` |
| `identity_unwritable` | DB write/lock failure | fail closed for partner surfaces; local core unaffected; diagnostics surfaced |
| `identity_duplicate` | more than one row | theoretical impossibility under `UNIQUE(category,key)`; kept as a defensive diagnostic; repair via §7 after admin dedup |

Each code maps to a local, actionable diagnostic naming the repair command. No automatic regeneration outside §5 step 4.

## 10. Acceptance tests

| # | ADR criterion | Test | Type |
|---|---|---|---|
| T1 | Two simultaneous first starts produce one stable ID | two service processes on the same fresh DB converge on the same canonical value; exactly one `identity_created` event | integration |
| T2 | Restart and migration preserve the ID | restart, re-run migrations; value unchanged; no new `identity_created` | integration |
| T3 | Backup and restore preserve the ID exactly | `VACUUM INTO` backup → project restore flow → value unchanged | integration |
| T4 | Clone changes the ID exactly once and audits it | copy DB file → `rekey-installation --reason … --confirm-new-store` → new canonical value, one `identity_rekeyed` event with old→new, control row absent afterwards | integration/CLI |
| T5 | Settings guard rejects ordinary mutations | service update/delete rejected; HTTP PATCH/DELETE rejected; direct SQL `UPDATE`/`DELETE` rejected by trigger; re-key path still succeeds | unit + integration |
| T6 | Missing/malformed identity fails closed, no silent regenerate | corrupt the value on a prepared DB → startup surfaces `identity_malformed`, partner export refuses, value unchanged after restart | integration |
| T7 | No network during bootstrap | identity service built with no network dependency; unit test asserts no transport use | unit |
| T8 | Identity never logged | capture bootstrap/re-key logs; assert the UUID value never appears | unit |
| T9 | Migration idempotence and guard window | migration runs twice; trigger blocks outside the window; inside the re-key transaction exactly one mutation succeeds | unit |

All tests run offline on temp databases via the existing test-support helper (`internal/testsupport`). Untested behavior MUST NOT be claimed as implemented (standing rule of this program).

## 11. Traceability

| ADR acceptance criterion | Spec | Tests |
|---|---|---|
| Concurrent first start → one stable ID | §5 | T1 |
| Restart/migration preserve | §5 | T2 |
| Backup/restore preserve | §7 | T3 |
| Clone → one change + credential revocation | §7, §8 | T4 |
| Settings UI/API cannot edit/delete | §6 | T5 |
| Fail-closed on missing/malformed/duplicate | §9 | T6 |
| No network/cloud for local identity | §5, §8 | T7 |

## 12. Implementation order (not authorized yet; each step lands as an owner-approved PR)

- **T-0 (pre-task, read-only, may run anytime) — COMPLETED 2026-12-24:** definitive full-repo search in `baaravar` for identity-bearing identifiers (`installation`, `install_id`, `installation_id`, `device_id`, `machine_id`, `fingerprint`, `hostid`, `instance_id`, `node_id`, hostname and Persian equivalents) over 225 tracked files at `main@1166fce1`; zero identity hits; findings + SHA recorded in [I-1.0 audit §3.1](../audits/BAARAVAR_I-1.0_CURRENCY_UNIT_INSTALLATION_AUDIT.md). Closes the residual Medium-confidence gap left by the incomplete GitHub search index.
- **PR-1:** migration `0045_installation_identity.sql` (number re-checked against the branch at PR time — see §2/§4) + bootstrap + guard + tests T1, T2, T5, T7, T8, T9.
- **PR-2:** re-key CLI + audit + tests T3, T4, T6.
- **PR-3:** partner-scope exposure hook + fail-closed checks (consumed by I-1.3 design).

Every PR carries the spec reference and its acceptance-test list; no `main` push and no merge without explicit owner approval.

## 13. Evidence limits

- All facts are source-level inspections; no runtime, concurrency, backup/restore or clone test has been executed yet.
- The backup/restore lifecycle trace originates from the prior session's source inspection recorded in the Master Handoff; it is not re-verified here at runtime.
- This spec creates no capability claims: until the PRs land and the tests pass, the identity is designed-but-not-implemented.

## 14. Non-goals

No `store_id`, no multi-store-per-installation, no cloud registry, no device fingerprinting, no partner API surface, no credential implementation (deferred to I-1.3), no online-store or marketplace behavior.
