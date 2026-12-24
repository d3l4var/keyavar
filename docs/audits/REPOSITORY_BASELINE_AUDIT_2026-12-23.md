# Keyavar — Repository Baseline Audit

| Field | Value |
|---|---|
| Document ID | KEY-AUD-REPO-001 |
| Version | 0.1 |
| Status | Draft — read-only snapshot; owner review required |
| Audit date | 2026-12-23 |
| Scope | Keyavar, Baaravar, Yadavar, Khabavar |
| Method | GitHub repository metadata, default-branch trees, recent commits, open PR metadata/files, selected product/architecture/status documents, and recent GitHub Actions run summaries |
| Code changes performed | None |
| Child repositories written | None |

**Later status (2026-12-24):** Keyavar PR #1 was merged as `afd4f3d2`; `main` now holds the ecosystem documents and the two CI checks. Statements below about Keyavar's default branch being nearly empty describe the 2026-12-23 snapshot and are kept as recorded. Product-repository findings were re-verified read-only on 2026-12-24 and are unchanged (Baaravar main `1166fce1` clean, PR #5/#6 green; Yadavar main `0aa2da8a` green; Khabavar main `5078b1c0` checks skipped and PR #5 `openapi-validate` + `security` failing).

## 1. Executive summary

The three product repositories have meaningful and distinct existing implementations. They are not at the same maturity or documentation freshness level. The most important governance issue is that several relevant changes and integration plans exist only in open Draft PRs, not in the default branches. A repository's default branch must therefore not be treated as equivalent to its most advanced development branch.

No cross-product integration was proven by this read-only audit. The presence of modules, generic webhook infrastructure, an ADR, a proposed contract, or a validation plan is not evidence that the specific business journey works end to end.

## 2. Repository snapshot

| Repository | Default branch SHA (short) | Main evidence | Current observation |
|---|---|---|---|
| [keyavar](https://github.com/d3l4var/keyavar) | `6efc1a84b9` | Root tree, PR #1 | Default branch currently contains only `README.md`. Ecosystem documents are on Draft PR #1 branch `docs/ecosystem-foundation`, head `df11bfad50`, 46 commits ahead of main, 19 changed files. |
| [baaravar](https://github.com/d3l4var/baaravar) | `1166fce1f4` | Main tree, PR #5/#6, project state on main and P0 branch | Main is an older snapshot. P0 development is on Draft PR #5 branch `fix/p0-financial-integrity`, head `1df055ef6f`, 190 commits ahead, with 60 migrations reported on that branch versus 44 on main. |
| [yadavar](https://github.com/d3l4var/yadavar) | `90a76fd7a7` | Main tree, recent commits, release/security docs, PR #108/#111 | Active TypeScript application with extensive product, architecture, QA and runbook documentation. Recent event fixes are merged to main. Main CI latest observed run succeeded. |
| [khabavar](https://github.com/d3l4var/khabavar) | `5078b1c064` | Main tree, STATUS, R-01, ADR-ARCH-012, PR #5 | Substantial Go commerce application exists. The current documented business identity is a specialist sleep-commerce business; its current codebase is a useful first reference store, not yet a generic site-builder platform. |

SHAs and PR states are snapshots from the audit date and must be refreshed before future actions.

## 3. Keyavar repository

### Observed state
- Default branch `main` contains only a 9-byte `README.md` at `6efc1a84b9`.
- PR [#1](https://github.com/d3l4var/keyavar/pull/1) is Open and Draft, not merged.
- PR head: `docs/ecosystem-foundation` at `df11bfad50`; base: `main` at `6efc1a84b9`.
- The PR contains 19 files and includes architecture, product boundaries, integration exploration, lifecycle gates, Discovery brief and continuity handoff.
- The PR also contains provisional Catalog/Price Snapshot v0.2, OpenAPI/JSON Schema and validator artefacts. These must remain technical exploration until Discovery and the document gates are completed.
- On head `f33f68c526`, Contract Validation completed with failure in `Validate contracts and fixtures`. The subsequent current head `fd34840736` had no workflow run returned by the final refresh. Earlier PR-head runs also failed in the same validation step. The current head must not be described as green.

### Risk
The intended canonical documentation is not yet present on the default branch. The current continuity plan depends on a Draft PR branch. Do not merge it automatically: first review the scope and mark premature technical artefacts as provisional or deferred. After owner approval, make the canonical documents available through an approved merge or another explicit archival decision.

## 4. Baaravar

### Product and architecture observed
- Main README describes a single-user, Persian, offline/local-first shop accounting application.
- Main architecture documents define a Go modular monolith with SQLite, double-entry accounting, inventory traceability, auditability and continued operation without internet.
- The product has substantial modules for products, sales, purchasing, accounting, costing, inventory, cash, reporting, fiscal periods and backup.
- Main's `docs/05-management/PROJECT_STATE.md` is dated 2026-12-06 and describes v0.5.0 with 44 migrations.
- The P0 branch's `PROJECT_STATE.md` is dated 2026-12-22 and reports 60 migrations, 374 Go test functions across 105 test files, and 58 Playwright tests. These are branch-document claims, not independently re-executed by this audit.

### Open PRs
- [PR #5 — P0 financial integrity](https://github.com/d3l4var/baaravar/pull/5): Open, Draft; `fix/p0-financial-integrity`; head `1df055ef6f`; 190 commits ahead of main. The latest observed CI run for this head succeeded across Go vet/tests, UI build/E2E, desktop window test and Linux package.
- [PR #6 — optional ecosystem integrations](https://github.com/d3l4var/baaravar/pull/6): Open, Draft; `docs/optional-ecosystem-integrations`; head `1d6807deb5`; 6 commits ahead of main. It adds documentation for optional integrations and the commerce reference test plan. Its latest observed CI run succeeded.
- PR #5 and PR #6 both modify `docs/DOCUMENT_REGISTER.md`; PR #5 also changes project-state documentation. They are sibling branches from main and require deliberate merge/rebase coordination. Neither should be merged as if independent without reviewing the overlap.

### Integration implication
Baaravar's accounting/POS core must remain local-first. Online-shop and marketplace connectivity should be optional capabilities with explicit data ownership, limited scopes, idempotency, reconciliation and safe behavior during outages. No integration may bypass Baaravar's accounting and inventory transaction boundaries.

## 5. Yadavar

### Product and architecture observed
- Main contains 695 tree entries across product, research, UX, architecture, data model, feature specifications, AI/planning, technical specifications, QA, runbook, implementation, backend, frontend and deployment.
- The product vision describes an adaptive personal life/planning system, with a specific initial focus in its current product document on adults with ADHD. That is a Yadavar product decision and should not be confused with Keyavar's business-customer segments.
- The system architecture treats AI as an enhancement rather than a runtime dependency and defines privacy and user-control principles.
- The external integration architecture describes inbound/outbound gateways, webhooks, calendar export and third-party access.
- The 2026-12-21 security self-review reports live generic webhook/OAuth probes passing 15/15. This is a self-review, not an independent external audit and not proof of commerce-specific campaign delivery.
- Main's latest observed CI run at `90a76fd7a7` succeeded across backend typecheck/unit/E2E, frontend typecheck/build, Playwright critical journeys and agent probes.

### Open PRs
- [PR #111 — client and opportunity alignment](https://github.com/d3l4var/yadavar/pull/111): Open, Draft; 5 commits ahead and 8 behind current main. Includes a commerce-opportunity validation plan and trust/delivery documentation.
- [PR #108 — contextual opportunity engine](https://github.com/d3l4var/yadavar/pull/108): Open, Draft; 1 commit ahead and 10 behind current main.
- Both branches have diverged from current main. Refresh/rebase and review against current code before considering merge.

### Integration implication
Generic inbound/webhook capability appears to exist and has been probed, but Khabavar campaign publication, Yadavar campaign consumption/delivery, and the Baaravar→Khabavar→Yadavar discounted-product opportunity journey remain unproven as product-specific end-to-end flows.

## 6. Khabavar

### Product and architecture observed
- Main contains 555 tree entries and a Go application with catalog, pricing, inventory, commerce, fulfillment, content, identity/authorization, audit, notifications and worker/outbox areas.
- `docs/specs/R-01-master-project-state.md` still describes Khabavar as a specialist sleep-commerce business and carries a November 2026 Pre-Implementation status. This is stale relative to the code now present.
- `docs/STATUS.md` is a more recent operational snapshot (2026-12-13), but it is still a dated snapshot and must be refreshed by rerunning its checks before release claims.
- The ecosystem module is documented as product/article search and navigation, not a general integration runtime.
- Notifications currently described in the reference plan are mock-oriented for OTP/order flows; campaign delivery to Yadavar is not proven.
- ADR-ARCH-012 marketplace integration remains Proposed. It distinguishes selling Khabavar's own goods on a marketplace from turning Khabavar into a multi-vendor marketplace. No real provider adapter or provider contract is established.

### Open PR
- [PR #5 — Keyavar reference commerce validation](https://github.com/d3l4var/khabavar/pull/5): Open, Draft; documentation-only, 2 commits ahead of main. It adds R-20, a staged validation plan; it does not implement a runtime integration.
- The latest observed PR CI run failed in OpenAPI Spectral validation and the security job's “no secrets in tree” check. Later unit/integration/build/E2E jobs were skipped. Recent runs on main also failed, so these failures predate or are independent of this documentation-only PR. The security check failure is a signal requiring investigation; it is not, by itself, proof that a live credential was exposed.

### Strategic implication
Use Khabavar as the first real commerce instance and reference environment. Do not prematurely replace its current sleep-commerce identity with a generic builder. First validate reusable commerce workflows; then extract genuinely common capabilities into a separately specified website-builder product/platform. The future builder is a later product decision, not an assumption that all Khabavar domain logic is generic.

## 7. Cross-product integration reality

| Journey | Current evidence | Audit classification |
|---|---|---|
| Baaravar product/catalog data → Khabavar storefront | Product modules exist; proposed integration docs and contracts exist; no partner runtime proven | Proposed / unproven |
| Baaravar stock reservation ↔ Khabavar online orders | Product-local inventory/order code exists; no cross-system atomic reservation/reconciliation proof | Unproven; high business risk |
| Khabavar → Iranian marketplaces | Marketplace ADR is Proposed; no provider selected and no real adapter verified | Proposed / unproven |
| Khabavar campaigns → Yadavar events | Generic Yadavar webhooks exist; campaign-specific publisher/consumer and E2E proof absent | Partially supported infrastructure; product journey unproven |
| Baaravar → Khabavar → Yadavar discounted opportunities | Validation plans exist in Draft PRs; no full provenance/freshness/consent/ranking E2E proof | Proposed / unproven |
| Plugins for prebuilt online shops and business event publishers | Strategic idea only in current owner direction; no approved plugin product requirements | Discovery item |

## 8. Key risks and documentation gaps

1. **Canonical documentation availability:** Keyavar's ecosystem docs are still only on Draft PR #1; main is nearly empty.
2. **Default branch versus development branch drift:** Baaravar's main is behind the P0 branch; the project must not be assessed only from main.
3. **Yadavar draft-PR drift:** PR #111 and #108 are behind/diverged from main and need reconciliation.
4. **Khabavar CI blockers:** OpenAPI validation and secret-scanning gate failures need investigation before a release or implementation claim.
5. **Khabavar documentation drift:** R-01 is stale and says Pre-Implementation despite the substantial current codebase; STATUS is dated 2026-12-13.
6. **Commerce integration safety:** Product catalog, sellable stock, reservation, order acceptance, returns and accounting effects must be separate, versioned and reconciled.
7. **Marketplace ambiguity:** Selling through a marketplace is different from becoming a multi-vendor marketplace. Choose one provider only after commercial/API access discovery.
8. **Website-builder generalization risk:** A specialist sleep-commerce implementation may contain domain-specific assumptions. Reuse should be evidence-based, not a premature extraction.
9. **Business model and first customer path:** Both physical retailers digitizing and businesses starting online are target segments, but first commercial entry path, pricing, support model and success measures remain open.

## 9. Recommended next steps — documentation and discovery only

1. Update and validate the Keyavar Discovery Brief with the owner's current direction: both customer segments are in scope; the initial focus is the three existing repositories; Khabavar is the first commerce reference; a reusable website builder is a later step after real validation.
2. Confirm the top-level mission, first customer journey, first-release boundary, non-goals and measurable outcomes.
3. Create or refresh initial product briefs for the three product roles and the ecosystem-level value proposition.
4. Only then complete development documents: data ownership, architecture views, integration contracts, authorization/consent, failure and recovery behavior, and ADRs.
5. Complete execution plans, acceptance tests and runbooks before any product-repository implementation.
6. Reconcile existing Draft PRs only after the relevant documents and owner approvals are ready. Keep child repositories read-only until then.

## 10. Audit limitations

- This was a GitHub read-only repository/document/CI-metadata review. No local checkout, code execution, database inspection, live provider sandbox, production system access or end-to-end integration test was performed.
- GitHub Actions run summaries were inspected; failed job logs were not available through the approved read-only fetch path in this audit.
- Repository documentation can be stale or self-reported. Claims copied from project documents are labelled as such and must be revalidated.
- No claim is made that any external marketplace, campaign notification, plugin, synchronization or order workflow is operational.
