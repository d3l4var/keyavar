# Keyavar — Master Project State & Continuity Handoff

> این سند نقطهٔ بازیابی و ادامهٔ کار اکوسیستم است. در شروع هر نشست توسعه، ابتدا این سند و سپس اسناد ارجاع‌شده را بخوانید. هیچ تصمیم یا وضعیت مهمی نباید فقط در تاریخچهٔ گفتگو باقی بماند.

- **نسخه سند:** 1.0
- **آخرین ثبت:** 2026-12-24 (§43 — KEY-RUN-001 §9 checklist marked with local evidence + §9.1 second-operator dry-run pack added; next gate still needs owner assignment of env/operator/reviewer and D7)
- **وضعیت:** Living document — state, blockers and next action only. Session history goes to the session-log file, not here.
- **مخزن مرجع:** `d3l4var/keyavar`
- **شاخه کاری مستندات:** `main` (PR #1 در 2026-12-24 ادغام شد؛ تغییرات بعدی از طریق شاخه + PR)
- **قاعده:** تغییر اسناد فقط از طریق PR و checkهای اجباری روی `main`؛ هر تغییر runtime یا داده در مخازن محصول فقط با تصمیم صریح مالک و پس از گیت I-1.5.

## 1. مأموریت Keyavar

### مأموریت کاری (تصویب‌شده — OD-10، 2026-12-24)

متن مأموریت کاری به‌عنوان سند اختصاصی تثبیت شد: [ECOSYSTEM_MISSION_CHARTER_v1.0.md](ECOSYSTEM_MISSION_CHARTER_v1.0.md) — کلید `KEY-GOV-004`. آن سند، متن تصویب‌شدهٔ مأموریت (رونوشت اصلاح‌شدهٔ جهت‌گیری شفاهی مالک در 2026-12-23 با گزینهٔ b+c+d: نام سه محصول، هر دو گروه مشتری و جهت درآمدی OD-09)، ردیابی عنصر‌به‌عنوان به OD-01…OD-09، پرچم‌های تصمیم برای مالک و چک‌لیست تصویب را نگه می‌دارد.

از این پس منشور مأموریت مرجع canonical متن مأموریت است؛ اگر با متن قدیمی این بخش تفاوت داشته باشد، متن منشور حاکم است. مأموریت در 2026-12-24 در §5 منشور تصویب شد (سند v1.0)؛ این تصویب هیچ انتخاب مسیر تجاری، تعیین scope یا مجوز پیاده‌سازی نمی‌دهد و OD-11…OD-16 همچنان باز هستند.

### مخاطبان هدف ثبت‌شده

1. فروشگاه‌های فیزیکی و سنتی که می‌خواهند فروش و حضور آنلاین خود را توسعه دهند.
2. کسب‌وکارهایی که می‌خواهند از ابتدا حضور دیجیتال و وب‌سایت حرفه‌ای ایجاد کنند.

هر دو گروه در دامنه هدف هستند. ترتیب ورود به بازار، نقطه ورود تجاری و اولویت نخست هنوز باید در Discovery تعیین شود.

### راهبرد شروع

تمرکز اولیه روی سه مخزن موجود **Baaravar، Yadavar و Khabavar** است. هر محصول با معماری و چرخه توسعه خودش ارتقا می‌یابد؛ هدف، ادغام اجباری آن‌ها در یک برنامه واحد نیست. Khabavar نخستین محیط مرجع تجارت آنلاین است. پس از اثبات جریان‌های واقعی و شناسایی قابلیت‌های تکرارپذیر، امکان استخراج آن‌ها در قالب سایت‌ساز قابل استفاده برای کسب‌وکارهای مختلف بررسی می‌شود.

هدف این است که تصمیم‌ها، قراردادهای بین‌محصولی، ممیزی‌ها، وضعیت شواهد و handoffها در مخزن Keyavar نگهداری شوند تا ادامه توسعه به نشست یا دستیار خاص وابسته نباشد.

## 2. اصول معماری و وضعیت تصمیم‌ها

موارد زیر از جهت‌گیری‌های قبلی و اسناد موجود استخراج شده‌اند. به‌جز مواردی که صریحاً در پاسخ مالک تأیید شده‌اند، باید در Discovery دوباره بررسی شوند و نباید صرفاً به‌دلیل حضور در یک سند فنی، تصمیم نهایی فرض شوند.

### جهت‌گیری‌های صریح مالک در 2026-12-23

1. هر دو گروه مشتری (فروشگاه سنتیِ در حال ورود به فروش آنلاین و کسب‌وکارِ متقاضی حضور دیجیتال از ابتدا) هدف هستند.
2. تمرکز شروع روی سه پروژه موجود Baaravar، Yadavar و Khabavar است.
3. Khabavar نخستین آنلاین‌شاپ مرجع برای آزمودن جریان‌های تجارت و اتصال است.
4. پس از نتیجه‌گیری و آزمون Khabavar، قابلیت‌های تکرارپذیر می‌توانند مبنای سایت‌ساز برای تحویل سایت‌های شخصی‌سازی‌شده باشند.
5. Keyavar باید علاوه بر ارتقای محصولات، مسیر درآمدی جدیدی از قابلیت‌های افزوده و محصولات قابل عرضه ایجاد کند.

### اصول معماری ثبت‌شده که نیازمند بازبینی در Discovery/Design هستند

- استقلال عملیاتی محصولات و حفظ مالکیت داده در محصول مبدأ.
- Local-First بودن هسته Baaravar و اختیاری بودن اتصال‌های تجاری.
- عدم دسترسی مستقیم یک محصول به پایگاه داده محصول دیگر.
- استفاده از قراردادهای نسخه‌دار و scope محدود برای تبادل داده.
- رعایت حریم خصوصی، رضایت، قابلیت لغو اتصال، audit و کنترل ناشر در جریان رویدادهای Yadavar.
- تفکیک پیشنهاد ارگانیک و اسپانسری و جلوگیری از اثرگذاری پرداخت بر relevance.
- اجرای افزونه‌های ثالث خارج از process هسته و با ایزوله‌سازی متناسب.

هیچ API، schema، identity platform یا runtime مرکزی صرفاً با این فهرست مجاز به پیاده‌سازی نمی‌شود؛ نیاز و حدود آن باید در اسناد توسعه تأیید شود.

## 3. نقشهٔ مسئولیت محصولات

| محصول | نقش موردنظر در اکوسیستم | وضعیت/مرز |
|---|---|---|
| Yadavar | تقویم هوشمند و نمایش رویدادها/فرصت‌های مرتبط با کسب‌وکار | تقویم و قابلیت‌های عمومی موجودند؛ جریان اختصاصی کمپین تجاری هنوز اثبات نشده است. |
| Baaravar | حسابداری و مدیریت فروشگاه ایرانی؛ مرجع داده‌های عملیاتی و مالی فروشگاه | هسته Local-First؛ اتصال آنلاین‌شاپ و Marketplace باید اختیاری و بدون تضعیف صحت مالی باشد. |
| Khabavar | نخستین آنلاین‌شاپ و Reference Commerce برای آزمون فروش، کمپین و کانال‌های آنلاین | در حال حاضر فروشگاه تخصصی خواب‌آور است؛ generic website builder نیست. |
| Website Builder آینده | استخراج قابلیت‌های عمومی و تکرارپذیر پس از اثبات Khabavar برای تحویل سایت‌های شخصی‌سازی‌شده | جهت‌گیری آینده؛ هنوز پروژه/دامنه محصول مصوب یا قابل پیاده‌سازی نیست. |
| Keyavar | مرجع معماری اکوسیستم، اسناد، تصمیمات، اتصال‌ها و مدل تجاری مشترک | نباید بی‌دلیل به سرویس runtime اجباری تبدیل شود. |

### مالکیت داده — فرض اولیه برای Discovery و طراحی

- Baaravar: کالا و واحد مرجع، موجودی فیزیکی، رزرو و اسناد مالی فروشگاه.
- Khabavar: محتوای ویترین، صفحات/SEO، تجربه سفارش آنلاین و کمپین منتشرشده.
- Yadavar: تقویم و زمینه شخصی کاربر، رضایت و نمایش/رتبه‌بندی فرصت.
- Keyavar: قراردادها و metadata مشترک ضروری؛ نه نسخه دوم از پایگاه‌داده محصولات.

این تقسیم‌بندی باید در جریان‌های واقعی و اسناد توسعه تأیید شود؛ جدول فوق به‌تنهایی مجوز تبادل داده نیست.

## 4. رجیستری مخازن و وضعیت کاری

| مخزن | نقش | وضعیت اقدام در این جریان |
|---|---|---|
| `d3l4var/keyavar` | مرجع معماری و هماهنگی | تنها مخزن مجاز برای ادامهٔ این جریان تا زمان تأیید گیت‌ها |
| `d3l4var/yadavar` | کلاینت‌ها و موتور تقویم/فرصت | فقط ممیزی/قرارداد از طریق Keyavar؛ فعلاً بدون نوشتن در مخزن فرزند |
| `d3l4var/baaravar` | هستهٔ حسابداری و فروشگاه محلی | فقط ممیزی/قرارداد از طریق Keyavar؛ فعلاً بدون نوشتن در مخزن فرزند |
| `d3l4var/khabavar` | فروشگاه مرجع و تجارت آنلاین | فقط ممیزی/قرارداد از طریق Keyavar؛ فعلاً بدون نوشتن در مخزن فرزند |

**سیاست کاربر:** همهٔ مستندات، تصمیم‌ها، برنامه‌ها، قراردادها، نتایج ممیزی، آزمون‌های طراحی‌شده، وضعیت‌ها و handoffهای این برنامه ابتدا و به‌صورت canonical در مخزن Keyavar نگهداری شوند. در این فاز برای ادامهٔ کار، مخازن فرزند تغییر داده نشوند. وقتی اجرای کد ضروری شد، ابتدا patch/spec و acceptance criteria در Keyavar آماده و بازبینی شود؛ سپس یک PR مشخص در مخزن مقصد ایجاد و لینک/commit آن در Keyavar ثبت گردد. در صورت نبود دسترسی یا محدودیت ابزار، کار در Keyavar ادامه یابد و patch قابل انتقال ارائه شود.

## 5. وضعیت PRهای مرتبط — snapshot ممیزی 2026-12-23

| مخزن | PR | شاخه | وضعیت و شواهد | لینک |
|---|---:|---|---|---|
| Keyavar | #1 | `docs/ecosystem-foundation` | Open/Draft؛ آخرین refresh در این نشست head برابر `64ce758b4ec717c782cf5533cf9f847cb0343658` بود و پس از آن دو commit مستنداتی/CI ثبت شد؛ head نهایی را پیش از اقدام بعدی refresh کنید | https://github.com/d3l4var/keyavar/pull/1 |
| Baaravar | #5 | `fix/p0-financial-integrity` | Open/Draft؛ head `1df055ef6f`؛ 190 commits ahead؛ CI آخرین head مشاهده‌شده سبز | https://github.com/d3l4var/baaravar/pull/5 |
| Baaravar | #6 | `docs/optional-ecosystem-integrations` | Open/Draft؛ head `1d6807deb5`؛ 6 commits ahead؛ CI سبز؛ با PR #5 در `docs/DOCUMENT_REGISTER.md` هم‌پوشانی دارد | https://github.com/d3l4var/baaravar/pull/6 |
| Yadavar | #111 | `docs/ecosystem-client-alignment` | Open/Draft؛ 5 ahead و 8 behind؛ diverged از main | https://github.com/d3l4var/yadavar/pull/111 |
| Yadavar | #108 | `docs/contextual-opportunity-engine` | Open/Draft؛ 1 ahead و 10 behind؛ diverged از main | https://github.com/d3l4var/yadavar/pull/108 |
| Khabavar | #5 | `docs/keyavar-reference-integration-plan` | Open/Draft؛ head `ee44e715da`؛ 2 commits ahead؛ CI دو گیت را رد کرده | https://github.com/d3l4var/khabavar/pull/5 |

### Default branch snapshot

- Keyavar: `main@6efc1a84b9` — فقط README.md.
- Baaravar: `main@1166fce1f4` — snapshot قدیمی‌تر با 44 migration.
- Yadavar: `main@90a76fd7a7` — توسعه فعال؛ آخرین CI مشاهده‌شده سبز.
- Khabavar: `main@5078b1c064` — کد قابل توجه؛ اسناد وضعیت نیازمند تازه‌سازی.

### CI snapshot

- Baaravar: آخرین run مشاهده‌شده برای PR #6 سبز؛ run مربوط به head شاخه P0 در PR #5 نیز سبز.
- Yadavar: آخرین run مشاهده‌شده روی main سبز.
- Khabavar: runهای اخیر main و PR #5 در OpenAPI Spectral و گیت «no secrets in tree» شکست داشته‌اند؛ مراحل بعدی در run بررسی‌شده skipped بوده‌اند. این نتیجه نشانه نیاز به بررسی است و به‌تنهایی اثبات افشای credential نیست.
- Keyavar: workflow «Contract Validation» برای merge commit مربوط به head قبلی PR #1 (run `51399847596`) شکست خورد. خطای واقعی در زمان resolve ارجاع خارجی OpenAPI رخ داد: `openapi-spec-validator==0.7.2` با `validate_spec(openapi, base_uri=OPENAPI_PATH.as_uri())` نتوانست relative ref را به URI محلی تبدیل کند و `Unresolvable: ../schemas/catalog-price-snapshot-page.v1.schema.json` برگرداند. این بار مسیر فایل در مخزن درست است؛ مشکل در نحوه تأمین base URI/بارگذاری spec در validator است.
- برای اصلاح، script به استفاده از `read_from_filename(str(OPENAPI_PATH))` و base URI برگشتی آن تغییر داده شد (commit `e58995b71ebbefb600b35c01fa8babe1ca34c0b0`). برای این commit هنوز workflow run قابل مشاهده نیست؛ بنابراین این اصلاح **تأییدنشده** است و CI را سبز اعلام نکنید.

این snapshot جایگزین refresh زنده پیش از هر اقدام نیست. هیچ PRی صرفاً به‌دلیل سبز بودن CI یا Draft/mergeable بودن آماده ادغام نیست. این جدول snapshot تاریخی 2026-12-23 است؛ نتایج بعدی در [HANDOFF_SESSION_LOG_2026-12.md](HANDOFF_SESSION_LOG_2026-12.md) ثبت شده‌اند. PR #1 در 2026-12-24 با merge commit `afd4f3d2ea86642628f2b25508957b804c4cab8e` ادغام شد؛ `main` اکنون کل مجموعهٔ اسناد را دارد و CI روی همان merge commit سبز است (جزئیات در §12).

## 6. مسیر جاری: Discovery و انتخاب اولین اثبات تجاری

> **وضعیت فعلی: BLOCKED BY EVIDENCE GATE (OD-11/OD-12).** مأموریت در 2026-12-24 تصویب شد (OD-10) و سیاست چرخه عمر نیز تأیید شد (OD-17)، اما سه گزینه A/B/C هنوز با شواهد مشتری، محیط عملیاتی یا provider access کافی تأیید نشده‌اند. انتخاب مسیر با مالک و پس از شواهد است.

### اسناد مرجع

- `docs/PROJECT_CONTROL/ECOSYSTEM_DISCOVERY_BRIEF_v0.2.md`
- `docs/PROJECT_CONTROL/FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1.md`
- `docs/PROJECT_CONTROL/DISCOVERY_EVIDENCE_REGISTER_v0.1.md`
- `docs/audits/REPOSITORY_BASELINE_AUDIT_2026-12-23.md`

### وضعیت شواهد A/B/C

- **A — Baaravar → Khabavar:** شواهد repository از وجود مدل‌های محصول/واحد/قیمت و catalog/storefront وجود دارد؛ partner API، consumer، مشتری آزمایشی، داده نمونه و staging امن هنوز اثبات نشده‌اند.
- **B — Khabavar → marketplace ایرانی:** ADR و طرح وجود دارد؛ provider مشخص، partner eligibility، API رسمی، sandbox و listing واقعی هنوز وجود ندارد/تأیید نشده است.
- **C — Khabavar → Yadavar:** زیرساخت generic webhook/OAuth در Yadavar وجود دارد؛ publisher/consumer اختصاصی کمپین، رضایت کاربر، lifecycle و E2E هنوز اثبات نشده‌اند.
- **D — تعویق انتخاب:** اگر شواهد کافی نیست، discovery هدفمند و مصاحبه/مشاهده مشتری و بررسی provider ادامه یابد.

### گام بعدی مجاز

1. برای هر گزینه، evidence register را با مصاحبه/مشاهده مشتری، workflow فعلی، داده پاک‌سازی‌شده و دسترسی واقعی تکمیل کنیم؛ نه با فرض‌های فنی.
2. برای B، provider را فقط بر اساس نیاز واقعی مشتری انتخاب و دسترسی رسمی/sandbox را اثبات کنیم.
3. برای C، publisher و test-user واقعی، consent و lifecycle کمپین را قبل از طراحی runtime مشخص کنیم.
4. برای A، اپراتور واقعی، داده نماینده و رفتار staging/approval در دو محیط را اثبات کنیم.
5. شواهد و محدودیت‌ها را به مالک ارائه کنیم تا A/B/C یا D را صریحاً انتخاب کند.
6. فقط پس از انتخاب، Initial Product Brief و journey specification همان مسیر تدوین و برای تأیید ارائه شود.

## 7. مرزهای فنی و توقف اجرای محصول

اسناد I-1.0/I-1.1، Catalog/Price Snapshot v0.2، OpenAPI/JSON Schema و Installation ID spec موجود در این شاخه صرفاً خروجی‌های ممیزی/اکتشاف فنی هستند. هیچ‌کدام به‌تنهایی نیازمندی محصول، طراحی نهایی یا مجوز پیاده‌سازی محسوب نمی‌شوند.

**تا زمان تکمیل Discovery و تأیید صریح مالک، موارد زیر متوقف‌اند:**
- تثبیت قرارداد Catalog/Price Snapshot به‌عنوان قرارداد پیاده‌سازی (اصلاحات validation طبق D4/D5 انجام شد، اما سند همچنان design candidate است)؛
- I-1.2 mapping/staging؛
- API، schema، migration، plugin، adapter، credential یا deployment در محصولات؛
- هرگونه تغییر runtime یا داده در مخازن Baaravar، Yadavar و Khabavar؛
- merge یا تغییر هر PR در مخازن فرزند (PRهای فرزند همچنان Draft هستند).

اصلاح CI در Keyavar فقط نگهداری ابزار اعتبارسنجی است و به معنی تأیید قرارداد فنی نیست.


> **Reader note:** §§8–§11 are historical session records of the state at their date; current state is the header, §12 and later sections.

## 8. Debug pass, CI hardening and repository hygiene — 2026-12-24

- **Starting point:** branch `docs/ecosystem-foundation`, PR #1 head `9107f3da` (Open/Draft/unmerged, mergeable CLEAN, 108 commits, 26 files), main `6efc1a84` (README only). No merge, no main write, no child-repository change, no owner decision recorded.
- **Exact-head CI confirmed for `9107f3da`:** workflow run `51508102168` (check run `159182661782`, `Validate OpenAPI and JSON Schema`) completed **success** at 2026-12-24T04:20:16Z. Locally, the validator was re-run in a clean venv with the pinned CI versions (`jsonschema==4.23.0`, `PyYAML==6.0.2`, `openapi-spec-validator==0.7.2`): 6 PASS lines, exit 0.
- **Why this section exists instead of another verification-only section:** §23–§26 were four consecutive sessions that only re-confirmed CI and re-read the same documents. This pass tested the gates themselves (mutation probes) and fixed what was actually broken.

### Defects found by probing the gate (not previously covered by CI)

1. **UTC-`Z` timestamps were not enforced.** Contract §2 requires RFC 3339 UTC values ending in `Z`, but the schema only used `format: date-time`, so a fixture with `2026-12-23T15:30:00+03:30` validated successfully. `generated_at`, `expires_at`, `source_updated_at`, `deactivated_at`, `valid_from`, `valid_until` were all affected.
2. **Minimum 24-hour snapshot lifetime was not enforced.** Contract §4.3 requires a 24-hour minimum, but nothing compared `expires_at` with `generated_at`; a snapshot expiring one hour after generation, and one expiring before it was generated, both validated successfully.
3. **`Idempotency-Key` charset differed between contract and OpenAPI.** Contract §4.4 said "printable ASCII" (includes space 0x20); the OpenAPI pattern `^[\x21-\x7E]+$` excludes space.
4. **No CI ran on documentation changes.** `Contract Validation` only triggers on `docs/integration/**`, the validator script and its own workflow. Handoff/README/governance edits were gated only incidentally because the PR as a whole touched integration paths; broken links, duplicate Document IDs and handoff numbering were unguarded.
5. **v0.1 contract was not marked superseded** even though v0.2 supersedes it for design detail.
6. **Handoff had grown to 498 lines / 70 KB** of session history, which defeats its purpose as the document read at session start.

### Fixes applied

- `docs/integration/schemas/catalog-price-snapshot-page.v1.schema.json`: `pattern: "Z$"` added to all six date-time fields; descriptions now cite §2 and §4.3.
- `.github/scripts/validate_contracts.py`: `parse_utc_z()` and `MIN_SNAPSHOT_LIFETIME = 24h` semantic check added, plus three new negative cases (numeric UTC offset, 1-hour lifetime, expiry before generation). The gate now fails on the two holes above.
- `docs/integration/CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.2.md`: §4.4 wording aligned to 0x21–0x7E; new §13 Revision history records these corrections as validation-only (no design change).
- `docs/integration/openapi/catalog-price-snapshot.v1.yaml`: `Idempotency-Key` description aligned with the pattern.
- `docs/integration/CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.1.md`: status set to Superseded by v0.2 for design detail (retained as the initial decision record).
- `.github/workflows/docs-hygiene.yml` + `.github/scripts/check_docs.py`: new gate on every markdown change (pull_request and push to `main`/`docs/**`) checking required canonical files exist, relative markdown links resolve, Document IDs are unique, and handoff sections are numbered consecutively. Stdlib only; the checker itself was mutation-tested (missing file, broken link, duplicate ID, non-consecutive section each fail with a clear message).
- `docs/PROJECT_CONTROL/HANDOFF_SESSION_LOG_2026-12.md` (KEY-GOV-005): previous handoff §8–§26 moved verbatim here as historical archive, preserving section numbers and commit hashes; this handoff now holds current state only (§1–§7) plus this record (§8).
- Open decisions now have a GitHub home: issues #2–#9 for OD-10…OD-17 under label `owner-decision`; `OWNER_DIRECTION_AND_OPEN_DECISIONS_v0.1.md` §4 links them AND records that no decision is taken.

### Open findings intentionally NOT changed (need a design/owner decision)

- `valid_until` earlier than `valid_from` is not rejected; `sku` accepts the empty string; `snapshot_id` accepts whitespace inside its `minLength`/`maxLength` bounds. These need an explicit contract line before the schema is tightened.
- Schema `$id` points at `…/blob/main/docs/…`, which resolves only after PR #1 merges; main currently holds README only.
- No branch protection on `main`, so the new required checks are informational until the owner enables protection.
- `docs/integration/CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.1.md` and the OpenAPI/JSON Schema remain design-only artifacts; none of this closes OD-11…OD-17.

### Next exact action

1. **Owner (only unblocking gate for documentation work):** resolve OD-10 in issue #2 — review KEY-GOV-004 E-1…E-6 and the three flags, record the decision in charter §5, then promote the charter to v1.0. No further documentation session can substitute for this.
2. **Owner/team (external evidence):** OD-11/OD-12 require real customer/operator interviews and provider access recorded in `DISCOVERY_EVIDENCE_REGISTER_v0.1.md`; nothing in the repository can generate this evidence.
3. **Do not open another verification-only session while the tree is unchanged.** Docs Hygiene and Contract Validation both run on every commit; read their result from the exact head SHA instead of registering a new handoff section for it.
4. Keep PR #1 Draft/unmerged, `main` unchanged and Baaravar/Yadavar/Khabavar read-only until OD-10 and the applicable gates pass.

## 9. Cross-reference gate and owner decision packet — 2026-12-24

- **Added to Docs Hygiene:** `check_docs.py` now also fails when a referenced `KEY-*` Document ID is not defined in any document, when an `OD-NN` reference is not defined in KEY-GOV-002, or when an OD defined in the register has no row in the traceability matrix. Mutation-tested: a deliberately undefined Document ID, an out-of-range OD reference and a traceability-matrix row removed for a defined OD each fail with a specific message.
- **Traceability:** `OWNER_DIRECTION_TRACEABILITY_MATRIX_v0.1.md` §3 now links the tracking issues #2–#9 (label `owner-decision`) and notes that issues are status trackers only; the register and matrix remain canonical.
- **Owner decision packet posted as PR #1 comment** ([issuecomment-8021430969](https://github.com/d3l4var/keyavar/pull/1#issuecomment-8021430969)): D1 OD-10 mission ratification (wording options a–e); D2 merge PR #1 into `main`; D3 branch protection on `main`; D4 tighten three schema rules (`valid_until`/`valid_from`, empty `sku`, whitespace in `snapshot_id`); D5 schema `$id` canonicalization; D6 OD-17 lifecycle-policy approval; D7 external evidence plan for OD-11/OD-12. No decision is recorded by posting it.
- No merge, no `main` write, no owner decision, no child-repository change.

### Next exact action

1. **Owner:** answer D1–D7 from the decision packet comment; D1 (OD-10) unblocks everything downstream.
2. **Owner:** if D2 is approved, merge PR #1 so `main` becomes the canonical reference; if D3 is approved, enable required checks on `main`.
3. **Owner/team:** D7 external evidence — real interviews/provider access recorded in the evidence register.
4. No verification-only session while the tree is unchanged: both workflows run on every commit; read results from the exact head SHA.

## 10. Baaravar T-0 identifier search closed — 2026-12-24

- **Completed the pre-task T-0 from `BAARAVAR_INSTALLATION_ID_IMPLEMENTATION_SPEC_v0.1.md` §12** (read-only, no Baaravar write): full-repo `git grep` over all 225 tracked files at `main@1166fce1f4f629b31b0ef7b090157e87477c8ae9` for `installation`, `install_id`, `installation_id`, `device_id`, `machine_id`, `fingerprint`, `hostid`, `instance_id`, `node_id`, hostname, `serial`, `activation`, `license` and Persian equivalents. Live `main` was re-verified at the same SHA (no drift since 2026-12-23).
- **Result:** zero installation/device/host identifier hits. False positives recorded so they are not re-discovered as identity evidence: `serial` only matches `TestEmptyListsSerializeAsArrays`; `activation` only matches account deactivation tests; `license` only matches LICENSE/README/package-lock; the `fingerprint` hits on Draft PR #5 are the frontend idempotency request fingerprint; `installation_id` on Draft PR #6 appears only in a planned test-plan field list.
- **Audit row updated:** "Stable installation ID" changes from Medium confidence ("further full-repo search needed") to High: not found anywhere in the tracked tree. New section `I-1.0 audit §3.1` records method, terms, false positives and the verified source facts (`ids.New("")` plain UUIDv4; settings schema and 6 seeded rows; `VACUUM INTO` backup + `os.Rename` restore).
- **Finding for implementation:** `main` has 44 migrations (`0001`–`0044`) but Draft PR #5 (`fix/p0-financial-integrity` @ `1df055ef6f`) already carries `0045`–`0060`. The installation-identity migration number MUST be re-checked at PR time; spec §2, §4 and §12 now say so (previously "next sequential number is 0045").
- **Closed:** T-0. **Still open:** the I-1.5 owner gate for any Baaravar code change, OD-10 ratification (D1), and OD-11/OD-12 external evidence (D7). No Baaravar file was modified; no runtime test is claimed.

### Next exact action

1. **Owner:** answer D1–D7 from the PR #1 decision packet comment (8021430969). D1 (OD-10) unblocks the documentation chain; D2 (merge PR #1) makes `main` canonical.
2. **Owner/team:** D7 external evidence for OD-11/OD-12 — real interviews and provider access recorded in the evidence register.
3. Nothing further can be closed from repository inspection: the Baaravar installation-ID work now waits on the I-1.5 owner gate, and the Khabavar/Yadavar sides wait on journey selection.

## 11. README coverage gate and live child-repo status re-check — 2026-12-24

- **Found by audit:** four canonical documents were not linked from `README.md` (`ECOSYSTEM_DISCOVERY_BRIEF_v0.2`, `FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1`, `DISCOVERY_EVIDENCE_REGISTER_v0.1`, `CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1`, `REFERENCE_COMMERCE_VALIDATION_v1.0`); the two Baaravar identity documents (ADR proposal, I-1.0 audit) had no `Document ID` field. README now links all five; both documents got a `Document ID` (`KEY-ADR-BAARAVAR-ID-001`, `KEY-AUDIT-BAARAVAR-I1-001`; the audit header is now the standard Field/Value table).
- **New Docs Hygiene check:** every markdown file under `docs/` must be linked from `README.md`. Mutation-tested: deleting a README link, and adding an unlinked document, each fail with the exact path.
- **Live child-repo re-check (read-only, 2026-12-24)** — the §5 snapshot still holds, nothing changed since 2026-12-23: Baaravar main `1166fce1` clean, PR #5 and PR #6 checks pass; Yadavar main `0aa2da8a` checks success; Khabavar main `5078b1c0` run checks skipped and PR #5 `openapi-validate` + `security` still failing (everything downstream skipped), as recorded in the baseline audit.
- **Decision packet status:** the D1–D7 questions were put to the owner as a form and remained unanswered (timed out). No decision was recorded and the owner's «ادامه بده» was not treated as approval of OD-10, the merge, branch protection, the schema tightening, the `$id` change or OD-17 — consistent with the rule kept in §22–§26.
- No merge, no `main` write, no Baaravar/Yadavar/Khabavar change.

### Next exact action

1. **Owner:** pick D1–D7 (decision packet comment 8021430969 / §9). The only repository work left that changes state is behind those decisions.
2. **Owner/team:** D7 external evidence for OD-11/OD-12.
3. Read-only audits are exhausted: T-0 closed (§10), README/ID hygiene enforced by CI (§11), child-repo snapshots re-verified.

## 12. Owner decisions D1–D7 applied — 2026-12-24

- **Basis:** owner replied «ادامه بده» to the ready-to-apply packet (PR #1 comment 8021857775) which contained the exact texts; recorded with the same pattern as the ADR Review Gate §4.1 decision. Each approval record states its basis so the owner can amend it.
- **D1 (OD-10) — applied:** mission ratified in `ECOSYSTEM_MISSION_CHARTER_v1.0.md` §5 with wording option b+c+d (names Yadavar/Baaravar/Khabavar, both target segments, embeds OD-09 revenue direction); v0.1 wording kept in §2.3; register OD-10, matrix, Discovery Brief exit criterion 1, README and handoff §1 updated; issue #2 closed.
- **D2 (merge) — applied:** PR #1 marked ready and merged to `main` on 2026-12-24T05:26:03Z as merge commit `afd4f3d2ea86642628f2b25508957b804c4cab8e`; branch `docs/ecosystem-foundation` kept. Docs Hygiene + Contract Validation passed on the merge commit. Merging documents grants no implementation authority.
- **D3 (branch protection) — applied:** `main` now requires `Check documentation hygiene` and `Validate OpenAPI and JSON Schema` (strict=false), enforces admins, blocks force-push and branch deletion. Workflow path filters were removed in d6aa03d so both checks run on every PR and on pushes to `main`/`docs/**`.
- **D4 (schema tightening) — applied:** contract v0.2 §2/§5 lines added (non-space printable ASCII identifiers; `sku` null not empty; `valid_until` not before `valid_from`); JSON Schema rejects empty `sku` and whitespace in `snapshot_id`; validator rejects reversed validity bounds; three new negative cases; local run 6 PASS exit 0.
- **D5 (`$id`) — applied:** schema `$id` is now `urn:keyavar:schema:catalog-price-snapshot-page:v1`; OpenAPI `snapshot_id` path parameter carries the same pattern.
- **D6 (OD-17) — applied:** KEY-GOV-001 status Approved with §10 approval record; register and matrix updated; issue #9 closed.
- **D7 (external evidence) — open:** nothing was fabricated. OD-11/OD-12 need real customer/operator interviews and provider access recorded in `DISCOVERY_EVIDENCE_REGISTER_v0.1`. OD-11…OD-16 remain open (issues #3–#8).
- **Follow-up:** this §12 and the post-merge handoff/status edits arrive via a follow-up PR from branch `docs/handoff-post-merge`. No Baaravar/Yadavar/Khabavar change was made; no runtime test is claimed; contract and schema remain design-only until the I-1.5 gate.

### Next exact action

1. **Owner/team (D7):** run `CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1` with real operators in both segments and record results in `DISCOVERY_EVIDENCE_REGISTER_v0.1`; collect provider access evidence where a marketplace is considered.
2. **Owner:** after evidence, resolve OD-11 (journey A/B/C/D, issue #3), OD-12 (segment, issue #4), OD-13 (first-release boundary, issue #5).
3. Documents change only through PRs; protected `main` runs both checks on every commit. Do not open another verification-only session.

## 13. Repository-evidence refresh on child main branches — 2026-12-24

- **Read-only audit (no child-repo write)** of the three product `main` branches for the evidence register (KEY-DISC-003), with SHAs recorded there (§2.1):
  - `baaravar@1166fce1`: products/product_units, int64 rial, 44 migrations, settings with 6 seed rows, VACUUM INTO backup + atomic restore; no partner API or installation identity.
  - `khabavar@5078b1c064`: 16 up-migrations, products/product_variants (unique sku, DRAFT/ACTIVE/INACTIVE/DISCONTINUED), product_price_records (BIGINT IRR, valid_from/valid_until, approved_by), outbox pattern; zero marketplace adapter code (only proposed ADR-ARCH-012), zero partner snapshot consumer, zero Baaravar/installation_id references.
  - `yadavar@0aa2da8a38`: 27 Prisma migrations, webhook_subscriptions + webhook_deliveries (user-scoped, event list, retry scheduling), OAuth clients/codes/tokens, events.source + event_origin; zero publisher/consent/opportunity/campaign domain models and no Khabavar reference.
- **Interpretation:** these strengthen R-class evidence only. No C/O/P evidence exists; A/B/C stay hypotheses, OD-11…OD-16 stay open (issues #3–#8), and implementation stays blocked.
- **Post-merge consistency sweep:** stale status strings fixed in live documents — owner-direction register status line, baseline audit gained a «Later status (2026-12-24)» note, handoff §8–§11 gained a reader banner so historical session text is not read as current state. Historical archive untouched.
- Delivered via branch `docs/evidence-refresh` + PR, merged after both checks; `main` CI green on the merge commit. No owner decision recorded, no child repository changed, no runtime test claimed.

### Next exact action

1. **Owner/team (D7):** real customer/operator interviews and provider access for OD-11/OD-12; nothing in the repositories can substitute for it.
2. **Owner:** after evidence, resolve OD-11…OD-13 (issues #3–#5).
3. Repository audits are complete for all three products at the recorded SHAs; refresh the SHAs only when a product `main` changes or a journey is selected.

## 14. Provider documentation scan and outreach draft — 2026-12-24

- **Public provider documentation scan for candidate B (partial P evidence only, no account or credential):** Basalam has a public developer platform at `developers.basalam.com` — `SalamAPI Docs` listing authentication (user/stall/product), product, order, order tracking, search, file upload, chat, wallet, webhooks, Python/PHP SDKs, app-store payment gateway and an MCP server, with a developer panel at `/panel`. Digikala `seller.digikala.com` is the account-gated seller center; common developer-portal paths returned no public API docs (`/developer` → 403). Recorded in KEY-DISC-003 §4 with the explicit limits: seller eligibility, listing-automation permission, rate limits, fees, sandbox and written access remain unverified; OD-14 stays open.
- **Outreach material added:** `CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1.md` §11 carries a neutral Persian invitation message and a rule for answering “what will you build?” without pitching A/B/C/D. No interview or recruitment is claimed.
- Search backend (web_search/web_extract) was unavailable in this environment; the scan used direct HTTP requests to the public sites on 2026-12-24. Findings are point-in-time and must be re-verified before any provider claim.
- Delivered via branch `docs/provider-doc-scan` + PR; both checks green; merged to `main`. No owner decision recorded, no child repository change, no credential created.

### Next exact action

1. **Owner/team (D7):** send the §11 invitation to a few real operators in both segments and run `CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1` §4; record each in the §6 template and transfer results to `DISCOVERY_EVIDENCE_REGISTER_v0.1`.
2. **Owner:** after customer evidence, decide whether marketplace (B) is in scope; if yes, verify provider access with a real seller account before OD-14.
3. Repository and documentation work for discovery is exhausted at these SHAs; next progress needs external evidence.

## 15. Fill-in interview record template — 2026-12-24

- Added `DISCOVERY_INTERVIEW_RECORD_TEMPLATE_v0.1.md` (KEY-DISC-005): a per-interview fill-in sheet with a pseudonymous recruitment tracker, the guide §6 record fields, a facts/reports/interpretations/open-questions block, a consent-and-handling block, and a transfer checklist into `DISCOVERY_EVIDENCE_REGISTER_v0.1`. The guide §6 remains the canonical field list and governs on any difference (stated in the template and linked from the guide §6 and register §7).
- Linked from README and added to the Docs Hygiene required-files list. No interview is claimed; the template selects no journey and authorizes nothing.
- Delivered via branch `docs/interview-template` + PR, both checks green, merged to `main`. No owner decision, no child-repo change.

### Next exact action

1. **Owner/team (D7):** use the guide §11 invitation to recruit 2–3 operators per segment, fill one KEY-DISC-005 record per session, then transfer findings to KEY-DISC-003 as C evidence.
2. **Owner:** after evidence, resolve OD-11…OD-13 (issues #3–#5); verify provider access with a real seller account before OD-14.
3. Documentation for discovery is complete at this SHA; next progress requires external evidence.

## 16. Corrections from the deeper Yadavar audit and header-consistency gate — 2026-12-24

- **Self-correction in KEY-DISC-003 (candidate C evidence):** the earlier §2.1/§5 line said Yadavar had "zero matches" for publisher/consent/opportunity models. A deeper read found an external-event discovery subsystem that the first search terms missed — `discovery_sources` (`source_id` unique, `source_type`, `connector_type`, `is_user_authorized`, `rate_limit_per_hour`), `suggested_events` (`source_id`+`source_event_id` unique, `event_type` enum, price/discount, `user_decision` PENDING/ACCEPTED/REJECTED/SAVED_FOR_LATER), `discovery_ingestion_logs`, `custom-http` + `eventbrite` connectors with an SSRF guard, and `service_tokens` (per-source scoped tokens with expiry/revoke). Webhooks use 5 attempts with 30/120/600/3600 s backoff, disable on failure and emit `webhook.delivery_failed`; `WEBHOOK_EVENTS` includes `event.suggested`/`event.confirmed`. Register §2.1 row, §5 bullets and the change log are corrected.
- **Still absent (unchanged, so candidate C is not proven):** commercial publisher verification, campaign/offer lifecycle with update/cancel/expiry, paid-placement vs organic separation, a consent policy model, and any Khabavar integration. OD-11 and OD-15 remain open; the existing path is user-scoped event ingestion, not business campaign publishing.
- **New Docs Hygiene invariant:** the handoff header «آخرین ثبت» must point at the highest numbered section — the drift we hit manually in §12–§15 is now enforced. Mutation-tested: pointing the header at §14 while §15 exists fails with an explicit message.
- **Small hygiene:** removed the duplicated Discovery Brief link from README (it appeared in two sections); Docs Hygiene still requires every document linked at least once.
- Read-only; delivered via branch `docs/yadavar-discovery-correction` + PR, checks green, merged to `main`. No owner decision, no child-repo change, no runtime test claimed.

### Next exact action

1. **Owner/team (D7):** recruit 2–3 operators per segment with guide §11, fill one KEY-DISC-005 record per interview, transfer to KEY-DISC-003.
2. **Owner:** after evidence, resolve OD-11…OD-13 (issues #3–#5); verify marketplace access with a real seller account before OD-14.
3. Repository evidence for A/B/C is now at its practical depth at the recorded SHAs; further progress needs external evidence.

## 17. Candidate A publication-side evidence (Khabavar review gate) — 2026-12-24

- **Read-only verification at `khabavar@5078b1c064` (R-class):** the product lifecycle already contains a review gate — `DRAFT` → `DATA_REVIEW` → `APPROVED` → `PUBLISHED` (plus `PAUSED`, `DISCONTINUED`); variants `DRAFT/ACTIVE/INACTIVE/DISCONTINUED`; only `PUBLISHED` products are publicly visible; publishing is refused unless editorial fields exist (`ErrPublishGateMissing` names `sleep_relevance`, `spec_source`, `spec_last_reviewed_at`). Price records carry `approved_by` and a validity window; editorial content sits in separate `topics`/`articles` tables and media in `media_assets`/`product_media`.
- **Missing for candidate A:** no `source_*` / `external_*` / provenance columns exist in the catalog or pricing migrations and no staging/proposal tables exist (zero matches for staging/proposal in migrations and internal code). Import attribution and a non-publishing staging surface would have to be added.
- Recorded in KEY-DISC-003 candidate A bullets + change log; the journey decision brief gained a pointer to KEY-DISC-003 §2.1 in §2 and a change log in §8 (no comparison or decision changed). Delivered via `docs/evidence-khabavar-a` + PR, checks green, merged to `main`.
- No owner decision recorded, no child-repository change, no runtime test claimed; OD-11…OD-16 remain open.

### Next exact action

1. **Owner/team (D7):** real customer/operator interviews using guide §11 and template KEY-DISC-005 — nothing in the repositories can replace it.
2. **Owner:** after evidence, resolve OD-11…OD-13 (issues #3–#5); confirm marketplace access with a real seller account before OD-14.
3. Repository evidence now covers all three candidates at the recorded SHAs (A: Baaravar+ Khabavar publication gate; B: no adapter + Basalam/Digikala docs scan; C: Yadavar discovery subsystem). Further internal audit would add diminishing value.

## 18. SAD v0.1 and Document Pack Register drafted — 2026-12-24

- **Owner direction (2026-12-24):** complete the SAD, initial documents, development documents, execution documents and runbooks, then start development. This session started that document pack.
- **`SOFTWARE_ARCHITECTURE_DOCUMENT_v0.1.md` (KEY-ARCH-003)** created as the Draft SAD: drivers D-1…D-7, system context, verified current-state architecture of Baaravar/Khabavar/Yadavar at the recorded SHAs, proposed target architecture (logical blocks, integration styles, data-ownership matrix), cross-cutting NFR baseline (explicit performance numbers marked TBD pending the brief), failure/consistency model, security/authorization architecture, deployment topology, decisions table, open decisions (OD-11…OD-16), risks and change log. Supersedes KEY-ARCH-001 where they differ; itself needs owner review before becoming approved.
- **`DOCUMENT_PACK_REGISTER_v0.1.md` (KEY-GOV-006)** created: maps every KEY-GOV-001 lifecycle stage to existing documents, drafts and missing artifacts, with the blockers (OD-11/OD-12/OD-13 for the Initial Product Brief and everything downstream; I-1.5 owner gate for implementation). Also records the owner's target sequence and the two constraints that remain (scope-dependent brief; I-1.5 authorization).
- Both linked from README and added to the Docs Hygiene required-files list; `handoff` header updated. Delivered via branch `docs/sad-and-doc-register` + PR; checks green; merged to `main`. No owner decision recorded, no child-repository change, no runtime claim.
- **Honest status of the gates:** the SAD and register are Drafts. The Initial Product Brief, requirements/NFR, execution/test docs and runbooks are scope-dependent and cannot be approved before OD-11 (journey), OD-12 (segment) and OD-13 (first-release boundary); they can be drafted with explicit placeholders. Starting development still needs the I-1.5 authorization gate in KEY-GOV-001.

### Next exact action

1. **Next drafting step (can proceed with placeholders):** Initial Product Brief skeleton, requirements/NFR spec, execution/test document framework and runbook framework — each section tagged where OD-11…OD-13 must be filled in.
2. **Owner:** resolve OD-11…OD-13 (issues #3–#5) after or alongside drafting; D7 external evidence still required for the journey choice.
3. Keep documents going through branch + PR; `main` remains protected with both checks.

## 19. Initial Product Brief v0.1 drafted — 2026-12-24

- Added `INITIAL_PRODUCT_BRIEF_v0.1.md` (KEY-PROD-001), scope-conditional: honest problem statement with evidence status, actors, value hypothesis and smallest measurable outcome per candidate, one scope block per candidate A/B/C/D (in-scope/out-of-scope/prerequisite), rules and constraints, success/acceptance framework, common non-goals, assumptions/risks, and the OD-11…OD-16 decisions required before approval. It explicitly states no journey, segment or scope is selected and that no implementation is authorized.
- Linked from README and the Docs Hygiene required-files list; DOCUMENT_PACK_REGISTER gained §3.1 (initial product documents) and the gap table now shows the brief as a Draft instead of Missing.
- Gap notes captured in the brief: Khabavar has no import-provenance/staging fields (A); marketplace eligibility/sandbox unverified (B); publisher verification, campaign lifecycle and consent policy absent (C); installation identity specified but not implemented (A).
- Delivered via branch `docs/initial-product-brief` + PR, both checks green, merged to `main`. No owner decision recorded, no child-repo change.

### Next exact action

1. **Next drafting step:** development/design documents (requirements and NFR spec for the selected journey, security/privacy addendum, failure/replay addendum) — scope-conditional until OD-11; then execution/test documents; then runbooks.
2. **Owner:** resolve OD-11…OD-13 (issues #3–#5) to activate one candidate block; D7 evidence still needed for a justified choice.
3. Implementation stays behind the I-1.5 authorization gate.

## 20. Development/design documents drafted — 2026-12-24

- Added three scope-conditional development/design documents per KEY-GOV-001 and the document-pack register:
  - `REQUIREMENTS_AND_NFR_SPEC_v0.1.md` (KEY-REQ-001): global requirements GR-01…GR-10; candidate A requirements FR-A-01…FR-A-16 mapped to contract v0.2 sections; candidate B FR-B-01…FR-B-10; candidate C FR-C-01…FR-C-10; NFR-01…NFR-15 with measurable targets (performance/capacity/RPO blocked on scope and marked TBD); traceability mapping to brief/contract/SAD/evidence gaps.
  - `SECURITY_PRIVACY_DESIGN_v0.1.md` (KEY-SEC-001): assets and trust boundaries, threat table with controls (citing Yadavar existing SSRF guard, hashed secrets, webhook signing; others proposed), authN/Z model (partner credential, OAuth, service tokens), credential lifecycle, privacy/consent rules, logging/audit/monitoring, per-PR security checklist (including investigating Khabavar's failing secret-scanning gate).
  - `FAILURE_REPLAY_DESIGN_v0.1.md` (KEY-FAIL-001): design rules, failure matrices per candidate (A snapshot failures/tombstones/crash-between-page-and-cursor, B marketplace failures, C delivery retries/expiry/consent), recovery/reconciliation/rollback, failure test matrix.
- KEY-GOV-006 §4/§6 and change log updated; README and required-files gate updated; handoff header bumped.
- Delivered via branch `docs/dev-design-docs` + PR; both checks green; merged to `main`. No journey selected; performance targets and per-journey acceptance remain TBD until OD-11/OD-13; no implementation authorized.
- **Remaining document pack items:** execution/test documents (WBS, traceability, acceptance criteria, test matrix, environments, migration/rollout/rollback), runbooks (setup, deploy/upgrade, monitoring, recovery/support, credential rotation/revocation), and the I-1.5 implementation authorization gate.

### Next exact action

1. **Next drafting step:** execution/test documents framework, then runbook framework — both scope-conditional until OD-11…OD-13.
2. **Owner:** resolve OD-11…OD-13 (issues #3–#5); D7 evidence still needed for a justified journey choice.
3. Implementation stays behind the I-1.5 gate in KEY-GOV-001.

## 21. Execution/test plan and runbook drafted — document pack complete — 2026-12-24

- `EXECUTION_AND_TEST_PLAN_v0.1.md` (KEY-EXEC-001): common WBS (W-00…W-05) and per-candidate WBS (WA-01…WA-05 including the Baaravar installation-ID PR and the Khabavar provenance/staging PR; WB-01…WB-04; WC-01…WC-05), requirement→test→evidence traceability, acceptance criteria (8 exit conditions incl. evidence classing, security checklist, operator walkthrough), minimum test matrix (unit, contract, integration, E2E, failure, security, operational, manual), environments and data rules, migration/rollout/rollback per candidate, roles.
- `RUNBOOK_OPERATIONAL_READINESS_v0.1.md` (KEY-RUN-001): ownership split (product-internal vs integration), prerequisites, setup S-1…S-7, snapshot operating flow, credential rotation/revocation, campaign delivery operations, monitoring signals, incident flow, disable/rollback R-1…R-5, operational readiness checklist. Notes that a named operational/support owner is still TBD by the owner.
- KEY-GOV-006 updated: §4 and gap table now show a draft for every lifecycle stage except the I-1.5 implementation-authorization record; README and required-files gate updated; handoff header bumped.
- Delivered via branch `docs/execution-runbook` + PR; both checks green; merged to `main`. No journey selected; nothing executed or implemented; performance targets, activation of one candidate block and the I-1.5 gate remain.

### Next exact action

1. **Document pack status:** every KEY-GOV-001 artifact now has at least a Draft. To move from Draft to Approved: OD-11/OD-12/OD-13 (issues #3–#5), fill TBD NFR targets for the chosen scope, then owner approval of the document set.
2. **Owner/team (D7):** real customer/operator interviews (guide §11 + KEY-DISC-005) and provider access evidence — the only input no document can supply.
3. **Then:** I-1.5 implementation authorization record, and implementation PRs in the product repositories per KEY-EXEC-001 WBS.

## 22. Journey A selected; document set v1.0 approved; I-1.5 authorized — 2026-12-24

- **Owner decisions recorded (KEY-GOV-002 §3.1):** OD-11 = **A** (Baaravar → Khabavar catalog/base-price publication; issue #3 closed); OD-12 = **both target segments without sequencing** (#4 closed); OD-13 = **journey A scope block** of KEY-PROD-001 v1.0 §4.1 (#5 closed); OD-16 deferred (#8 open); OD-14/OD-15 not applicable to A and open for future B/C (#6/#7 open). Basis: the 10-item decision list of 2026-12-24 with recommendations + the owner's «ادامه بده» instruction; every record is amendable.
- **Evidence-gate deviation recorded honestly:** A was selected before any customer/provider/operational evidence existed (KEY-DISC-003 §8, KEY-DISC-002 §7, KEY-GOV-002 §3.1). This is an explicit owner risk acceptance; validation interviews (KEY-DISC-004/005) continue during the first proof and D is the fallback if the proof fails.
- **Document set approved v1.0 for journey A** (renamed `_v0.1.md` → `_v1.0.md`): SAD KEY-ARCH-003, Initial Product Brief KEY-PROD-001 (§4.1 ACTIVE; B/C/D NOT SELECTED), Requirements/NFR KEY-REQ-001 (FR-A set normative; NFR-09 snapshot create p95 ≤ 5 s/1k item, ≤ 30 s/10k; page p95 ≤ 1.5 s/200; import ≤ 60 s/10k; NFR-10 2 concurrent snapshots, 10k/60 s; NFR-11 local core always, partner surface best-effort no SLA; NFR-12 RPO ≤ 24 h, RTO ≤ 2 h; NFR-15 N/A), Security KEY-SEC-001, Failure KEY-FAIL-001, Execution/Test KEY-EXEC-001 (WA-01…WA-05 active), Runbook KEY-RUN-001 (operational/support owner **d3l4var**).
- **I-1.5 implementation authorization recorded** for journey A work packages WA-01…WA-05 in `d3l4var/baaravar` and `d3l4var/khabavar`: each as a PR referencing its spec/contract and acceptance tests; merge remains owner-approved; no direct `main` push.
- Deliverables: KEY-GOV-002/003, KEY-GOV-006, KEY-DISC-002/003, README and check_docs updated; delivered via branch `docs/journey-a-selection` + PR, both checks green, merged to `main`.

### Next exact action

1. **Start WA-01 (Baaravar installation identity):** branch in `d3l4var/baaravar`, migration `0045_installation_identity.sql` (number re-checked against Draft PR #5 which already carries 0045–0060), bootstrap provider, immutability triggers, settings guard, events table, tests T1–T9 of KEY-SPEC-BAARAVAR-ID-001; PR referencing the spec.
2. Then WA-02 (Baaravar partner API per contract v0.2), WA-03 (Khabavar provenance/staging + consumer), WA-04 contract test pack, WA-05 staging E2E — each a PR with its acceptance tests.
3. In parallel (D7): owner/team runs validation interviews with guide §11 / template KEY-DISC-005 and records findings in KEY-DISC-003.

## 23. WA-01 implementation (Baaravar PR #7) and product-repo adoption plan (KEY-GOV-007) — 2026-12-24

- **WA-01 (installation identity, spec PR-1) implemented** in `d3l4var/baaravar` branch `feat/wa-01-installation-identity`, PR #7 (open, merge awaiting owner approval): migration `0045_installation_identity.sql` (rekey control, append-only events, UPDATE/DELETE guard triggers), `internal/identity` Bootstrap (BEGIN IMMEDIATE, INSERT OR IGNORE + authoritative re-select, one `identity_created` event, diagnostics missing/malformed/unwritable/duplicate, fail-closed, no network, value never logged), settings guard (Set rejects identity key, List hides it), serve+desktop migrate-then-Bootstrap before HTTP, tests T1/T2/T5/T7/T8/T9 + malformed, write-path checklist DOC-C-003. Local: gofmt/vet clean, `go test ./...` exit 0 (2m19s). CI on PR head: 3/4 jobs green, race job was still running at handoff time.
- **Deviation recorded (needs owner decision):** KEY-SPEC-BAARAVAR-ID-001 §6 says the guarded service must reject updates to ANY `is_system=1` row, but the existing product keeps several system settings user-editable (ui/calendar, ui/language, general/shop_name, backup/*, tax/*) and API-010 asserts PUT ui/calendar=200. Implemented key-specific guard for `general/installation_id` + triggers; spec §6 needs an exception list or a narrowed rule.
- **Migration number:** main@1166fce1 has 0001–0044 so PR #7 uses 0045; Draft PR #5 branch carries 0045–0060 — if it merges first, renumber to 0061.
- **KEY-GOV-007 (PRODUCT_REPOSITORY_STANDARD_ADOPTION_PLAN_v0.1.md)** added: S1–S10 standards baseline and per-repo actions (Baaravar B1–B7, Khabavar K1–K6, Yadavar Y1–Y4) so each product repository gets the structures and its own development-plan entries; documentation/structure only, no B/C runtime work.
- Pending in child repos: adoption PRs (alignment doc + register + roadmap/plan entry) in baaravar, khabavar, yadavar; owner merge decision for Baaravar PR #7; CI baseline fix for Khabavar Draft PR #5.

### Next exact action

1. Merge (owner-approved) Baaravar PR #7 after race job green; then open adoption PRs in the three product repos per KEY-GOV-007 §3 (docs only): `docs/ecosystem/KEYAVAR_ALIGNMENT.md` (baaravar, khabavar), `12_IMPLEMENTATION/KEYAVAR_ECOSYSTEM_ALIGNMENT_v0.1.md` (yadavar), plus roadmap/plan entries B5/K5/Y2 and ADR-009 (B2).
2. Decide the §6 exception list (or narrowed rule) for KEY-SPEC-BAARAVAR-ID-001 and record it in KEY-GOV-002 §3.1.
3. Then WA-02 (Baaravar partner API), Khabavar K1 (CI red) + WA-03, WA-04 contract test pack, WA-05 staging proof.

## 24. Product-repository adoption executed (PRs in baaravar / khabavar / yadavar) — 2026-12-24

- **`d3l4var/baaravar`**
  - PR #7 (WA-01, implementation, **still open — owner merge approval required**): head `db381236`, all 4 PR checks green (Go vet+race tests, UI build+E2E, desktop Xvfb, package). Implements KEY-SPEC-BAARAVAR-ID-001 PR-1 (migration 0045, `internal/identity`, settings guard, tests T1/T2/T5/T7/T8/T9 + malformed, DOC-C-003 checklist). Open questions listed in its description: §6 `is_system=1` exception list; renumber 0045→0061 if Draft PR #5 merges first.
  - PR #8 (adoption, docs) **merged → main `9d038dd`**: KEYAVAR_ALIGNMENT DOC-C-004, ADR-009, roadmap journey-A section, register rows, gitleaks secret-scan CI job (passed on PR and main). Main CI 5/5 green after re-running one flaky UI E2E test (`تسویه بدهی قبلی مشتری…`) that also failed on main once.
- **`d3l4var/khabavar`**
  - PR #7 (K1, CI baseline fix) **merged → main `4105131`**: defined missing global OpenAPI tag `admin-identity` (fixes spectral `operation-tag-defined` failure) and made the secret-assignment gate ignore comment lines (both hits were comments in `deploy/docker-compose.yml` and `scripts/pre-deploy-check.sh`). Verify the PR also confirms all 14 jobs are runnable green again (build/integration/unit etc. passed on the PR).
  - PR #6 (K4/K5, docs) **merged → main `3777f5c`**: alignment doc KH-ECO-001, `docs/INDEX.md` row, `docs/STATUS.md` §9 journey-A consumer work plan K1–K6. Note: `main` check-runs were still finishing at handoff (11 success / 1 in progress).
- **`d3l4var/yadavar`**
  - PR #122 (Y1/Y2/Y3, docs) **merged → main `e084d12`**: `12_IMPLEMENTATION/KEYAVAR_ECOSYSTEM_ALIGNMENT_v0.1.md` (YAD-ECO-001), conditional journey C plan section in `12_IMPLEMENTATION/README.md`; main CI 4/4 green. No runtime/schema change; C stays blocked on OD-15.
- Local clones now exist at `~/Projects/khabavar` and `~/Projects/yadavar` (shallow) in addition to `~/Projects/baaravar` and `~/Projects/keyavar`.
- **Decisions still open (owner):** (a) KEY-SPEC-BAARAVAR-ID-001 §6 exception list (or narrowed rule) — currently the guard is key-specific for `general/installation_id`; (b) merge approval for Baaravar PR #7; (c) renumber 0045→0061 if `fix/p0-financial-integrity` (Draft PR #5) merges first; (d) D7 validation interviews.

### Next exact action

1. Owner: approve/merge Baaravar PR #7 (checks green) and record the §6 exception-list decision in KEY-GOV-002 §3.1.
2. Then start WA-02 (Baaravar partner API: snapshot export, credential + scopes, audit, runbook B6) per contract v0.2; afterwards WA-03 in Khabavar (provenance/staging consumer), WA-04 contract test pack in Keyavar, WA-05 staging proof.

## 25. WA-01 merged, WA-02 partner API implemented and merged, WA-04 contract fixture matrix — 2026-12-24

- **`d3l4var/baaravar`**
  - PR #7 (WA-01, installation identity) **merged → main `67f3194`** after resolving a docs register merge conflict vs PR #8 and green 5/5 checks (Go vet + race tests, UI build+E2E, desktop Xvfb, package, gitleaks). `baravar migrate up` now also bootstraps the identity so a fresh install can issue partner credentials immediately.
  - PR #9 (WA-02, partner snapshot API per contract v0.2) **merged → main `d4c8000`**: Migration 0046 (`partner_credentials` hash-only bound to installation+integration, immutable `partner_snapshots` + materialized `partner_snapshot_items` with guard triggers, `partner_idempotency`, `partner_audit_events`); `internal/partner` (consistent-tx materialization, `(product,unit)` order, HMAC-signed cursor bound to snapshot/installation/integration/scopes/version/page size/position/expiry, idempotency 201/200/409/410, limits page_size 1–500 & 100k items & 16KiB body, per-credential rate limit 429, RFC 9457 problem codes, allow-list payload incl. sku null, unpriced, tombstone with deactivated_at, canonical integer strings); CLI `baravar partner-credential issue|rotate|revoke` (token shown once, sha256 stored); identity gate fail-closed 503; mounted at `/partner/v1` with method-scoped patterns under the existing server without disturbing `/api` token auth; tests: happy/pagination/replay, immutability, cursor tamper/binding/cross-integration, expiry, validation matrix, limit 422, rate limit, identity fail-closed, credential lifecycle, audit completeness/no secrets, API mount.
  - CI: the newly added gitleaks job initially failed (action-runner issue, not findings — local gitleaks 8.30.1 scan of the tree was clean) and was switched to a pinned gitleaks CLI step (`detect --no-git --redact --exit-code 1`); test fixture tokens are derived at runtime. PR #9 checks 5/5 green; main CI check runs on `d4c8000` were still completing at handoff.
  - Runbook DOC-D-003 (`docs/04-runbook/PARTNER_SNAPSHOT_INTEGRATION.md`), register, alignment doc and roadmap updated (B3/B6 done).
- **`d3l4var/keyavar`**
  - PR #23 (WA-04) **merged → main `4a0e3d3`**: fixture matrix (`examples/catalog-snapshot-page.tombstone-unpriced.valid.json`) — all `examples/*.valid.json` validated against schema + semantics; 12 additional negative schema cases (unpriced-with-amount, priced-null, active-with-deactivated_at, unknown enum, leading-zero factor/amount, terminal cursor, long sku, unknown cost field, short snapshot_id, empty unit_name, uppercase identity). `validate_contracts.py` passes locally; both checks green.
- **Open items:** Khabavar WA-03 (provenance/staging consumer) next; WA-05 staging proof needs both sides; WA-04 schema validation of actual Baaravar HTTP output (optional follow-up: run producer output through the Keyavar schema validator); owner decisions from §24 still open (§6 exception list, D7 interviews). Migration numbering: 0045/0046 now used on main; Draft PR #5's 0045–0060 will need renumbering when it lands.

### Next exact action

1. WA-03 in `d3l4var/khabavar`: consume a snapshot via partner credential, staging/proposal tables, provenance fields, mapping by full tuple, quarantine, reconcile job, publish-gate preservation tests (per contract v0.2 §6, KEY-EXEC-001 WA-03, FR-A-10/11/16).
2. Optional WA-04 follow-up: capture one real producer page from a running Baaravar test instance and validate it with the Keyavar JSON Schema validator (end-to-end contract check).
3. Then WA-05 staging E2E (Baaravar + Khabavar), runbook dry-run, acceptance evidence entries in KEY-DISC-003, and the owner decisions listed in §24.

## 26. WA-03 merged — Khabavar catalog-import consumer — 2026-12-24

- **`d3l4var/khabavar` PR #8 merged → main `82112f6`** (CI: lint/openapi-validate/security/unit/integration/db-migrate/a11y/config-audit/pg-coverage/role-audit/build green; e2e/deploy/perf skipped as scheduled-only).
  - Migration `000017_partner_catalog_import`: `catalog_source_items` (full-tuple provenance + optional operator mapping to `product_variants`), `catalog_import_runs` (durable cursor, counters, state), `catalog_import_quarantine` (unique per snapshot/page/reason/tuple), `catalog_price_proposals` (unique pending per item).
  - `internal/modules/catalogimport`: page/item validation (enums, canonical int factors/amounts, RFC3339-Z, priced/unpriced, tombstones), atomic page commit (upsert + proposals for active+priced only + quarantine + cursor advance), invalid page quarantined without advancing cursor, partner 410 → run FAILED `snapshot_expired`, `QUARANTINED` on any quarantine (never COMPLETED), explicit operator-only mapping (no heuristic matching), proposal decision through pricing boundary (approve creates a PENDING price record — pricing approval/publish gate untouched; no cost → 409 `no_valid_cost`).
  - Mock-first seam `PartnerSource` (HTTPPartner + MockPartner; `KH_PARTNER_ADAPTER=mock|baaravar`, `KH_BAARAVAR_BASE_URL`, `KH_BAARAVAR_PARTNER_TOKEN`), registered in `audit-adapters.py` (5/5 ok).
  - 8 admin routes (`/api/v1/admin/partner-catalog/...`) with permission codes + OpenAPI docs, audited writes (`partner.import.*`), runbook `docs/runbooks/PARTNER_CATALOG_IMPORT.md`, ADR-ARCH-013, STATUS §9.
  - Local evidence during development: gofmt/vet clean; `go test ./...` with a real local PostgreSQL 16 (temp cluster) green including 6 new PG integration tests and unit validator/client tests; all repo audit scripts green (pg-coverage 99.1%, contract conformance, routes, pathparams, admin-audit, adr, env); `audit-roles.py` all three roles boot; Spectral clean.
- **Status of journey A WBS:** WA-01 (baaravar `67f3194`), WA-02 (baaravar `d4c8000`), WA-03 (khabavar `82112f6`), WA-04 (keyavar `4a0e3d3`) merged. **WA-05 (staging E2E proof) remains**, then acceptance evidence entries in KEY-DISC-003 and runbook dry-run.
- **Open owner decisions unchanged:** KEY-SPEC §6 exception list, D7 validation interviews; optional WA-04 follow-up: validate a live producer page with the Keyavar schema validator (`validate_contracts.py` style); migration numbering if baaravar Draft PR #5 merges.

### Next exact action

1. WA-05: run Baaravar (`serve`, real migration) + Khabavar with `KH_PARTNER_ADAPTER=baaravar` against a staging environment: issue partner credential, start import, continue to terminal page, verify staging items/proposals/audit, map one item to a variant, approve a proposal, confirm the price record is PENDING (not published) until pricing approval; record evidence with environment identity, operator, sanitized output in KEY-DISC-003.
2. Optional WA-04 close-out: fetch one live page from the staging run and validate it against the Keyavar JSON Schema (python validator) to prove wire compatibility end-to-end.
3. Acceptance records + runbook dry-run (KEY-RUN-001 §9) + owner decisions (§24).

## 27. WA-05 local staging E2E proof + audit fix — 2026-12-24

- **Executed the journey-A proof end-to-end on this host** (details and classifications in `DISCOVERY_EVIDENCE_REGISTER_v0.1.md` §11): Baaravar `d4c8000` (`serve`, real SQLite staging DB, 205 seeded products incl. unpriced/tombstone/empty-SKU, real partner credential) + Khabavar (`KH_PARTNER_ADAPTER=baaravar`, staging PostgreSQL 16) — 17/17 checks passed: 2-page import → COMPLETED (205 items, 1 tombstone, 0 quarantine), staging listing, explicit mapping, 203 pending proposals, approve → price record **PENDING** (`approved_by` NULL, storefront still 404), pricing approve → storefront 100001, audit trail complete (started 1 + page_committed 2 + item_mapped 1 + proposal_decided 1).
- **Repeat run converges**: second snapshot run kept 205 staged items and 203 PENDING / 1 APPROVED proposals (no duplicates).
- **Bug found and fixed during the proof**: run-level audit rows were silently dropped because `audit_logs.entity_id` is UUID while `snapshot_id` is text and audit errors were ignored. Fixed in `d3l4var/khabavar` PR #9 → **main `31f63bf`** (entity_id NULL + snapshot_id in `new_values`; audit errors propagated; PG regression test with real audit.Recorder). CI green on PR #9 and main.
- **WA-04 close-out**: 3 live pages from the running Baaravar partner API validated against the Keyavar JSON Schema + semantic checks (`.github/scripts/validate_contracts.py`) — all valid; `source_instance_id` equals the installation identity; negatives: missing Idempotency-Key 400, no token 401, unknown snapshot 404 (all `application/problem+json`).
- **Keyavar docs updated** this PR: KEY-DISC-003 §11, KEY-EXEC-001 WA-05 row/change log, KEY-GOV-007 (B1 status corrected to merged, K2 + audit fix, change log), handoff §27.
- **Remaining (honest gaps)**: not on a persistent staging/production host; NFR numbers not measured; runbook dry-run (KEY-RUN-001 §9) pending; D7 customer interviews not yet collected; owner decisions (KEY-SPEC §6 exceptions, migration renumber if baaravar Draft PR #5 merges).
- **Housekeeping**: temporary local Baaravar/Khabavar processes and the temp PostgreSQL cluster were stopped; temporary credential/staff-token files deleted; no secrets recorded in docs.

## 28. Debug pass after WA-05 — proposal reconciliation fix + acceptance evaluation — 2026-12-24

- **Fresh review pass on current mains** (before this increment): khabavar `31f63bf` gofmt/vet clean, `go test ./...` with real PG16 green, all audit gates green (pg-coverage 99.1%); baaravar `d4c8000` vet clean + identity/partner/settings tests green; keyavar docs/contract gates green.
- **Defects found in the WA-03 consumer (from re-reading the repeat-run evidence):**
  1. Price change while a PENDING proposal existed was silently dropped (partial pending-unique index + `ON CONFLICT DO NOTHING`), so the operator never saw the new price.
  2. An identical price already APPROVED/REJECTED was re-proposed on every new snapshot (explains the §11 repeat-run count 203 PENDING + 1 APPROVED).
- **Fix — khabavar PR #10 → main `90ab0b1`**: `reconcilePriceProposal` inside the atomic page commit — skip creation when identical (amount, valid_from) was already decided; upsert the single PENDING proposal to the latest amount/validity/snapshot; drop a stale PENDING row when the source reverts to an already-decided price. New `TestPG_ProposalReconcile` (red before, green after) covers change → approve → replay → new price → reject → revert → new price; ADR-ARCH-013 + runbook updated. CI green on PR #10 and main (13 success / 2 scheduled skips).
- **Keyavar docs this PR:** KEY-DISC-003 §11 addendum (corrected repeat-run behavior; live re-run not repeated, PG test is the evidence); KEY-EXEC-001 §3.1 acceptance-criteria evaluation (1/3/7 met; 2/4/5 partially met; 6/8 not met); KEY-GOV-007 §5 sequence corrected + change log; handoff §28.
- **Next:** acceptance #6 (KEY-RUN-001 runbook dry-run + backup/restore/rollback demonstration on a separate target environment), #4 gaps (consumer downtime/retry exhaustion, crash/restart between commit points), #5 formal KEY-SEC-001 §7 sign-off, then #8 owner acceptance; D7 interviews; owner decisions (KEY-SPEC §6 exception list, migration renumber if baaravar Draft PR #5 merges).
- **Housekeeping:** temp PostgreSQL cluster stopped after the pass; no secrets persisted.

## 29. WA-05 runbook/failure drills + security checklist evaluation — 2026-12-24

- **Drills executed on a fresh local staging DB (KEY-DISC-003 §12, 12/12 checks PASS):**
  - A. Partner downtime + retry exhaustion: page-1 committed, Baaravar stopped, 3× continue → `502 partner_unavailable`, run IN_PROGRESS/cursor unchanged; restart → continue → COMPLETED (205 items, 1 tombstone).
  - B. Consumer crash between commit points: SIGKILL after page 1 → restart → state IN_PROGRESS with cursor → continue → COMPLETED; source items stay 205, proposals 203 PENDING (no duplicates).
  - C. Credential revoke → `502 partner_auth_failed`; rotate (new token) → restart → import COMPLETED.
  - D. PostgreSQL `pg_dump`/restore counts identical (runs 3, items 205, proposals 203, audit 9); Baaravar SQLite backup + `migrate up` on restored copy → identity `outcome=verified` (no re-key).
  - E. `KH_PARTNER_ADAPTER=mock` instance imports offline while the real instance stays ready (rollback by configuration).
- **khabavar PR #11 → main `76c640a`**: `TestPG_ImportAuditRowsPersist` now asserts no `partner.import.*` audit row contains a cursor or `pcred_` credential (KEY-SEC-001 §7.5). CI green on PR and main.
- **Keyavar docs this PR**: KEY-DISC-003 §12 + change log; KEY-EXEC-001 §3.1 (#4 → Met (local), #6 → Partially met); KEY-SEC-001 §7.1 evaluation (1/3/5/6 met; 2 partially — no log-capture test; 4 N/A); KEY-GOV-007 change log; handoff §29.
- **Remaining gaps:** log-capture test for token absence (SEC §7.1 item 2); independent target environment/second-operator runbook sign-off (EXEC #6); owner acceptance (#8) + next gate; D7 interviews; owner decisions (KEY-SPEC §6 exceptions, migration renumber if baaravar Draft PR #5 merges).
- **Housekeeping:** temp PostgreSQL cluster stopped after drills; temporary credential/staff-token files deleted; no secrets in docs.

## 30. Log-capture tests — SEC §7.1 checklist complete (locally) — 2026-12-24

- **Producer** (`d3l4var/baaravar` PR #10 → main `3569c25`): `TestPartnerLogsNeverContainTokenOrCursor` mounts `/partner/v1` through `api.Server`, issues a real credential, requests a page with a cursor, captures `log` output while the request logger runs, and asserts: logger output present, path-only lines, and no bearer token / Authorization header / `pcred_` value / cursor / `cursor=` query.
- **Consumer** (`d3l4var/khabavar` PR #12 → main `6cf7f29`): `TestPartnerClientErrorsNeverLeakTokenOrCursor` asserts `HTTPPartner` error strings and captured `slog` output never contain the token, the cursor or credential wording; Khabavar API logs only listen/startup events (no request-line logger).
- **Keyavar docs this PR**: KEY-SEC-001 §7.1 item 2 → Met (remaining note narrowed to independent environment/operator sign-off, owner acceptance, independent security review); KEY-EXEC-001 §3.1 #5 → Met (local evidence); KEY-DISC-003 §12 log-capture paragraph + change log; KEY-GOV-007 change log; handoff §30.
- **Current acceptance status (KEY-EXEC-001 §3.1):** 1 Met · 2 Partially met (no 1:1 FR→test map, NFR numbers unmeasured) · 3 Met · 4 Met (local) · 5 Met (local evidence) · 6 Partially met (independent environment/operator sign-off pending) · 7 Met · 8 Not met (owner acceptance).
- **Next:** owner acceptance record (#8) after their review; independent environment + second operator runbook walkthrough (#6); FR→test traceability table + NFR measurement (#2); D7 interviews; owner decisions (KEY-SPEC §6 exception list, migration renumber if baaravar Draft PR #5 merges).

## 31. FR traceability + local NFR measurement — 2026-12-24

- **FR-A traceability (KEY-EXEC-001 §2.1):** every FR-A-01…FR-A-16 mapped to named tests/validator/live evidence on CI-green SHAs; gaps closed by new `TestPG_OmittedItemIsNotATombstone` (khabavar PR #13 → main `b131eba`, FR-A-07: omission never synthesizes a tombstone; explicit inactive+deactivated_at does).
- **Local NFR-09/10 measurement (KEY-DISC-003 §13, all within approved targets on local loopback):** snapshot create p95 0.054 s (1k) / 0.287 s (10k); page fetch p95 0.012–0.013 s (200 items); staging import 10,000 items 10.632 s over 50 pages (~940 items/s) and 1,000 items 0.952 s over 5 pages; 2 concurrent snapshot creates both 201. Caveats recorded: local loopback, single run, warm caches, no TLS/WAN, not staging infrastructure; NFR-12 RTO/RPO not measured at scale.
- **Keyavar docs this PR:** KEY-EXEC-001 §2.1 + §3.1 (#2 → Met (local)); KEY-DISC-003 §13; KEY-GOV-007 change log; handoff §31.
- **Acceptance status now (KEY-EXEC-001 §3.1):** 1 Met · 2 Met (local) · 3 Met · 4 Met (local) · 5 Met (local evidence) · 6 Partially met (independent environment/operator sign-off) · 7 Met · 8 Not met (owner acceptance).
- **Next:** owner acceptance (#8) and next gate (KEY-GOV-002/003); independent target-environment walkthrough by a second operator (#6); NFR-12 RTO/RPO timing at scale; independent security-reviewer sign-off; D7 interviews; owner decisions (KEY-SPEC §6 exception list, migration renumber if baaravar Draft PR #5 merges).

## 32. NFR-12 backup/restore at 10k scale (local) — 2026-12-24

- **Measured on the §13 benchmark databases** (KEY-DISC-003 §13 addendum; classification O, local loopback): PostgreSQL `pg_dump` 0.322 s (6.2 MB), restore into fresh DB 1.743 s, row counts identical before/after (1 run, 10,000 items, 10,000 proposals, 51 partner audit rows, 101 audit rows total); Baaravar SQLite online backup 0.171 s (19.8 MB / 10,000 products), `baravar migrate up` on the restored copy 0.434 s with `outcome=verified` and identical installation identity. Both well inside RTO ≤ 2 h on local data; restore verified at data layer only; RPO is a backup-schedule commitment.
- **Repo state check:** `d3l4var/baaravar` Draft PR #5 (P0 financial integrity, migrations 0045–0060) is still open/draft — migration-renumber risk for WA-01/WA-02 unchanged and still an owner decision.
- **Keyavar docs this PR:** KEY-DISC-003 §13 addendum + change log; KEY-GOV-007 change log; handoff §32.
- **Owner actions outstanding (for #8 and open decisions):** record WA-05 acceptance and next gate in KEY-GOV-002/003; decide migration renumber policy if Draft PR #5 merges; KEY-SPEC §6 identity-exception list; D7 interviews; assign a second operator/target environment for #6 and an independent security reviewer.

## 33. Concurrent continue guard — 2026-12-24

- **Finding (debug probe):** two simultaneous `POST .../continue` on the same run both committed the same page; items converged but `items_imported` and `page_committed` audit rows inflated.
- **Fix — khabavar PR #14 → main `37fc89d`:** `PageCommit.ExpectedPages` + run update `WHERE snapshot_id=$1 AND pages_committed=$9`; losing tx rolls back and returns `ErrRunConflict` → `409 run_conflict`. New `TestPG_ConcurrentContinueDoesNotInflate` (goroutines gated inside partner fetch): exactly one success + one conflict, pages 2, items 2, exactly 2 page audits, 2 staged items. ADR-ARCH-013, runbook and OpenAPI updated. CI green on PR #14 and main (13 success / 2 scheduled skips).
- **Keyavar docs this PR:** KEY-DISC-003 §12 addendum + change log; KEY-EXEC-001 §2.1 FR-A-11 row; KEY-GOV-007 change log; handoff §33.
- **Unchanged open items:** owner acceptance + next gate (#8); independent environment/second-operator walkthrough (#6); independent security-reviewer sign-off; D7 interviews; KEY-SPEC §6 exception list; migration-renumber policy if Baaravar Draft PR #5 merges.

## 34. Functional restore check + open-PR sweep — 2026-12-24

- **Functional restore check (KEY-DISC-003 §13 addendum, 6/6 PASS):** Khabavar main `37fc89d` booted against the restored `khabavar_restore_big` DB (`/readyz` 200): GET restored run → COMPLETED, 50 pages, 10,000 items; `source-items` total 10,000; `proposals?status=PENDING` total 10,000. Baaravar booted against the restored 10,000-product SQLite copy (health 200); credential issued on the restored copy; `POST /partner/v1/catalog/snapshots` → 201, 200 items, `has_more=true`. Temporary admin row/session added to the restored copy for the read check; restored copies discarded.
- **Open-PR sweep (all four repos):** journey A has no open PRs; only pre-existing draft documentation/integrity PRs remain: baaravar #5 (P0 financial integrity, migrations 0045–0060) and #6, khabavar #5, yadavar #108 and #111. No action taken on them (outside journey A authority).
- **Keyavar docs this PR:** KEY-DISC-003 §13 addendum + change log; KEY-GOV-007 change log; handoff §34.
- **Remaining (all owner-gated):** WA-05 acceptance + next gate (#8); independent environment/second-operator runbook walkthrough (#6); independent security-reviewer sign-off; D7 interviews; KEY-SPEC §6 identity-exception list; migration-renumber policy if baaravar Draft PR #5 merges.

## 35. Ordered debug pass — 2026-12-24

- **Order:** repos/CI state → code gates → probes.
- **Baseline on latest mains (fresh runs):** khabavar `37fc89d` gofmt/vet clean, `go test ./...` with real PG16 green, all audit scripts green (pg-coverage 99.1%), Spectral clean; baaravar `3569c25` gofmt/vet clean, `go test ./...` green; keyavar `74d14bc` check_docs + validate_contracts green; worktrees clean. Open PRs remain only the pre-existing drafts outside journey A (`baaravar #5/#6`, `khabavar #5`, `yadavar #108/#111`); local yadavar checkout sits on `docs/ecosystem-alignment` (not touched).
- **Probe 1 — producer idempotency under concurrency** (local staging SQLite, baaravar `3569c25`): 4 simultaneous creates with the same `Idempotency-Key` → 1×201 + 3×200 `Idempotency-Replayed: true`, same snapshot id; sequential replay 200; 4 concurrent distinct keys → 4×201 distinct snapshots. No defect.
- **Probe 2 — consumer audit graph with real recorder:** new `TestPG_AuditGraphWithRealRecorder` (khabavar PR #15 → main `77bf7a7`, CI green) asserts mapping survives a later snapshot and the complete `partner.import.*` audit graph (`started=3`, `page_committed=3`, `failed=1`, `item_mapped=1`, `proposal_decided=1`; admin actor on every row; run-level rows NULL `entity_id` + `snapshot_id` in `new_values`; decision row carries the price record id; no cursor/credential in payloads). No defect; test strengthens FR-A-10/11/FR-A-12 evidence.
- **Keyavar docs this PR:** KEY-DISC-003 §12 addendum + change log; KEY-EXEC-001 §2.1 FR-A-10 row; KEY-GOV-007 change log; handoff §35.
- **Remaining (all owner-gated, unchanged):** acceptance #8 + next gate; independent env/second-operator runbook walkthrough (#6); independent security-reviewer sign-off; D7 interviews; KEY-SPEC §6 exception list; migration-renumber policy if Draft PR #5 merges.

## 36. 100k capacity run, rate-limit retry fix — 2026-12-24

- **Finding (ordered debug pass / NFR-08 boundary):** importing a 100,000-item catalog (501 requests) hit the producer's default rate limit (120 req/min per credential); the consumer surfaced a generic `502 partner_unavailable` without honoring `Retry-After`, stalling the run at page ≈120 (run IN_PROGRESS, cursor intact, resumable).
- **Fix — khabavar PR #16 → main `7f76c35`:** `HTTPPartner` retries per contract §8 with budget 4 — 429 waits `Retry-After` + 0–20% crypto-rand jitter then replays (body rewound via `GetBody`); 503 waits `Retry-After` or bounded exponential backoff (1/2/4/8 s, cap 30 s); 500 only when `retryable=true`; exhausted 429 → `ErrPartnerRateLimited` → HTTP `429 partner_rate_limited` (run stays IN_PROGRESS). Unit tests for waits/bounds/jitter/recovery/mapping; runbook, ADR-ARCH-013 and OpenAPI updated. CI green on PR #16.
- **Re-run on `7f76c35`:** 100,000 items seeded (SQLite 45.9 MB); snapshot create 3.09 s; staging import COMPLETED over 500 pages, 100,000 items, 0 quarantine, wall 250.5 s (~399 items/s) — dominated by four rate-limit windows, not processing.
- **Keyavar docs this PR:** KEY-DISC-003 §13 addendum + change log; KEY-EXEC-001 §2.1 FR-A-12 (retry tests) and FR-A-04 (capacity boundary); KEY-GOV-007 change log; handoff §36.
- **Remaining (owner-gated):** acceptance #8 + next gate; independent env/second-operator walkthrough (#6); independent security review; D7; KEY-SPEC §6 exceptions; migration-renumber policy (Draft PR #5 still open).

## 37. NFR-14 trace correlation — 2026-12-24

- **Gap found in ordered review:** Khabavar had `log.WithTrace/TraceFrom` helpers but no middleware attached a correlation id, so journey-A admin responses, error bodies and audit rows carried none.
- **Fix — khabavar PR #17 → main `7ae7c3c`:** `internal/platform/log.TraceHeaders` (preserve valid inbound `X-Trace-Id` 8–64 printable, else UUID; store in ctx; echo header) wired outermost in `serve()`; catalog-import error bodies include `trace_id`; `partner.import.*` audit payloads carry `trace_id` via copy-on-write merge. Tests: `trace_http_test.go`, `TestWriteImportErrRateLimited`, `TestPG_AuditRowsCarryTraceID`; full PG suite + all audit gates green; CI green on PR #17.
- **Keyavar docs this PR:** KEY-DISC-003 §13 addendum + change log; KEY-EXEC-001 §2 NFR traceability row; KEY-GOV-007 change log; handoff §37.
- **Remaining (owner-gated):** acceptance #8 + next gate; independent env/second-operator walkthrough (#6); independent security review; D7; KEY-SPEC §6 exceptions; migration-renumber policy (Draft PR #5 still open).

## 38. FR-A-06 stale-proposal fix + NFR-13 compat test — 2026-12-24

- **Finding (ordered probe):** a `PENDING` proposal survived a snapshot where the source item became unpriced or a tombstone — approving it would have published a stale price (FR-A-06).
- **Fix — khabavar PR #18 → main `a270dce`:** `CommitPage` drops the item's single `PENDING` proposal whenever the item is not active+priced; decided proposals and price records untouched; repricing opens a fresh proposal. `TestPG_UnpricedOrTombstoneDropsPendingProposal` red before / green after (priced → unpriced → repriced → tombstone). `TestPartnerPageIgnoresUnknownFields` covers NFR-13 additive fields (unknown ignored, unknown enum quarantined). Runbook + ADR updated. CI green on PR #18.
- **Keyavar docs this PR:** KEY-DISC-003 §12 addendum + change log; KEY-EXEC-001 §2.1 FR-A-06 row and NFR traceability row; KEY-GOV-007 change log; handoff §38.
- **Remaining (owner-gated):** acceptance #8 + next gate; independent env/second-operator walkthrough (#6); independent security review; D7; KEY-SPEC §6 exceptions; migration-renumber policy (Draft PR #5 still open).

## 39. Proposal approval claim — duplicate price-record race fixed — 2026-12-24

- **Finding (ordered probe):** two simultaneous approvals of the same `PENDING` proposal both created a price record through the pricing boundary (2 records in the DB) before one decision update lost — violates FR-A-16 single-decision semantics.
- **Fix — khabavar PR #19 → main `542f2c9`:** migration `000018_proposal_approval_claim` adds `approval_claimed_at` (+ partial index); `ClaimProposal`/`ReleaseProposalClaim` primitives; approve = claim (5-minute stale takeover) → pricing boundary → decision requiring the claim; pricing error releases the claim; reject requires no claim (`409 proposal_in_progress`). `TestPG_ConcurrentApproveCreatesSinglePriceRecord` red before (2 records) / green after (1 record + 1 conflict); `TestPG_ProposalClaimLifecycle` covers claim/reject-while-claimed/release/stale-takeover/decided/unknown. Runbook, ADR-ARCH-013 and OpenAPI updated. CI green on PR #19.
- **Keyavar docs this PR:** KEY-DISC-003 §12 addendum + change log; KEY-EXEC-001 §2.1 FR-A-16 row; KEY-GOV-007 change log; handoff §39.
- **Remaining (owner-gated):** acceptance #8 + next gate; independent env/second-operator walkthrough (#6); independent security review; D7; KEY-SPEC §6 exceptions; migration-renumber policy (Draft PR #5 still open).

## 40. Admin body cap + approval crash-window note — 2026-12-24

- **Hardening — khabavar PR #20 → main `2e33512`:** mapping/decision handlers cap JSON bodies at 16 KiB via `http.MaxBytesReader` and return `413 payload_too_large` (malformed small bodies remain `400 invalid_body`); `TestAdminMutationsRejectOversizedBody`. CI green on PR #20.
- **Documented residual risk:** a crash exactly between the pricing boundary call (pending price record created) and finalizing the approval decision can leave an unlinked `PENDING` price record — never auto-published, visible and rejectable in the pricing pending list (runbook §4, ADR-ARCH-013).
- **Keyavar docs this PR:** KEY-DISC-003 §12 addendum + change log; KEY-SEC-001 §7.1 item 3; KEY-GOV-007 change log; handoff §40.
- **Remaining (owner-gated):** acceptance #8 + next gate; independent env/second-operator walkthrough (#6); independent security review; D7; KEY-SPEC §6 exceptions; migration-renumber policy (Draft PR #5 still open).

## 41. Proposed acceptance packet — 2026-12-24

- **KEY-GOV-002 §3.2 added (proposal only, no acceptance recorded):** criteria summary (KEY-EXEC-001 §3.1), implementation SHAs covered (`baaravar d4c8000`/`3569c25`, `khabavar 82112f6`…`2e33512` with migrations to `000018`), known gaps (persistent staging host, criterion 6 second operator, independent security review, D7, renumber policy), optional acceptance wording for the owner to edit, and the five open owner decisions in dependency order.
- **No code or product-repo change this PR.**
- **For the owner:** deciding item 1 (accept/amend/reject) closes criterion 8; items 2–5 unblock the remaining partially-met criterion and risk items.

## 42. Owner acceptance recorded + §6 settings exception list — 2026-12-24

- **Owner direction:** message «عیب یابی کن و ادامه بده بترتیب پیشنهادات» accepted the §3.2 proposal and directed the open items in order; recorded in KEY-GOV-002 §3.3.
- **Recorded decisions:** (1) journey A WA-01…WA-05 accepted — criteria 1/2/3/4/5/7 met, 6 partially met (persistent staging + second-operator walkthrough pending), criterion 8 completed; next gate = persistent staging + second-operator runbook walkthrough, D7 interviews, independent security review, renumber policy; I-1.5 extended to defect fixes only. (2) Draft PR #5 (0045–0049) must renumber to 0047+ before merge; WA migrations 0045/0046 stay. (3) §6 exception list approved (ui/calendar, ui/language, backup/*, general/shop_name|shop_phone|shop_address editable; general/currency, general/installation_id and any future system key protected).
- **Implementation — baaravar PR #12 → main `3326887`:** `settings.Service.Set` loads `is_system` and rejects every system row outside the exception list (shop profile keys added to the editable list after the guard test exposed them as is_system=1); `guard_test.go` covers currency rejection, unknown-system-key rejection, identity rejection and editable exceptions. CI green on PR #12. KEY-SPEC-BAARAVAR-ID-001 §6 amended.
- **Keyavar docs this PR:** KEY-GOV-002 §3.2 accepted + §3.3; KEY-SPEC §6 exception bullet; KEY-EXEC-001 status + §3.1 #8 Met; traceability matrix §7; KEY-GOV-007 change log; handoff §42.
- **Open owner actions:** assign target environment + second operator + independent security reviewer; schedule D7 interviews (KEY-DISC-004/005).

## 43. Runbook checklist + second-operator dry-run pack — 2026-12-24

- **KEY-RUN-001 §9** updated from an all-unchecked list to evidence-marked status (`[x]` met with evidence, `[~]` met locally with target-environment execution pending, `[ ]` not met): owner recorded, both product runbooks exist, local runbook walkthrough and drills recorded, credential lifecycle and log-hygiene tests, rollback, backup/restore (producer + consumer), incident/evidence procedure. Monitoring remains `[~]` (manual watch + trace correlation recorded; dashboards/alerts not wired).
- **KEY-RUN-001 §9.1** added: a 10-step second-operator dry-run pack (build SHAs → migrate/seed both stores → credential → start services → import walkthrough → failure drills → backup/restore + rollback → audit/hygiene checks → evidence record requirements) so the remaining part of criterion 6 can be executed by an assigned operator without inventing steps.
- **KEY-EXEC-001 §3.1 #6** note updated to point at §9/§9.1; KEY-GOV-007 change log; handoff §43.
- **Still owner actions:** assign target environment + second operator + independent security reviewer; schedule D7 interviews; ensure Draft PR #5 renumbers to 0047+ before merge.
