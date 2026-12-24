# ADR Proposal — Baaravar Installation Identity Lifecycle v0.1

| Field | Value |
|---|---|
| Document ID | KEY-ADR-BAARAVAR-ID-001 |
| Status | **Accepted with clarifications** (owner decision 2026-12-23, [Review Gate §4.1](BAARAVAR_INSTALLATION_ID_ADR_REVIEW_GATE_v0.1.md)); implementation governed by [Implementation Spec v0.1](BAARAVAR_INSTALLATION_ID_IMPLEMENTATION_SPEC_v0.1.md) |
| Date | 2026-12-23 |
| Scope | Stable source identity for Baaravar → Commerce integrations |
| Evidence | [I-1.0 currency/unit/installation audit](../audits/BAARAVAR_I-1.0_CURRENCY_UNIT_INSTALLATION_AUDIT.md) |

## Context

The integration contract requires a stable `source_instance_id`. Baaravar currently supports a local SQLite database selected by `--db`, `BARAVAR_DATA_DIR`, or the desktop user's config directory. The schema seeds mutable shop profile fields but no immutable installation identity was found in the inspected source.

The backup implementation uses SQLite `VACUUM INTO`, and restore replaces the database file with a validated backup using a temporary file and atomic rename. Therefore a stable identity stored inside the database naturally survives ordinary backup and restore. A copied database, however, duplicates that identity unless an explicit clone/re-key operation exists.

## Proposed decision

Use one immutable `installation_id` per independent Baaravar data installation. Since the current product scope is one store per installation, do not introduce a separate `store_id` in this phase.

> **Clarification note (2026-12-23):** Review Gate §3.1 supersedes the prefix wording under *Persistence* below — the canonical value is a plain UUIDv4 string without any application prefix. Review Gate §3.2–3.6 are normative for implementation; see [Implementation Spec v0.1](BAARAVAR_INSTALLATION_ID_IMPLEMENTATION_SPEC_v0.1.md).

### Persistence

- Persist `installation_id` in the existing `settings` table under category `general`, key `installation_id`, value type `text`, `is_system=1`.
- Generate a cryptographically random, canonical plain UUIDv4 (lowercase dashed form; no application prefix) during first successful bootstrap after migrations.
- Use an idempotent transaction and a uniqueness/validation check; concurrent startup must never create two identities.
- Treat the value as immutable through normal settings APIs and UI.
- Do not derive it from shop name, phone, address, hostname, MAC address, OS user, filesystem path, or other mutable/device-identifying attributes.
- Expose it only through the dedicated partner integration scope; do not include it in public product APIs or customer-facing documents.

### Lifecycle semantics

| Operation | Identity behavior |
|---|---|
| Fresh database | Generate one new ID exactly once |
| Normal app restart | Preserve |
| App upgrade/migration | Preserve |
| Backup | Preserve inside the SQLite backup |
| Restore backup onto same logical installation | Preserve backup's ID |
| Move database to replacement computer | Preserve; this is the same logical store |
| Copy database to create a second independent store | Must explicitly re-key before enabling integrations |
| Restore a backup as a new independent store | Must explicitly re-key before enabling integrations |
| Reset/reinstall application but retain DB | Preserve |
| Delete DB and create a fresh DB | New ID |

### Clone/re-key workflow

Before integration credentials are enabled on a cloned database:
1. Require an explicit offline administrative command or first-run clone wizard.
2. Generate a new UUIDv4 and atomically replace the old installation ID.
3. Revoke/disable any copied integration credentials and webhook secrets; never clone active credentials into a new installation.
4. Record an immutable local audit event containing action, timestamp, old ID, new ID and reason. Avoid logging credentials.
5. Require re-authentication/re-consent to the Commerce partner connection.
6. Refuse to enable partner integration if clone detection or re-key is incomplete.

Do not automatically re-key on every restore: this would break continuity when a shop migrates hardware or restores after failure.

## Security and privacy

- The ID is a pseudonymous installation identifier, not authentication.
- Partner authentication uses separate revocable secrets, stored as hashes.
- Installation ID is not a substitute for tenant authorization or credential scope.
- Do not fingerprint the device or collect hardware identifiers.
- Re-key must be protected against accidental execution and be fully audited.

## Acceptance criteria

- Two simultaneous first starts against the same fresh DB produce one stable ID.
- Restart and schema migration preserve the ID.
- Backup and restore preserve the ID exactly.
- Copy/clone workflow changes the ID exactly once and revokes copied integration credentials.
- Settings UI/API cannot edit or delete the system identity.
- Missing, malformed or duplicate identity fails closed for partner export; it must not silently generate a new identity on every request.
- No network, cloud service or license server is required to create/read the local identity.

## Implementation plan (not authorized yet)

1. Add an identity provider/bootstrap service after migration and before API start.
2. Add immutable settings guard and tests for concurrent startup.
3. Add clone/re-key command with offline preconditions, audit record and credential revocation.
4. Add partner API scope that returns the installation ID only to authorized integration clients.
5. Add backup/restore and clone lifecycle integration tests.

## Alternatives rejected

- **Shop name/phone/address:** mutable, non-unique, privacy-sensitive.
- **Hostname/MAC/device fingerprint:** unstable, privacy-invasive, fails when hardware changes.
- **Generate ID per API request:** destroys stable mapping and idempotency.
- **Always regenerate on restore:** breaks same-store disaster recovery and hardware migration.
- **Use a copied UUID without clone procedure:** two independent stores collide in partner mapping.

## Consequences

The database becomes the identity carrier. Backups preserve logical store identity; explicit clone operations distinguish a new independent store. This matches the offline-first model and does not require a cloud registry for local operation.
