# Keyavar — Runbook & Operational Readiness v0.1 (scope-conditional draft)

| Field | Value |
|---|---|
| Document ID | KEY-RUN-001 |
| Version | 1.0 |
| Status | **Approved for journey A** — 2026-12-24; procedures are approved but unexecuted (dry-run required by KEY-EXEC-001 §3.6) |
| Date | 2026-12-24 |
| Scope | Setup, deploy/upgrade, monitoring, recovery/support, credential rotation/revocation and disable/rollback for the first commercial proof |
| Implementation authority | None |

This document is the runbook/operational-readiness artifact required by `DEVELOPMENT_LIFECYCLE_AND_DOCUMENT_GATES_v1.0.md` (KEY-GOV-001). Product-internal procedures stay in each product's own runbooks; this document covers the **integration** operations that span products, and lists what each product repository must supply before the proof. Every procedure here is **unexecuted draft**; the acceptance test in KEY-EXEC-001 §3.6 requires a named operator to execute it and record the result.

## 1. Scope and ownership

| Operation | Owner | Where the detailed procedure lives |
|---|---|---|
| Baaravar install/upgrade/backup/restore | Baaravar | Baaravar repository runbook/docs (existing); this document only lists integration-facing steps |
| Khabavar deploy/upgrade/backup/restore | Khabavar | Khabavar repository runbook/docs |
| Yadavar deploy/upgrade/backup/restore | Yadavar | Yadavar repository runbook/docs (`11_RUNBOOK` documented) |
| Partner credential issue/rotate/revoke | Producer (Baaravar for A, Khabavar for C) | This document §5 + product runbook |
| Snapshot export/import operation | Producer + consumer | This document §4 |
| Campaign delivery / subscription management | Khabavar + Yadavar | This document §6 |
| Installation re-key (clone/repair) | Baaravar operator | KEY-SPEC-BAARAVAR-ID-001 §7 + Baaravar CLI runbook |
| Incident handling for integration | Named operational owner (TBD by owner in brief) | This document §7 |

**Open item:** the operational/support owner for the first proof is **d3l4var (owner)**, recorded 2026-12-24 in KEY-GOV-002 §4.1. Product-internal runbooks remain owned by each product repository.

## 2. Prerequisites for enabling any integration

1. Owner has resolved OD-11…OD-13 and the I-1.5 authorization is recorded in KEY-GOV-002/003.
2. Implementation PRs merged; tests from KEY-EXEC-001 §3 pass on the exact merged SHAs.
3. Secret-scanning CI gate green in the touched repository; no credential or secret in the tree.
4. Installation identity exists and verifies (`installation_id` canonical, immutable) — mandatory for A.
5. Dedicated partner credential issued bound to one installation + one consumer integration; scopes minimal (`catalog:read`, `price:read` for A).
6. Test environment configured with sanitized data; operator named; rollback procedure known.

## 3. Setup (first-time integration enablement)

| Step | Action | Verification |
|---|---|---|
| S-1 | Confirm versions/SHAs of producer and consumer; record in evidence register | SHA list in evidence entry |
| S-2 | Run migrations/schema changes required by the implementation PRs | migration logs; no error |
| S-3 | Create/verify installation identity if A | canonical UUIDv4; immutable (guard test) |
| S-4 | Issue partner credential; store only the hash at verifier; give secret to consumer via approved channel (not chat, not repo) | credential exists; secret not in logs/repo |
| S-5 | Configure consumer with base URL, credential, scopes; restrict egress/TLS | config review |
| S-6 | Smoke test: authenticated read with wrong scope (expect 403), wrong installation (expect 404), valid small request (expect 200/201) | recorded smoke results |
| S-7 | Record baseline audit/outbox counts | baseline numbers |

## 4. Operating the snapshot flow (candidate A)

1. **Export:** operator creates a snapshot (`POST /partner/v1/catalog/snapshots` with `Idempotency-Key`, `include_inactive=true`, optional `page_size`). Expect `201` and first page.
2. **Paging:** consumer replays `next_cursor` exactly; stops at `next_cursor=null`. If `410 snapshot_expired`, create a new snapshot — never mutate the cursor.
3. **Staging review:** operator reviews staged items in Khabavar; items are attributable to the source tuple; approving publishes only through Khabavar's normal publish gate.
4. **Repeat run:** re-run export/import; verify no duplicate mappings and convergence.
5. **Tombstones:** inactive items appear with `deactivated_at`; verify consumer deactivates mapping per policy without deleting editorial content.
6. **Failure recovery:** on consumer page validation error, quarantine page/items, do not mark reconciliation complete; resume from last committed cursor.

## 5. Credential rotation and revocation

| Operation | Procedure | Verification |
|---|---|---|
| Rotate (A) | Issue a new partner credential for the same installation/integration; update consumer config; revoke the old credential within the overlap window | old credential returns 401; new works; no secret logged |
| Revoke immediately | Revoke at producer; confirm consumer requests fail closed; disable consumer integration | 401 on producer; no data exchange; local core unaffected |
| Webhook signing secret (C) | Rotate subscription secret per Yadavar procedure; verify HMAC with new secret; old deliveries rejected | receiver rejects old signature |
| Service token (C, if inbound source) | Revoke/issue per Yadavar `service_tokens` (hash, scopes, allowed IPs, expiry) | revoked token 401; scopes enforced |
| Post-incident | Treat any leaked credential as compromised: rotate, audit access logs, record in evidence register | incident record |

Secrets are never written in this repository, chat, ticket bodies, or logs; rotation records contain identifiers and timestamps only.

## 6. Campaign delivery operations (candidate C)

1. **Publisher onboarding:** verify publisher (rules from OD-15); record verification state; do not publish until verified.
2. **Campaign creation:** time-bounded with start/end; operator approval; expiry set.
3. **Delivery monitoring:** watch `webhook_deliveries` (attempts, status, `next_retry_at`); on 5 exhausted attempts the subscription is disabled and `webhook.delivery_failed` is emitted — treat as an alert.
4. **Subscription disabled:** diagnose endpoint failure, rotate/re-enable per Yadavar procedure; confirm no duplicate events after re-enable.
5. **User revocation/opt-out:** confirm Yadavar stops delivering to that user; deliver state reflects `user_decision`.
6. **Campaign cancel/expiry:** confirm Yadavar marks events cancelled/expired; no new events for expired campaign.

## 7. Monitoring and incident response

| Signal | Source | Threshold / alert (draft — TBD with scope) |
|---|---|---|
| Auth failures (401/403 spike) | Producer logs/audit | TBD; alert on repeated 401 from one credential |
| Rate-limit hits (429) | Producer | TBD per provider/contract |
| Snapshot creation failures / 4xx/5xx | Producer audit | Any `5xx` or repeated `422/409` |
| Cursor/snapshot expiry (410) | Producer + consumer | Count; investigate if frequent |
| Import quarantine count | Consumer audit | Any quarantine item requires review before completion |
| Outbox lag | Producer | TBD |
| Webhook delivery failure / disabled subscription | Yadavar | `webhook.delivery_failed` = alert |
| Secret-scan failure in CI | Product CI | Blocking gate |

Incident flow (draft): detect → contain (revoke credential/disable integration; local core continues) → assess data exposure (audit records, no secrets in payloads by contract) → repair (rotation, re-enable) → record in evidence register with class O/A → update this runbook.

## 8. Disable and rollback of an integration

| Step | Action | Expectation |
|---|---|---|
| R-1 | Revoke producer credential / disable consumer integration flag | No further exchange; local operations unaffected |
| R-2 | Confirm no in-flight retries after disable | Outbox/retry drains or stops per design; no duplicate side effects |
| R-3 | Roll back consumer staging/mapping per product procedure (if needed) | Audit history retained; editorial content preserved |
| R-4 | Notify operator; record rollback in evidence register | Named operator, timestamp, environment |
| R-5 | Restore/backup drill if data damage suspected | Restore verified against acceptance tests |

## 9. Operational readiness checklist (before acceptance)

- [x] Named operational owner and support contact recorded — d3l4var (owner), 2026-12-24.
- [ ] Product-internal runbooks exist for the touched repositories (install/upgrade/backup/restore).
- [ ] Integration runbook procedures S-1…S-7, R-1…R-5 executed once in the target environment and recorded.
- [ ] Credential issue/rotate/revoke demonstrated; no secret in repo/log/output.
- [ ] Monitoring signals wired or an explicit manual watch procedure recorded.
- [ ] Rollback demonstrated without affecting local core data.
- [ ] Backup/restore verified for the producer store (and consumer if it holds staging/mappings).
- [ ] Incident contact and evidence-recording procedure agreed.

## 10. Change log

- 2026-12-24 — Created v0.1 runbook/operational readiness draft; procedures unexecuted; no journey selected; no implementation authorized.
- 2026-12-24 — Approved v1.0 for journey A (OD-11/OD-12/OD-13 resolved): candidate A procedures (setup, snapshot flow, credential rotation/revocation, disable/rollback) normative; operational owner recorded; procedures remain unexecuted until the dry-run; file renamed from `RUNBOOK_OPERATIONAL_READINESS_v0.1.md`.
