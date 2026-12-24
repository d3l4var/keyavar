# Keyavar — Execution & Test Plan v0.1 (scope-conditional draft)

| Field | Value |
|---|---|
| Document ID | KEY-EXEC-001 |
| Version | 1.0 |
| Status | **Accepted for journey A** — owner acceptance 2026-12-24 (KEY-GOV-002 §3.3); WA-01…WA-05 complete on local evidence; next gate in KEY-GOV-002 §3.3; WB/WC work packages retained for future releases |
| Date | 2026-12-24 |
| Scope | WBS, traceability, acceptance criteria, test matrix, environments, migration/rollout/rollback for the first commercial proof |
| Implementation authority | None |

This document is the execution/test document required by `DEVELOPMENT_LIFECYCLE_AND_DOCUMENT_GATES_v1.0.md` (KEY-GOV-001). It converts the requirements (KEY-REQ-001), security design (KEY-SEC-001) and failure design (KEY-FAIL-001) into work packages and verifiable tests. It does not select a journey and authorizes no implementation; the I-1.5 gate in KEY-GOV-001 still applies before any product-repository PR is opened.

## 1. Work breakdown structure (WBS)

### 1.1 Common work packages (all candidates)

| WBS | Work package | Output | Depends on |
|---|---|---|---|
| W-00 | Owner resolves OD-11/OD-12/OD-13 (journey, segment, first-release boundary) | recorded decisions in KEY-GOV-002/003 | owner + D7 evidence |
| W-01 | Freeze the active candidate block in KEY-PROD-001/KEY-REQ-001/KEY-SEC-001/KEY-FAIL-001 | v1.0 scope-specific documents | W-00 |
| W-02 | Evidence collection for the chosen journey (C interviews, P provider, O environment) | KEY-DISC-003 entries | owner/team |
| W-03 | Fill TBD NFR targets (performance, capacity, RPO/RTO) for the chosen scope | KEY-REQ-001 v1.0 | W-01 |
| W-04 | Implementation authorization record (I-1.5) with approved PR list | gate record in KEY-GOV-002/003 | W-01…W-03 |
| W-05 | Verification pass against this plan with operator sign-off | test evidence package | implementation PRs |

### 1.2 Candidate A — Baaravar → Khabavar snapshot publication

| WBS | Work package | Output | Notes |
|---|---|---|---|
| WA-01 | Baaravar implementation PR: migration `0045`+ number re-checked at PR time (Draft PR #5 already carries 0045–0060), bootstrap identity, immutability guard, settings guard, tests T1–T9 of KEY-SPEC-BAARAVAR-ID-001 | identity PR | prerequisite for `source_instance_id` |
| WA-02 | Baaravar partner API PR: snapshot materialization from one consistent read, paging/cursor, partner credential + scopes, error mapping, audit events | producer PR | contract v0.2 |
| WA-03 | Khabavar consumer PR: import provenance fields (`source_*`), staging/proposal tables, mapping by full tuple, quarantine, reconcile job, operator approval flow that cannot bypass publish gate | consumer PR | gap found in evidence audit |
| WA-04 | Contract test pack: validator cases + fixture matrix (valid/invalid pages, tombstone, unpriced, expired cursor) | test PR | Contract Validation workflow extended |
| WA-05 | End-to-end proof in staging env: select items → snapshot → staging review → approve → test storefront visible; repeat run converges | **Done locally 2026-12-24 — KEY-DISC-003 §11 (17/17 checks, repeat-run convergence, live contract validation); persistent staging host + runbook dry-run pending** | named operator |

### 1.3 Candidate B — one marketplace channel

| WBS | Work package | Output | Notes |
|---|---|---|---|
| WB-01 | Provider eligibility & sandbox evidence (P) recorded | KEY-DISC-003 entry | Basalam public docs confirmed; account eligibility, sandbox, fees unverified |
| WB-02 | Provider adapter PR in Khabavar (listing mapping, category mapping, idempotency, reconciliation, withdrawal) | adapter PR | only after WB-01 |
| WB-03 | Listing test pack: field mapping, rate limit, partial batch failure, timeout reconciliation | test PR | |
| WB-04 | Controlled listing proof in a real seller account with independent verification record | evidence record (O) | listing-only unless lifecycle separately approved |

### 1.4 Candidate C — verified campaign event

| WBS | Work package | Output | Notes |
|---|---|---|---|
| WC-01 | OD-15 event taxonomy/consent policy decision | KEY-GOV-002 update | publisher verification, consent wording, retention |
| WC-02 | Khabavar campaign publisher PR: campaign model, verification state, update/cancel/expiry, signed delivery via outbox | producer PR | reuses outbox |
| WC-03 | Yadavar consumer PR: campaign source connector, consent gating, dedup, expiry propagation, delivery status | consumer PR | reuses webhook/discovery primitives |
| WC-04 | Campaign lifecycle test pack: retries, duplicates, out-of-order, expiry, consent refusal, publisher revoke | test PR | |
| WC-05 | End-to-end proof with one verified publisher, one approved campaign, one opted-in test cohort | evidence record (O) | named operator/publisher |

## 2. Traceability: requirement → test → evidence

| Requirement set | Test coverage (this plan + contract validator) | Evidence output |
|---|---|---|
| GR-01…GR-10 | Common negative tests (offline, idempotency, rial/unit, timestamps, secrets, audit, claim classification, gate check) | test report + CI logs |
| FR-A-01…FR-A-16 | WA-04 contract matrix + WA-05 E2E + consumer tests (tombs, quarantine, replay) | validator output, test logs, operator walkthrough record — **WA-05 local E2E + live schema validation recorded in KEY-DISC-003 §11** |
| FR-B-01…FR-B-10 | WB-02/WB-03 + WB-04 verification | provider docs, reconciliation record |
| FR-C-01…FR-C-10 | WC-02/WC-03/WC-04 + WC-05 | delivery logs, consent record, publisher verification record |
| NFR-01…NFR-15 | Offline/failure drills, security checklist (KEY-SEC-001 §7), failure matrix (KEY-FAIL-001 §6), NFR-09/10/12 local measurements, NFR-13 `TestPartnerPageIgnoresUnknownFields`, NFR-14 trace correlation tests (`trace_http_test.go`, `TestPG_AuditRowsCarryTraceID`) | drill records, benchmark results, KEY-DISC-003 §12/§13 |
| KEY-SEC-001 controls | Security acceptance checklist per PR | review notes |
| KEY-FAIL-001 matrices | Negative/fault-injection tests | test logs |

Every requirement must have at least one test case; a requirement without a test blocks the I-1.5 readiness review.

### 2.1 FR-A traceability to tests and CI evidence — 2026-12-24

Tests cited run in the green CI of the named repository (`baaravar` main `d4c8000`/`3569c25`, `khabavar` main `82112f6`…`b131eba`) or are the validator/live checks in KEY-DISC-003 §11. Status reflects the local proof only.

| FR | Test / evidence (file or test name) | Status |
|---|---|---|
| FR-A-01 | baaravar `TestSnapshotCreateHappyPathAndPagination`; keyavar `validate_contracts.py` (OpenAPI + schema); live E2E §11 steps 1–3 | Met |
| FR-A-02 | baaravar `TestSnapshotImmutableAndConsistentRead` | Met |
| FR-A-03 | baaravar `TestSnapshotCreateHappyPathAndPagination` (ordering), `TestCursorBindingAndTampering`; khabavar `TestValidatePageHeader`; live 3 pages §11/§12 | Met |
| FR-A-04 | baaravar `TestRequestValidation`, `TestSnapshotLimitExceeded`; keyavar validator negative page-size case; khabavar `TestValidatePageHeader` bounds; 100,000-item maximum capacity exercised locally (KEY-DISC-003 §13) | Met |
| FR-A-05 | keyavar schema meta-validation; khabavar `TestValidateItemAcceptsValidVariants`, `TestValidateItemQuarantinesInvalid`; live pages schema-valid §11 | Met |
| FR-A-06 | keyavar validator semantic cases (ratio, int64, IRR, validity); khabavar `TestValidateItemAcceptsValidVariants`/`QuarantinesInvalid`, `TestPG_ImportHappyPathWithMockPartner` (proposals only active+priced), `TestPG_ProposalReconcile`, `TestPG_UnpricedOrTombstoneDropsPendingProposal` (stale pending dropped when item stops being priced) | Met |
| FR-A-07 | khabavar `TestPG_OmittedItemIsNotATombstone` (`b131eba`), `TestPG_ImportHappyPathWithMockPartner` (tombstone count), drill A (failed page records no tombstone) | Met |
| FR-A-08 | baaravar WA-01 identity tests T1–T9 + `TestIdentityFailClosed`; live `outcome=created/verified`; khabavar `TestValidatePageHeader` instance mismatch | Met |
| FR-A-09 | baaravar `TestUnauthenticatedAndScope`, `TestCredentialLifecycle`; live negatives §11 (400/401/404); drill C revoke/rotate §12 | Met |
| FR-A-10 | khabavar `TestPG_MappingAndProposalDecision` (explicit mapping, no auto-mapping), `TestPG_AuditGraphWithRealRecorder` (mapping preserved across snapshots with real audit rows), `TestPG_ImportHappyPathWithMockPartner` (staging/provenance); ADR-ARCH-013; import writes only `catalog_*` tables | Met |
| FR-A-11 | khabavar `TestPG_ImportQuarantineAndReplay`, `TestPG_ProposalReconcile`, `TestPG_ConcurrentContinueDoesNotInflate` (two concurrent continues → one commit, one `409 run_conflict`, no inflated counters); drills A/B §12 | Met |
| FR-A-12 | baaravar `TestUnauthenticatedAndScope`, `TestRequestValidation`, `TestSnapshotAndCursorExpiry` (problem+json codes); khabavar `TestPG_AdminHandlers` code mapping, `TestHTTPPartnerRetriesRateLimitAfterRetryAfter`/`TestHTTPPartnerRetryBoundsAndClassification`/`TestWriteImportErrRateLimited` (contract §8 retry semantics: 429 Retry-After+jitter, 503 bounded backoff, retryable-only 500, `429 partner_rate_limited`); live negatives §11 | Met |
| FR-A-13 | baaravar `TestSnapshotAndCursorExpiry`; khabavar `TestPG_ImportExpiredSnapshotMarksFailed` | Met |
| FR-A-14 | baaravar allow-list assertions in `TestSnapshotCreateHappyPathAndPagination` and `TestAuditEventsCompleteAndClean`; schema `additionalProperties: false` on live pages | Met |
| FR-A-15 | baaravar `TestSnapshotAndCursorExpiry`; keyavar validator lifetime check (≥24 h) | Met |
| FR-A-16 | khabavar `TestPG_MappingAndProposalDecision` (PENDING price record, `approved_by` NULL), `TestPG_ConcurrentApproveCreatesSinglePriceRecord` + `TestPG_ProposalClaimLifecycle` (single price record under concurrent approval; 409 `proposal_in_progress`), live §11 steps 7–10 (storefront 404 before pricing approval, visible after) | Met |


## 3. Acceptance criteria (exit criteria for the first proof)

A journey proof is accepted only when all of the following hold:

1. One candidate block of KEY-PROD-001/KEY-REQ-001 is frozen and approved; performance targets filled.
2. All requirements for that candidate have passing tests, produced by named CI runs on the exact implementation SHAs.
3. Contract validator (if A) passes on the implemented payloads, including all negative cases; schema/OpenAPI and implementation agree.
4. Negative/failure matrix executed, including at least: auth/scope/installation failures, idempotent replay, expiry, malformed input, consumer downtime/retry exhaustion, and one crash/restart between commit points.
5. Security checklist (KEY-SEC-001 §7) complete; no secret in tree/log/output; secret-scanning gate green in the touched repository.
6. Operator walkthrough executed from the runbook (KEY-RUN-001) in the target test environment; backup/restore and rollback steps demonstrated.
7. Evidence recorded in KEY-DISC-003 with environment identity, sanitized results, named operator and classification; no claim exceeds what was executed.
8. Owner records acceptance and the next gate in KEY-GOV-002/003.

### 3.1 Evaluation against the local WA-05 proof — 2026-12-24

Status is recorded honestly against what was actually executed (details in KEY-DISC-003 §11); nothing here is owner acceptance.

| # | Criterion | Status | Basis / gap |
|---|---|---|---|
| 1 | Candidate block frozen/approved, performance targets filled | **Met** | Brief/REQ/SEC/FAIL/SAD approved v1.0 for A (KEY-GOV-002 §3.1); NFR targets approved (not yet measured — see #2) |
| 2 | Requirements have passing tests on named CI runs on exact SHAs | **Met (local)** | §2.1 maps FR-A-01…FR-A-16 to named tests/validator/live evidence on CI-green SHAs; NFR-09/10 measured locally within approved targets (KEY-DISC-003 §13; local loopback only, not staging infrastructure); remaining: NFR-12 RTO/RPO not measured at scale and no staging-host benchmark |
| 3 | Contract validator passes on implemented payloads incl. negatives; schema/OpenAPI/implementation agree | **Met** | 3 live pages schema+semantic valid against running baaravar; negatives 400/401/404 problem+json; `validate_contracts.py`, Spectral and `audit-contract-conformance` green (KEY-DISC-003 §11) |
| 4 | Negative/failure matrix executed (auth/scope/installation, idempotent replay, expiry, malformed input, consumer downtime/retry exhaustion, crash/restart between commit points) | **Met (local)** | auth/scope/installation (WA-02 tests + live 401/400/404), idempotent replay (`TestPG_ImportQuarantineAndReplay`, `TestPG_ProposalReconcile`), expiry (`TestPG_ImportExpiredSnapshotMarksFailed` + 410 logic), malformed input (validator tests + 422), consumer downtime/retry exhaustion and crash/restart between commit points (KEY-DISC-003 §12 drills A/B — local host only) |
| 5 | Security checklist (KEY-SEC-001 §7) complete; no secret in tree/log/output; secret scanning green | **Met (local evidence)** | KEY-SEC-001 §7.1: items 1/2/3/5/6 met with tests and CI gates (log-capture tests baaravar `3569c25`, khabavar `6cf7f29`; audit leak test khabavar `76c640a`), item 4 N/A for journey A; secret-scanning gates green on all touched repos; temporary tokens deleted. No independent security-reviewer sign-off yet |
| 6 | Operator walkthrough from KEY-RUN-001 in target test environment; backup/restore and rollback demonstrated | **Partially met** | Local walkthrough executed incl. credential revoke/rotate, adapter-mock rollback, PG+SQLite backup/restore, crash/restart (KEY-DISC-003 §11–§13); runbook checklist and second-operator dry-run pack recorded in KEY-RUN-001 §9/§9.1; remaining gap: independent target environment + second operator sign-off |
| 7 | Evidence in KEY-DISC-003 with environment identity, sanitized results, named operator, classification; no claim exceeds execution | **Met** | KEY-DISC-003 §11 (+ addendum) records environment, operator d3l4var, classification O, sanitized outputs, explicit not-proven list |
| 8 | Owner records acceptance and next gate in KEY-GOV-002/003 | **Met** | Owner acceptance and next gate recorded 2026-12-24 in KEY-GOV-002 §3.3 (migration-renumber policy and §6 exception list also recorded there; environment/second operator/security reviewer and D7 remain owner actions) |

## 4. Test matrix (minimum)

| Level | Purpose | Examples |
|---|---|---|
| Unit | Pure logic | money/unit conversion, validation, cursor encode/decode, time parsing, mapping |
| Contract/schema | Wire format | valid fixture, negative schema cases, OpenAPI 3.1 validation, semantic checks |
| Integration (producer) | Snapshot/listing/campaign creation against real DB | atomic materialization, idempotent create, 409 conflict, expired cursor, audit records |
| Integration (consumer) | Import/mapping/quarantine | tuple identity, duplicate import convergence, tombstone handling, publish-gate preservation, quarantine + resume |
| E2E (sandbox/staging) | Full journey | select → stage → approve → visible result; update/cancel/expiry for C; listing reconciliation for B |
| Failure/chaos | Robustness | fault injection per KEY-FAIL-001 §6 |
| Security | Controls | per KEY-SEC-001 §7 |
| Operational | Runbook | setup, backup/restore, upgrade, rollback, credential rotation/revocation, re-key (if identity exists) |
| Manual/operator | Usability & approval | operator review and approval walkthrough with recorded steps |

## 5. Environments and data

| Environment | Purpose | Data rules |
|---|---|---|
| Local dev (per product) | Unit/integration tests | Synthetic fixtures only; no production data |
| Contract CI (Keyavar) | Schema/validator/fixture matrix | Fixture `catalog-snapshot-page.valid.json` and generated negatives |
| Staging (Baaravar + Khabavar) | Candidate A E2E | Sanitized representative catalog supplied by the test operator; no real customer/contact data |
| Provider sandbox / controlled seller account | Candidate B E2E | One seller account, small approved listing set; provider terms respected |
| Yadavar staging with test cohort | Candidate C E2E | Opted-in test users only; no real private calendar data in artifacts |
| Evidence storage | Test records | Keyavar docs/PR attachments only for sanitized results; raw artifacts stay out of the repo |

Environment identity (versions, SHAs, host/data paths) must be recorded with every O-class evidence item.

## 6. Migration, rollout and rollback

| Step | A | B | C |
|---|---|---|---|
| Schema/migration | Baaravar migration (number re-checked) + Khabavar provenance/staging migration | adapter tables for mapping/results | Khabavar campaign tables; Yadavar connector config |
| Backward compatibility | additive only; contract versioned | additive | additive |
| Rollout | opt-in: credential issued, integration enabled, first staging import; then operator approval; then test storefront | enable adapter for one account; batch listing; verify | register verified publisher; create one campaign; enable one cohort |
| Feature flags / kill switch | revoke credential or disable integration without core impact | disable adapter | disable subscription / revoke publisher |
| Rollback | revoke credential, disable consumer import; storefront content deactivated through review path (not auto-reverted) | withdraw listings via audited operation | cancel campaign; disable delivery |
| Data cleanup | staging rows retained with audit; no production data deletion | mapping records retained | events stay in user calendar with expired state |
| Verification after rollback | local services unaffected; no duplicate records | provider state verified withdrawn | no new deliveries accepted |

Rollback is executed and recorded in the proof environment before the final acceptance record.

## 7. Roles and responsibilities

| Role | Responsibility |
|---|---|
| Owner | OD decisions, I-1.5 authorization, acceptance record |
| Operator (customer side) | supplies sanitized data, executes review/approval, runs runbook steps |
| Implementer | product-repository PRs, tests, evidence collection |
| Reviewer | independent review of contract compliance, security checklist, no scope creep |
| Evidence steward | ensures KEY-DISC-003 entries carry class, environment, operator, limits |

## 8. Status and change log

- 2026-12-24 — Created v0.1 execution/test plan; WBS/tests are scope-conditional; no journey selected; no implementation authorized.
- 2026-12-24 — Approved v1.0 for journey A (OD-11/OD-12/OD-13 resolved): §1.1 and §1.2 (WA-01…WA-05) active; §1.3/§1.4 retained; file renamed from `EXECUTION_AND_TEST_PLAN_v0.1.md`. Implementation authorization recorded separately in KEY-GOV-002 §4.1 (I-1.5).
- 2026-12-24 — WA-05 local staging proof recorded (KEY-DISC-003 §11): full import → staging review → mapping → proposal approve (PENDING price record) → pricing approve → storefront visible, repeat-run convergence, live schema validation; run-level audit drop found and fixed (khabavar `31f63bf`).
- 2026-12-24 — Added §3.1 evaluation of the 8 acceptance criteria against the local WA-05 proof (1/3/7 met; 2/4/5 partially met; 6/8 not met) and reference to the proposal-reconcile fix (`khabavar` `90ab0b1`, PR #10).
- 2026-12-24 — §3.1 updated after runbook/failure drills (KEY-DISC-003 §12): #4 → Met (local), #6 → Partially met (local dry-run + backup/restore/rollback done; independent environment/operator pending); khabavar `76c640a` adds audit leak assertion.
- 2026-12-24 — §3.1 #5 → Met (local evidence) after log-capture tests closed KEY-SEC-001 §7.1 item 2 (baaravar `3569c25`, khabavar `6cf7f29`); independent security review sign-off still absent.
- 2026-12-24 — Added §2.1 FR-A-01…FR-A-16 traceability matrix; NFR-09/10 measured locally (KEY-DISC-003 §13); §3.1 #2 → Met (local). khabavar `b131eba` (PR #13) adds FR-A-07 omission test.
- 2026-12-24 — FR-A-11 row adds `TestPG_ConcurrentContinueDoesNotInflate` (khabavar `37fc89d`, PR #14) after the concurrency guard was added.
- 2026-12-24 — FR-A-10 row adds `TestPG_AuditGraphWithRealRecorder` (khabavar `77bf7a7`, PR #15): mapping persists across snapshots and the full audit graph is asserted.
- 2026-12-24 — FR-A-12 row adds contract §8 retry tests and FR-A-04 notes the 100,000-item capacity run (khabavar `7f76c35`, PR #16).
- 2026-12-24 — NFR traceability row points to KEY-DISC-003 §12/§13 measurements and NFR-14 trace tests (khabavar `7ae7c3c`, PR #17).
- 2026-12-24 — FR-A-06 row adds `TestPG_UnpricedOrTombstoneDropsPendingProposal`; NFR row adds NFR-13 compat test (khabavar `a270dce`, PR #18).
- 2026-12-24 — FR-A-16 row adds approval-claim concurrency tests (khabavar `542f2c9`, PR #19, migration 000018).
- 2026-12-24 — §3.1 #8 → Met: owner acceptance and next gate recorded in KEY-GOV-002 §3.3; document status updated to Accepted for journey A.
- 2026-12-24 — §3.1 #6 note points to KEY-RUN-001 §9 checklist and §9.1 dry-run pack.
