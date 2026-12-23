# Baaravar Installation ID — ADR Review Gate

- **Document ID:** KEY-ADR-BAARAVAR-ID-REVIEW-001
- **Version:** 0.1
- **Date:** 2026-12-23
- **Status:** Review memo; owner decision recorded 2026-12-23 (§4.1). Implementation authorization is NOT created by this document.
- **Related proposal:** [BAARAVAR_INSTALLATION_ID_LIFECYCLE_ADR_PROPOSAL_v0.1.md](BAARAVAR_INSTALLATION_ID_LIFECYCLE_ADR_PROPOSAL_v0.1.md)
- **Related audit:** [BAARAVAR_I-1.0_CURRENCY_UNIT_INSTALLATION_AUDIT.md](../audits/BAARAVAR_I-1.0_CURRENCY_UNIT_INSTALLATION_AUDIT.md)

## 1. Purpose

This memo records the review history, the clarifications required by the owner, and the operative decision in §4.1. The initial review text below is historical; the ADR is now **Accepted with clarifications** for documentation/design purposes only. This memo does not authorize implementation.

## 2. Recommendation

**Historical recommendation:** approve the core lifecycle model subject to the clarifications in section 3. The owner subsequently selected this option in §4.1.

The core model is appropriate for Baaravar's Local-First architecture:
- one stable identity per logical independent installation;
- identity persisted inside the local database;
- ordinary restart, upgrade, backup, same-store restore and hardware migration preserve identity;
- creating an independent store from a copied database requires an explicit re-key operation;
- identity is not authentication; partner credentials remain separate, scoped and revocable.

A cloud registry must not be required for local identity creation or ordinary accounting operations.

## 3. Required clarifications before implementation

### 3.1 Canonical representation

Use a plain UUIDv4 string as the canonical identifier. Avoid an application-specific prefix unless a concrete interoperability requirement is documented; a prefixed UUID is no longer the standard UUID textual representation and adds no security.

### 3.2 Persistence and immutability

The accepted design uses the `settings(general, installation_id)` row only if all ordinary settings mutation paths reject update/delete of this system key. `is_system=1` is metadata, not by itself an enforcement mechanism.

The implementation spec identifies every known write path (settings service, HTTP handlers, desktop UI, import/restore utilities and direct administrative commands) and requires one guarded internal bootstrap/re-key API. The identity must not appear in generic public settings responses.

### 3.3 Bootstrap concurrency and failure behavior

The accepted specification requires generating the ID once, after schema migration and before partner API exposure. Use a transaction and a database-level uniqueness/conditional-insert strategy suitable for SQLite. Concurrent starts must converge on the same persisted value.

If the row exists but is malformed, duplicated or inaccessible, fail closed for partner export and surface a repairable local diagnostic. Never silently mint a replacement during an ordinary request or startup recovery.

### 3.4 Restore versus clone is an explicit operator intent

The accepted lifecycle rule recognizes that a restore cannot reliably infer whether the operator is recovering the same logical store or creating a second independent store. Therefore:
- same-store disaster recovery / hardware migration: preserve ID;
- restore-as-new-store / independent clone: require an explicit operator choice and re-key before enabling partner integrations;
- ordinary restore must never silently re-key.

The UI/CLI wording must explain that re-key separates the new store from the original integration identity.

### 3.5 Credential revocation and offline operation

A copied database may contain future partner credentials. The accepted design requires re-key to locally disable copied credentials and mark the connection as requiring re-consent. If the machine is offline, local isolation must complete without network access; central revocation can be queued for the next authenticated connection.

The future partner registry must bind each credential to one installation and support server-side revoke/rebind. Do not claim immediate central revocation while offline. No credentials or secrets are part of the installation ID itself.

### 3.6 Audit and recovery

The accepted design requires recording re-key locally with timestamp, old/new IDs, operator/reason and outcome; secrets must never be recorded. The procedure must be atomic or recoverable: a crash must not leave the database with an ambiguous ID/credential state. Define whether audit history survives re-key (recommended: yes).

## 4. Owner decision

**Initial decision gate (historical):** At the time this memo was first drafted, the proposal remained Proposed / Not Accepted pending one of the following owner choices:

1. **Approve with clarifications:** accept the core lifecycle model and require sections 3.1–3.6 in the implementation specification.
2. **Approve as written:** accept the proposal without these additional requirements (not recommended).
3. **Request changes:** specify the sections or lifecycle behavior to revise.

No implementation in Baaravar is authorized by this review memo. After approval, the next deliverable is a detailed migration/bootstrap/settings-guard/restore-clone-rekey/credential-lifecycle specification with acceptance tests, all first recorded in Keyavar.

### 4.1 Decision record — 2026-12-23

The owner selected **Option 1: Approve with clarifications**, replying «ادامه بده» to the decision-gate report that presented the three options above. Consequences:

- The [ADR Proposal v0.1](BAARAVAR_INSTALLATION_ID_LIFECYCLE_ADR_PROPOSAL_v0.1.md) status changed from *Proposed* to **Accepted with clarifications**; sections 3.1–3.6 became normative requirements.
- [Implementation Spec v0.1](BAARAVAR_INSTALLATION_ID_IMPLEMENTATION_SPEC_v0.1.md) is the reference design for migration/bootstrap/settings-guard/restore-clone-rekey/credential-lifecycle and its acceptance tests.
- This record authorizes documentation only. No Baaravar code change is authorized; implementation enters through I-1.5 with independently approved PRs.

## 5. Evidence limits

The underlying I-1.0 audit and startup/backup trace were source-code inspections. They did not execute concurrent startup, backup/restore, clone, credential-revocation or integration tests. Every lifecycle guarantee remains a requirement until implemented and tested.
