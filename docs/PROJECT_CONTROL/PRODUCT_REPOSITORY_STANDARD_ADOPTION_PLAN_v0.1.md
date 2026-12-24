# Product Repository Standard Adoption Plan — v0.1

| Field | Value |
|---|---|
| Document ID | KEY-GOV-007 |
| Version | 0.1 |
| Status | Draft — cross-repository adoption plan; each product change lands in its own repository via PR |
| Date | 2026-12-24 |
| Scope | What `yadavar`, `baaravar` and `khabavar` must add or align in their own structure so they are ready to adopt Keyavar standards and carry journey A work (and be ready for future B/C) |
| Implementation authority | Journey A WBS WA-01…WA-05 (I-1.5, KEY-GOV-002 §3.1) covers baaravar/khabavar code; everything else here is documentation/structure only |

## 1. Purpose

Keyavar holds the ecosystem standards: governance (KEY-GOV), architecture and boundaries (KEY-ARCH), the versioned catalog/price-snapshot contract (KEY-INT-001, contract v0.2), requirements (KEY-REQ-001), security (KEY-SEC-001), failure design (KEY-FAIL-001), execution/test plan (KEY-EXEC-001) and runbook (KEY-RUN-001). Those standards only matter once each product repository (a) carries the matching structures in its own tree and (b) lists the work in its own development plan. This document is that bridge; it changes no product runtime.

## 2. Standards baseline (same checklist for every product repository)

| # | Standard | What the repository must contain | Keyavar reference |
|---|---|---|---|
| S1 | Document register | Register with IDs, version, status; every new document registered | KEY-GOV-001 |
| S2 | ADR practice | ADR for each decision touching data ownership, contracts, identity, credentials; references the Keyavar ID it implements | KEY-ARCH-001/003 |
| S3 | Contract adoption | Pointer to the versioned contract (no copy of product DB); validator/schema checks wired in CI when an endpoint or consumer exists | KEY-INT-001, contract v0.2 |
| S4 | CI gates | offline tests, race where applicable, gofmt/vet, contract/schema validation, secret scanning, docs/register hygiene | KEY-GOV-001 §6, KEY-SEC-001 |
| S5 | Evidence & claim discipline | Status/changelog claims limited to tested/observed; evidence linked (class R/T/O) | KEY-DISC-003 |
| S6 | Runbooks | Product runbooks cover its own install/upgrade/backup/restore and its integration procedures from KEY-RUN-001 (producer or consumer role) | KEY-RUN-001 |
| S7 | Development plan | Roadmap/plan lists the Keyavar work packages it owns (WA-01…WA-05 for journey A; WB/WC conditional for future journeys) with gate dependencies | KEY-EXEC-001 |
| S8 | Boundary | No direct database access to another product; data exchange only through the versioned contract; no secrets in repo/logs | KEY-ARCH-002, KEY-SEC-001 |
| S9 | Design controls | Security controls (KEY-SEC-001 §7) and failure matrix (KEY-FAIL-001) mapped to product tests | KEY-SEC-001, KEY-FAIL-001 |
| S10 | Traceability | Table mapping product tests/PRs to KEY-REQ FR-A-01…FR-A-16 (journey A) | KEY-REQ-001, KEY-EXEC-001 §2 |

## 3. Current state and target per repository

### 3.1 `baaravar` (producer for journey A)

Existing (R-class, audited 2026-12-23): document register (DOC-REG-001), ADR-001…ADR-008, product/architecture/engineering/runbook/management docs, roadmap `docs/05-management/ROADMAP_AND_RISKS.md`, CI with go vet/gofmt/race tests, frontend build+E2E, desktop smoke, package job.

| Action | Content | Where | Status |
|---|---|---|---|
| B1 | Installation identity migration + bootstrap + guard (WA-01 / spec PR-1) | `migrations/0045_installation_identity.sql`, `internal/identity`, settings guard, tests T1,T2,T5,T7,T8,T9 | **Done — baaravar main `67f3194` (PR #7)** |
| B2 | ADR for installation identity in the product repo | `docs/05-management/adr/ADR-009-installation-identity.md` referencing KEY-ADR-BAARAVAR-ID-001 / KEY-SPEC-BAARAVAR-ID-001 | **Done — baaravar main `9d038dd` (PR #8)** |
| B3 | Partner surface: snapshot export API, credential + scopes, audit (WA-02) | `internal/partner` + `/partner/v1` per contract v0.2 | **Done — baaravar main `d4c8000` (PR #9)** |
| B4 | Alignment document (S1–S10 checklist filled for Baaravar) | `docs/ecosystem/KEYAVAR_ALIGNMENT.md` | **Done — baaravar main `9d038dd` (PR #8)** |
| B5 | Roadmap entry: journey A ecosystem work | `docs/05-management/ROADMAP_AND_RISKS.md` | **Done — baaravar main `9d038dd` (PR #8)** |
| B6 | Runbook: partner credential issue/rotate/revoke + snapshot operation | `docs/04-runbook/PARTNER_SNAPSHOT_INTEGRATION.md` (DOC-D-003) | **Done — baaravar main `d4c8000` (PR #9)** |
| B7 | CI: secret-scanning gate if missing | `.github/workflows/ci.yml` | **Done — gitleaks job merged, baaravar main `9d038dd`** |

### 3.2 `khabavar` (consumer for journey A; future producer for B/C)

Existing (R-class): `docs/INDEX.md`, `docs/STATUS.md`, `docs/ACTIVITY-LOG.md`, `docs/adr/ADR-ARCH-007…012`, specs (R-01…R-14 including `R-07-openapi-contract.yaml`), runbooks (deployment, backup/restore, monitoring, incident), source-material roadmap `docs/source-material/09-implementation-roadmap.md`. Known open issues: Draft PR #5 CI red (openapi-validate, security), local secret-scan gate skipped in audit.

| Action | Content | Where | Status |
|---|---|---|---|
| K1 | Fix Draft PR #5 CI (openapi-validate, security) and enable a secret-scanning gate on main | `.github/workflows/` | **Done — khabavar main `4105131` (PR #7)** |
| K2 | Consumer work for journey A (WA-03): provenance fields (`source_*`), staging/proposal tables, mapping by full tuple, quarantine, reconcile, publish-gate preservation | Migration 000017 + `internal/modules/catalogimport` per contract v0.2 | **Done — khabavar main `82112f6` (PR #8) + run-level audit fix `31f63bf` (PR #9)** |
| K3 | ADR: import provenance and staging model | `docs/adr/ADR-ARCH-013-partner-catalog-import.md` | **Done — khabavar main `82112f6`** |
| K4 | Alignment document + document register alignment (IDs for existing docs) | `docs/ecosystem/KEYAVAR_ALIGNMENT.md`, `docs/INDEX.md` | **Done — khabavar main `3777f5c` (PR #6)** |
| K5 | Roadmap entry: journey A consumer work + future B/C conditional entries | `docs/STATUS.md` and/or `docs/source-material/09-implementation-roadmap.md` | **Done — khabavar main `3777f5c` (PR #6)** |
| K6 | Runbook: snapshot import operation, quarantine handling, credential rotation/revocation (consumer side) | `docs/runbooks/PARTNER_CATALOG_IMPORT.md` | **Done (dry-run pending) — khabavar main `82112f6`** |

### 3.3 `yadavar` (future journey C; no runtime change now)

Existing (R-class): numbered documentation tree (00…12), `11_RUNBOOK`, `12_IMPLEMENTATION` plans (P3.1 implementation plan, roadmaps), webhook/OAuth/discovery primitives in the NestJS/Prisma codebase (`webhook_subscriptions`, `webhook_deliveries`, `oauth_clients`, `events.source`).

| Action | Content | Where | Status |
|---|---|---|---|
| Y1 | Alignment document: S1–S10 baseline + explicit "no journey C runtime work until OD-15/OD-C" boundary | `12_IMPLEMENTATION/KEYAVAR_ECOSYSTEM_ALIGNMENT_v0.1.md` | **Done — yadavar main `e084d12` (PR #122)** |
| Y2 | Roadmap entry: conditional journey C work package placeholder (authoring/verification/provenance mapping, consent gating, signed delivery, dedup) tied to OD-15 and WC-01…WC-05 | `12_IMPLEMENTATION/` plan/roadmap doc | **Done — yadavar main `e084d12` (PR #122)** |
| Y3 | Document register entry for the alignment document | `12_IMPLEMENTATION/README.md` or repository register | **Done — yadavar main `e084d12` (PR #122)** |
| Y4 | No code, schema, migration or runtime changes for B until journey C is selected | — | Boundary |

## 4. Sequencing

1. **Now:** adoption PRs (documentation/structure only) in the three product repositories: add the alignment document, register it, add the roadmap/plan entries above.
2. **Journey A code (authorized, all locally complete):** B1 (baaravar `67f3194`) → B3/B6 (baaravar `d4c8000`) → K1/K2/K3/K6 (khabavar `82112f6`, audit fix `31f63bf`, proposal reconcile `90ab0b1`) → WA-04 contract test pack (keyavar `4a0e3d3`) → WA-05 local staging proof (KEY-DISC-003 §11). Remaining: persistent staging host, runbook dry-run, acceptance criteria 6/8 in KEY-EXEC-001 §3.1.
3. **After the proof:** close S1–S10 gaps found during execution; B/C entries in product plans stay conditional on OD-14/OD-15 and the next owner gate.

## 5. What this plan does not do

- It does not copy Keyavar documents into product repositories (single source of truth stays in Keyavar; product repositories reference the IDs).
- It does not authorize B/C runtime work, does not change any product `main` outside a PR, and does not add any capability claim.
- It does not decide the §6 exception list of KEY-SPEC-BAARAVAR-ID-001 (recorded as an open owner decision in the PR #7 description).

## 6. Change log

- 2026-12-24 — Created v0.1 adoption plan for the three product repositories; per-repo actions B1–B7, K1–K6, Y1–Y4; documentation only.

- 2026-12-24 — Adoption executed: Baaravar PR #8 (main `9d038dd`), Khabavar PR #7 (main `4105131`) and PR #6 (main `3777f5c`), Yadavar PR #122 (main `e084d12`) merged; Baaravar PR #7 (WA-01) checks green and awaiting owner merge approval.

- 2026-12-24 — Baaravar B3/B6 merged (main `d4c8000`, PR #9: partner snapshot API + DOC-D-003 runbook); WA-04 fixture matrix merged in Keyavar (main `4a0e3d3`); next Khabavar K2 (WA-03).

- 2026-12-24 — Khabavar K2/K3/K6 merged (main `82112f6`, PR #8: catalog import consumer, ADR-ARCH-013, runbook); WA-01..WA-04 merged in product repos/Keyavar; WA-05 staging proof remains.
- 2026-12-24 — WA-05 local staging proof recorded in KEY-DISC-003 §11 (17/17 checks, repeat-run convergence, live schema/semantic validation of 3 real pages, negative problem responses); khabavar PR #9 fixed run-level audit persistence found by the proof (main `31f63bf`); remaining: persistent staging host, runbook dry-run, D7 interviews.
- 2026-12-24 — Post-WA-05 debug pass: proposal-reconciliation defects fixed (khabavar PR #10 → main `90ab0b1`, `TestPG_ProposalReconcile`); acceptance-criteria evaluation recorded in KEY-EXEC-001 §3.1 (1/3/7 met, 2/4/5 partial, 6/8 not met); §5 sequence corrected to reflect merged SHAs.
- 2026-12-24 — WA-05 runbook/failure drills executed and recorded (KEY-DISC-003 §12: partner downtime + retry exhaustion, consumer crash/restart, credential revoke/rotate, PostgreSQL + SQLite backup/restore, adapter-mock rollback); khabavar `76c640a` audit leak test; KEY-EXEC-001 §3.1 #4 → Met (local), #6 → Partially met; KEY-SEC-001 §7.1 checklist evaluation added (2 gap: log-capture test; 4 N/A).
- 2026-12-24 — Log-capture tests added (baaravar PR #10 → main `3569c25`, khabavar PR #12 → main `6cf7f29`); KEY-SEC-001 §7.1 item 2 → Met, EXEC §3.1 #5 → Met (local evidence); remaining: independent environment/operator sign-off, independent security review, owner acceptance.
- 2026-12-24 — FR-A-01…FR-A-16 traceability matrix (KEY-EXEC-001 §2.1), khabavar `b131eba` FR-A-07 omission test, local NFR-09/10 measurement (KEY-DISC-003 §13) within approved targets; EXEC §3.1 #2 → Met (local).
- 2026-12-24 — NFR-12 backup/restore measured at 10,000-item scale locally (KEY-DISC-003 §13 addendum); baaravar Draft PR #5 (migration 0045–0060) still open → migration-renumber risk unchanged.
- 2026-12-24 — Concurrency probe fixed in khabavar PR #14 → main `37fc89d` (optimistic `pages_committed` guard, `409 run_conflict`, `TestPG_ConcurrentContinueDoesNotInflate`); KEY-DISC-003 §12 addendum; EXEC §2.1 FR-A-11 updated.
- 2026-12-24 — Functional restore check recorded (KEY-DISC-003 §13 addendum): restored Khabavar/Baaravar copies boot and serve; open-PR sweep shows only pre-existing drafts (baaravar #5/#6, khabavar #5, yadavar #108/#111), none journey-A.
- 2026-12-24 — Ordered debug pass: fresh gates green (khabavar PG tests + audits, baaravar `go test ./...`, keyavar validators/Spectral); producer idempotency concurrency probe OK; khabavar PR #15 → main `77bf7a7` (real audit graph + mapping persistence test); DISC §12 and EXEC §2.1 FR-A-10 updated.
- 2026-12-24 — 100k capacity run found missing contract §8 retry semantics; fixed khabavar PR #16 → main `7f76c35` (429 Retry-After+jitter, 503 backoff, retryable-only 500, 429 partner_rate_limited); re-run 100,000 items/500 pages COMPLETED in 250.5 s; DISC §13, EXEC §2.1 updated.
- 2026-12-24 — NFR-14 trace correlation added (khabavar PR #17 → main `7ae7c3c`: TraceHeaders middleware, trace_id in error bodies and partner.import.* audit rows; tests trace_http_test.go / TestWriteImportErrRateLimited / TestPG_AuditRowsCarryTraceID); DISC §13 addendum, EXEC §2 NFR row updated.
- 2026-12-24 — FR-A-06 stale-proposal fix (khabavar PR #18 → main `a270dce`) + NFR-13 compat test; DISC §12 addendum, EXEC §2.1 FR-A-06 + NFR row updated.
- 2026-12-24 — Approval race fixed (khabavar PR #19 → main `542f2c9`, migration 000018 `approval_claimed_at`, 409 proposal_in_progress, concurrent-approve PG test); DISC §12 addendum, EXEC §2.1 FR-A-16 updated.
- 2026-12-24 — Admin mutation body cap 16 KiB → 413 (khabavar PR #20 → main `2e33512`, `TestAdminMutationsRejectOversizedBody`); approval crash-window residual risk documented; DISC §12, SEC §7.1 item 3 updated.
- 2026-12-24 — Owner acceptance recorded (KEY-GOV-002 §3.3): WA-05 accepted, criterion 8 met; Draft PR #5 renumber policy (to 0047+); §6 settings exception list implemented (baaravar PR #12 → main `3326887`, all is_system=1 rows protected outside explicit exception list including shop profile keys).
- 2026-12-24 — KEY-RUN-001 §9 checklist updated with local evidence markers; §9.1 second-operator dry-run pack added; EXEC §3.1 #6 note updated.
