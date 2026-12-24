# Keyavar — Failure & Replay Design v0.1 (scope-conditional draft)

| Field | Value |
|---|---|
| Document ID | KEY-FAIL-001 |
| Version | 1.0 |
| Status | **Approved for journey A** — 2026-12-24; candidate A failure matrix is normative, B/C matrices retained for future releases |
| Date | 2026-12-24 |
| Scope | Failure taxonomy, consistency, retry/replay and recovery design for the first commercial proof |
| Implementation authority | None |

This addendum expands SAD §7 (`SOFTWARE_ARCHITECTURE_DOCUMENT_v0.1.md`) and requirement NFR-05 (KEY-REQ-001). It states the expected behaviour under failure — not implemented behaviour.

## 1. Design rules (all candidates)

1. **No silent success:** a page, item, event or listing is either durably committed and auditable, or explicitly failed/quarantined. Partial results are never reported as complete.
2. **Idempotency everywhere:** every create/import/delivery operation is safe to repeat with the same key; replays converge to the same state.
3. **At-least-once delivery:** consumers tolerate duplicates, delays and out-of-order arrival; dedupe uses stable IDs.
4. **Fail closed at boundaries:** missing/malformed installation identity, invalid signature, wrong scope or installation stop the exchange, while the local core continues.
5. **Bounded retries:** exponential backoff with jitter; a terminal state (failed/disabled) is recorded and surfaced; retries never loop on auth failures.
6. **Recover from a checkpoint:** progress (cursor, listing result, event delivery) is durable before advancing.
7. **Operator-visible repair:** every terminal failure names the repair path (retry, re-create snapshot, re-consent, re-key).

## 2. Candidate A — snapshot publication failures

| Failure | Expected behaviour | Verification |
|---|---|---|
| Source read fails mid-materialization | No partial snapshot is exposed; snapshot fails as a whole; error is auditable | Integration test with fault injection |
| Snapshot exceeds 100,000 items / invalid page size | Request rejected with `422 snapshot_limit_exceeded` / `400 invalid_request` before exposing data | Boundary tests |
| Same `Idempotency-Key`, different body | `409 idempotency_conflict`; no new snapshot | Contract test |
| Same key, same body | Original snapshot replayed, `Idempotency-Replayed: true` | Contract test |
| Snapshot/cursor expired (≥24 h lifetime) | `410 snapshot_expired`; consumer starts a new snapshot, never mutates a cursor | Expiry test |
| Cursor tampered / bound to different installation/scopes | Fail closed with error; no data returned | Negative tests |
| Page fails schema/validation at consumer | Page and affected items quarantined; reconciliation not marked complete; cursor may resume from last durable commit | Consumer tests |
| Duplicate page/snapshot import | No duplicate mappings or price proposals; audit records each attempt | Replay tests |
| Source item deactivated | Explicit tombstone (`inactive` + `deactivated_at`), never inferred from absence | Tombstone tests |
| Missing item/page/request failure | Never treated as deletion; reconciliation incomplete | Reconciliation test |
| Missing/malformed `installation_id` | Partner surface refuses export; local accounting continues | Integration test |
| Consumer crash between page import and cursor advance | Page import and cursor advance are atomic; restart resumes at last committed cursor | Crash/restart test |

## 3. Candidate B — marketplace failures

| Failure | Expected behaviour | Verification |
|---|---|---|
| Provider auth expired/revoked | Stop listing operations; surface operator fix; no credential in logs | Negative test |
| Provider rate limit (429) | Honor `Retry-After`/limits, backoff with jitter, bounded; record outcome | Rate-limit test |
| Partial batch listing failure | Each item independently recorded (listed/failed); failed items quarantined with reason; retry is idempotent | Batch replay test |
| Category/attribute mapping missing | Quarantine item; never guess category | Mapping negative test |
| Provider unknown status after timeout | Reconcile by reading provider state before retrying creation (avoid duplicates) | Reconciliation test |
| Local catalog edited while listing pending | Listing keeps the approved price snapshot used at send time; divergence recorded | State test |
| Withdrawal/cancel | Distinct auditable operation; remote verified before marked withdrawn | Lifecycle test |

## 4. Candidate C — campaign/event delivery failures

| Failure | Expected behaviour | Verification |
|---|---|---|
| Consumer unreachable / 5xx | Retry 5 times with 30/120/600/3600 s backoff (matches Yadavar current behavior); after exhaustion disable subscription and emit `webhook.delivery_failed` | Retry/failure test |
| Signature invalid / secret rotated | Reject delivery; no event created; operator alert | Negative test |
| Duplicate delivery | Idempotent by campaign identity + delivery ID; one Yadavar event | Dedup test |
| Out-of-order update/cancel after start | Latest state wins by version/timestamp; cancellation always wins over stale update | Ordering tests |
| Expiry reached | No new events created; existing events expire per policy; late delivery rejected | Expiry test |
| User rejects/removes event | Future deliveries for that user respect the decision; `user_decision` persisted | Consent tests |
| Publisher unverified / revoked | Reject campaign creation/delivery; audit the refusal | Policy tests |
| Partial cohort delivery | Each user's delivery tracked; retry only the failed subset | Partial-failure test |

## 5. Recovery, reconciliation and rollback

1. **Recovery:** every product keeps its own backup/restore procedure (Baaravar uses `VACUUM INTO` + atomic rename; others per their runbooks). Restore is verified against acceptance tests before a journey claim.
2. **Reconciliation jobs (design):** snapshot re-export from scratch if cursor expired; marketplace listing reconciliation for changed/missing items; Yadavar subscription/delivery reconciliation for campaigns.
3. **Rollback:** integration features are opt-in and can be disabled at the producer (credential revoked) or consumer (integration disabled) without touching product core data; published storefront content is not auto-reverted — it is deactivated through the normal review path.
4. **Dead-letter/quarantine:** quarantined records are retained with reason and can be re-processed by an operator; deletion of audit history is forbidden.
5. **Incident signals:** failure counters surfaced in monitoring (SAD §6): retry exhaustion, quarantine count, auth failures, outbox lag.

## 6. Failure test matrix (to be expanded in the execution/test documents)

| Area | Minimum negative tests |
|---|---|
| Identity | missing, malformed, duplicate row, unwritable DB |
| Auth | missing token, expired, revoked, wrong scope, wrong installation |
| Input | oversized payload, bad page size, bad cursor, invalid timestamp/currency/enum, leading-zero numbers |
| Ordering | duplicate delivery, out-of-order update, cancel after start |
| Expiry | snapshot expiry, cursor expiry, campaign expiry |
| Crash | restart between page import and cursor commit; outbox publish after commit |
| Downstream | consumer down, provider down/rate-limited, webhook receiver down |
| Recovery | restore from backup; re-key installation; credential rotation/revocation |

## 7. Change log

- 2026-12-24 — Created v0.1 failure/replay design addendum; no journey selected; behaviour described only for the conditional candidate blocks.
- 2026-12-24 — Approved v1.0 for journey A (OD-11/OD-12/OD-13 resolved): §2 snapshot failure matrix normative; §3/§4 retained for future releases; file renamed from `FAILURE_REPLAY_DESIGN_v0.1.md`.
