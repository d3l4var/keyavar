# Keyavar — Master Project State & Continuity Handoff

> این سند نقطهٔ بازیابی و ادامهٔ کار اکوسیستم است. در شروع هر نشست توسعه، ابتدا این سند و سپس اسناد ارجاع‌شده را بخوانید. هیچ تصمیم یا وضعیت مهمی نباید فقط در تاریخچهٔ گفتگو باقی بماند.

- **نسخه سند:** 1.0
- **آخرین ثبت:** 2026-12-24 (continuation session: exact-head CI `51506291708` success for `222207db` confirmed via check run `159176680266`; independent re-read of five control documents found no inconsistency; handoff §26 registered; no control document edited beyond this registration)
- **وضعیت:** Living document — در هر تغییر معماری، قرارداد، وضعیت PR یا گیت پذیرش به‌روزرسانی شود.
- **مخزن مرجع:** `d3l4var/keyavar`
- **شاخه کاری مستندات:** `docs/ecosystem-foundation`
- **قاعده:** تا زمان تصمیم صریح مالک، هیچ PR ادغام نشود و هیچ `main` در مخازن محصول تغییر نکند.

## 1. مأموریت Keyavar

### مأموریت کاری (Draft — گیت تصویب: OD-10)

متن مأموریت کاری به‌عنوان سند اختصاصی تثبیت شد: [ECOSYSTEM_MISSION_CHARTER_v0.1.md](ECOSYSTEM_MISSION_CHARTER_v0.1.md) — کلید `KEY-GOV-004`. آن سند، متن Draft مأموریت (بازتاب جهت‌گیری شفاهی مالک در 2026-12-23)، ردیابی عنصر‌به‌عنوان به OD-01…OD-09، پرچم‌های تصمیم برای مالک و چک‌لیست تصویب را نگه می‌دارد.

از این پس منشور مأموریت مرجع canonical متن مأموریت است؛ اگر با متن قدیمی این بخش تفاوت داشته باشد، متن منشور حاکم است. هیچ سند پایین‌دستی نباید تا تصویب صریح مالک (OD-10)، مأموریت را «مصوب» تلقی کند.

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

این snapshot جایگزین refresh زنده پیش از هر اقدام نیست. هیچ PRی صرفاً به‌دلیل سبز بودن CI یا Draft/mergeable بودن آماده ادغام نیست.

## 6. مسیر جاری: Discovery و انتخاب اولین اثبات تجاری

> **وضعیت فعلی: BLOCKED BY OWNER DECISION / EVIDENCE GATE.** سه گزینه A/B/C مقایسه شده‌اند، اما هیچ‌کدام هنوز با شواهد مشتری، محیط عملیاتی یا provider access کافی تأیید نشده‌اند. انتخاب مسیر با مالک است.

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
- تکمیل یا تثبیت قرارداد Catalog/Price Snapshot به‌عنوان طراحی نهایی؛
- I-1.2 mapping/staging؛
- API، schema، migration، plugin، adapter، credential یا deployment؛
- هرگونه تغییر runtime یا داده در مخازن Baaravar، Yadavar و Khabavar؛
- merge کردن PR #1 یا هر PR فرزند.

اصلاح CI در Keyavar فقط نگهداری ابزار اعتبارسنجی است و به معنی تأیید قرارداد فنی نیست.

## 8. ثبت ادامه کار — 2026-12-23 (refresh و شواهد جدید)

- PR #1 در refresh زنده Open/Draft و unmerged بود؛ GitHub مقدار `mergeable=true` و `mergeable_state=unstable` گزارش کرد. بنابراین وضعیت قبلی `mergeable=false` دیگر جاری نیست و conflict قطعی مشاهده نشده است. هنوز هیچ merge مجاز نیست.
- head در زمان refresh `64ce758b4ec717c782cf5533cf9f847cb0343658` بود؛ سپس commit اصلاح CI `e58995b71ebbefb600b35c01fa8babe1ca34c0b0` و سند evidence register با commit `140160510d0b3c0678fb6f15b3a3323810526f6b` ثبت شد. head نهایی بعد از به‌روزرسانی این سند باید دوباره refresh شود.
- run `51399847596` برای workflow Contract Validation شکست خورد. stack trace نشان داد فایل خارجی در path درست وجود دارد اما resolver با base URI فعلی آن را resolve نکرده است. اصلاح جدید بر اساس الگوی رسمی `read_from_filename` انجام شده؛ هنوز run موفق یا شکست جدیدی برای آن مشاهده نشده است.
- سند `DISCOVERY_EVIDENCE_REGISTER_v0.1.md` ایجاد شد تا repository evidence را از customer, operational, provider و owner-approval evidence جدا کند و معیار بسته‌شدن شکاف‌ها را برای A/B/C/D مشخص سازد.
- هیچ journey به‌جای مالک انتخاب نشده است. A/B/C همچنان نیازمند شواهد بیرونی‌اند؛ D در صورت نبود شواهد کافی باز است.
- هیچ تغییری در main یا مخازن فرزند انجام نشده و هیچ runtime integration پیاده‌سازی نشده است.

### Next exact action

1. head و CI نهایی PR #1 را refresh کنید؛ اگر CI هنوز اجرا نشده، به‌جای ادعای pass، وضعیت را pending ثبت کنید. اگر شکست خورد، log همان run را بخوانید و فقط علت مشخص را اصلاح کنید.
2. شواهد واقعی customer/provider را طبق `DISCOVERY_EVIDENCE_REGISTER_v0.1.md` جمع‌آوری کنید؛ این مرحله به هیچ تغییر کد در مخازن فرزند نیاز ندارد.
3. پس از تکمیل evidence، مالک A/B/C/D را انتخاب کند؛ سپس فقط همان journey وارد Initial Product Brief شود.

گزارش ممیزی فقط‌خواندنی: [REPOSITORY_BASELINE_AUDIT_2026-12-23.md](../audits/REPOSITORY_BASELINE_AUDIT_2026-12-23.md).
مقایسه جریان‌های اولویت‌دار: [FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1.md](FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1.md).
ثبت شواهد: [DISCOVERY_EVIDENCE_REGISTER_v0.1.md](DISCOVERY_EVIDENCE_REGISTER_v0.1.md).


## 9. اصلاح دوم CI — 2026-12-23

- اجرای run `51401763045` روی commit `e58995b71ebbefb600b35c01fa8babe1ca34c0b0` نیز شکست خورد؛ log نشان داد `read_from_filename` هم مشکل resolve ارجاع نسبی را در ترکیب فعلی `openapi-spec-validator==0.7.2` حل نکرد.
- اصلاح دوم در commit `5959e857cdb50ff570c27a2b22acbefc8eb88437` انجام شد: برای validation، دو ارجاع خارجی دقیقاً شمرده و در نسخهٔ in-memory سند OpenAPI به یک component داخلی تبدیل می‌شوند؛ JSON Schema واقعی از فایل محلی در همان component قرار می‌گیرد. سپس validator روی spec self-contained اجرا می‌شود. فایل OpenAPI اصلی همچنان ارجاع نسبی بیرونی را حفظ می‌کند و script مسیر و تعداد ارجاع‌ها را مستقل بررسی می‌کند.
- برای commit `5959e857...` هنوز workflow run قابل مشاهده نیست؛ این راهکار نیز **تأییدنشده** است تا CI واقعی اجرا و log موفق ثبت شود. از این commit یا اصلاح CI ادعای pass نکنید.
- head پس از commitهای مستنداتی/CI به‌روزرسانی شد؛ آخرین SHA قطعی که در refresh دیده شد `486d1a03237dcac4e74fcd440fa17a04d1e76ff5` است و commit `5959e857...` پس از آن روی همان شاخه ثبت شده؛ قبل از اقدام بعدی branch را refresh کنید.
- سند `DISCOVERY_EVIDENCE_REGISTER_v0.1.md` در commit `140160510d0b3c0678fb6f15b3a3323810526f6b` اضافه شد. این سند وضعیت evidenceهای A/B/C و خروجی موردنیاز D را تفکیک می‌کند. هیچ گزینه‌ای انتخاب نشده است.

### Next exact action

1. ابتدا CI مربوط به آخرین head را از GitHub Actions refresh کنید. اگر run ایجاد نشده، trigger آن باید از مسیر معتبر GitHub انجام شود؛ اگر شکست خورد، فقط بر اساس log همان head اصلاح کنید.
2. شواهد بیرونی A/B/C را طبق evidence register جمع‌آوری کنید؛ source-code evidence به‌تنهایی کافی نیست.
3. هیچ تغییر runtime در Baaravar/Yadavar/Khabavar، هیچ API/schema/migration/plugin و هیچ merge تا انتخاب journey و تأیید اسناد انجام نشود.


## 10. Customer discovery protocol and CI follow-up — 2026-12-23

- سند `CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1.md` در commit `ce61e3c5d0aa1e5e401708a2fc7a281522c6bf54` اضافه شد. این سند یک پروتکل بی‌طرف برای مصاحبه و مشاهدهٔ workflow در هر دو گروه مشتری است؛ هیچ مصاحبه، جذب مشارکت‌کننده یا مشاهدهٔ واقعی را ادعا نمی‌کند.
- پروتکل بر نمونهٔ اخیر و واقعی، workflow فعلی، فراوانی، پیامد، workaround، نقش تصمیم‌گیرنده/اپراتور، محدودیت‌ها و کوچک‌ترین آزمون امن تمرکز دارد. سؤال‌ها به‌گونه‌ای تنظیم شده‌اند که A/B/C را القا نکنند.
- اجرای CI برای commit `8095365d...` در run `51402335333` شکست خورد. خطای قبلی assertion تعداد ارجاع‌ها رفع شده بود؛ خطای جدید نشان داد وقتی JSON Schema در OpenAPI component قرار می‌گیرد، ارجاع‌های داخلی `#/$defs/...` باید به مسیرهای داخلی component منتقل شوند. این مسئله در commit `8108d666aaf2e155a742cc7dc472a75e9cd38ecd` اصلاح شد: فقط نسخهٔ in-memory schema برای validation rewrite می‌شود و فایل canonical JSON Schema تغییر نمی‌کند.
- برای commit `8108d666...`، run شماره `51402513587` در زمان ثبت این یادداشت **queued** است؛ هیچ نتیجه‌ای هنوز وجود ندارد. اصلاح سوم نیز تا مشاهدهٔ CI موفق، تأییدنشده محسوب می‌شود.
- آخرین head مشاهده‌شده در refresh پیش از commit `8108d666...` برابر `ce61e3c5d0aa1e5e401708a2fc7a281522c6bf54` بود؛ commit جدید روی همان شاخه ثبت شده است. پیش از هر اقدام بعدی branch را refresh کنید.
- PR #1 در آخرین refresh Open/Draft/unmerged و `mergeable=true`, `mergeable_state=clean` گزارش شد؛ 23 فایل تغییرکرده و 71 commit. این وضعیت پیش از دو commit اخیر است و باید مجدداً بررسی شود. Draft بودن و CI ناموفق، مانع ادغام‌اند.

### Next exact action

1. نتیجهٔ run `51402513587` و PR workflow را برای head `8108d666...` بررسی کنید؛ اگر شکست خورد، log همان run را بخوانید و فقط علت واقعی را اصلاح کنید.
2. پس از تأیید CI، PR #1 را همچنان Draft نگه دارید؛ بررسی کیفیت محتوای قراردادها و هم‌پوشانی/انسجام اسناد را جدا از CI انجام دهید.
3. از طریق پروتکل مصاحبه، شواهد مشتری واقعی جمع‌آوری شود. تا وقتی مصاحبه/مشاهده واقعی در دسترس نیست، هیچ نتیجهٔ بازار یا journey selection ثبت نشود.
4. مالک A/B/C/D را پس از مشاهدهٔ evidence register انتخاب کند. هیچ implementation یا تغییر مخزن فرزند مجاز نیست.


## 11. CI نتیجهٔ اصلاح سوم — 2026-12-23

- GitHub Actions push run `51402513587` برای commit `8108d666aaf2e155a742cc7dc472a75e9cd38ecd` با نتیجهٔ **success** کامل شد. تمام مراحل job شامل setup، نصب validatorها و `Validate contracts and fixtures` موفق بودند.
- این نتیجه نشان می‌دهد اسکریپت اعتبارسنجی در همین commit، شامل JSON Schema meta-validation، fixture و negative checks، تبدیل سه external ref به component و rewrite ارجاع‌های داخلی `$defs`، و OpenAPI validation را با موفقیت اجرا کرده است.
- این pass فقط مربوط به push workflow همان commit است؛ PR workflow برای همان SHA در زمان آخرین مشاهده queued بود. همچنین این نتیجه، تأیید نیازمندی/قرارداد از سوی مالک یا مجوز implementation نیست.
- پس از این یادداشت، head شاخه به‌روزرسانی می‌شود؛ CI نهایی PR را برای head جدید دوباره بررسی کنید و نتیجه را جداگانه ثبت کنید.


## 12. Discovery sequencing and proposal consistency review — 2026-12-23

- Latest live refresh: branch `docs/ecosystem-foundation` and PR #1 head `6949f0b620ff1fca39373167346a23aa1dd2efdf`; PR is Open, Draft, unmerged, `mergeable=true`, `mergeable_state=clean`, 74 commits and 23 changed files. These are point-in-time GitHub values and must be refreshed before the next write.
- For latest head `6949f0b...`, PR workflow run `51402635537` is pending/queued; its jobs endpoint returned no jobs yet. Do not infer success from the earlier push run.
- Push run `51402513587` for code commit `8108d666...` completed successfully. PR run `51402532001` for the same SHA was still in progress at the last query. These are separate workflow events and must be reported separately.
- A document consistency review found that the earlier wording in `CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.1.md` called A's catalog snapshot the "first executable integration milestone", while the current Discovery Decision Brief and Evidence Register explicitly say no journey has been selected. `REFERENCE_COMMERCE_VALIDATION_v1.0.md` also presented a fixed I-0→I-5 sequence that could be mistaken for an approved delivery order.
- These three documents were corrected on the documentation branch only:
  - `CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.1.md` — commit `051a3abeafcb4b49d94113e884b7eb325d1902d8`: A is explicitly conditional on owner selecting candidate A after Discovery.
  - `CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.2.md` — commit `e40d448bfc7fe0df93c6079e44ed2cd77d4812b9`: conditional design candidate, not an approved first journey or implementation contract.
  - `REFERENCE_COMMERCE_VALIDATION_v1.0.md` — commit `37a767933b3f6895cae50210499b78016709dc13`: I-0→I-5 is now described as an illustrative dependency hypothesis, not an approved sequence or implementation authorization.
- No contract fields, OpenAPI, JSON Schema, API, database, product code or child repository were changed in this consistency pass. The edits only remove premature prioritization language.
- The customer interview guide and evidence register remain protocols/templates. No real participant, interview, workflow observation, provider access or external integration test is claimed.
- The Installation ID ADR remains accepted with clarifications for documentation/design only, as recorded in its review gate; Baaravar implementation remains separately gated by I-1.5.

### Next exact action

1. Refresh PR #1 workflow run `51402635537` and current branch head; inspect logs only if the latest run fails.
2. Run a focused cross-document review for any remaining language that presents a candidate journey, roadmap phase, API or platform component as approved when its relevant owner gate is still open.
3. Keep the work at Discovery/document consistency level. Collect customer/operator evidence and provider access evidence before recommending A/B/C/D. Do not create a product implementation plan for a journey that has not been selected.
4. Keep PR #1 Draft and do not merge. No child repository or main-branch changes are authorized by this handoff.


## 13. Latest-head CI and architecture-status consistency review — 2026-12-23

- Refreshed GitHub before this work: branch `docs/ecosystem-foundation` and PR #1 both pointed to `334b3fd3986006e6d59d67924e3508c4da1a1ea2`; PR remained Open/Draft/unmerged, `mergeable=true`, `mergeable_state=clean`, 78 commits and 23 files.
- PR workflow run `51403388438` for exactly that head completed with **success**. The earlier run `51403328525` for the preceding head was cancelled; the latest-head successful PR run supersedes it for current validation at that point in time.
- Cross-document review of README, Discovery Brief, Decision Brief, lifecycle gates, architecture, product boundaries, integration contracts and baseline audit found a status mismatch: Discovery and lifecycle documents correctly stated that the mission, first journey and implementation scope were still awaiting owner approval, while `ECOSYSTEM_ARCHITECTURE_v1.0.md` called its content "recorded product decisions" and `PRODUCT_BOUNDARIES_AND_ENTITLEMENTS_v1.0.md` called itself a "registered product decision".
- Corrected on this documentation branch:
  - `ECOSYSTEM_ARCHITECTURE_v1.0.md` — commit `556f9bb36e1c1e789d7d0081fa0d0384307d1c2e`: status now explicitly says target-architecture draft requiring owner approval; a scope/authority notice distinguishes conceptual components and proposals from implemented services; P0–P4 is labeled an illustrative dependency map, not an approved roadmap.
  - `PRODUCT_BOUNDARIES_AND_ENTITLEMENTS_v1.0.md` — commit `8af076862e6982aef092aa6a29737b116a2261ac`: status now says proposed product policy requiring owner approval; entitlement rows and acceptance criteria are not treated as approved commercial policy or proof of implementation.
- PR file inventory at the reviewed head contained 23 files. The audit snapshot `REPOSITORY_BASELINE_AUDIT_2026-12-23.md` is a historical point-in-time record; its stated PR head/file counts must not be read as current after subsequent commits. Its audit method and scope are documented.
- No product code, endpoint, API contract field, JSON Schema, database migration, credential, deployment or child repository was changed in this pass.
- No customer interview, provider sandbox access or end-to-end integration has been newly evidenced. Candidate A/B/C/D selection remains pending. The current contract and architecture artifacts are still provisional.

### Next exact action

1. Refresh branch head, PR #1 and the PR workflow after the two architecture-status commits above. Confirm the latest PR run for the new head; inspect logs only if it fails.
2. Continue a focused status/authority review of all remaining documents, especially Baaravar Installation ID ADR/spec/review gate and audit, to ensure accepted-for-documentation does not get confused with implementation authorization.
3. Keep the PR Draft and do not merge. No child repository implementation is authorized.
4. Proceed to targeted customer/operator discovery and evidence capture; do not select A/B/C/D solely from architecture convenience.


## 14. Baaravar Installation ID decision-status reconciliation — 2026-12-23

- Reviewed the installation identity proposal, review gate, implementation specification and I-1.0 audit together.
- Found two stale/contradictory status statements:
  1. Review Gate §4 historical text said the ADR remained Proposed / Not Accepted, while §4.1 recorded the later owner choice Option 1 (Approve with clarifications).
  2. I-1.0 audit's final status still said the ADR was Proposed and awaiting owner approval, despite the recorded owner decision and accepted-with-clarifications ADR status.
- Corrected:
  - `BAARAVAR_INSTALLATION_ID_ADR_REVIEW_GATE_v0.1.md` — commit `90682cf102fd1c0da2583c0b5e31944276c03fac`: §4 now labels the three options as the historical initial decision gate; §4.1 remains the operative decision record.
  - `BAARAVAR_I-1.0_CURRENCY_UNIT_INSTALLATION_AUDIT.md` — commit `d2c38b538617300477eeb269a652a5d821495b18`: current status now reflects accepted-with-clarifications for documentation/design, while preserving the separate I-1.5 implementation gate and mandatory T-0 full-repository identifier search.
- The ADR proposal's prefix wording is explicitly superseded by Review Gate §3.1; canonical identifier is plain UUIDv4. The implementation spec is accepted as a planning/design reference, not authorization to modify Baaravar.
- No Baaravar repository files, code, migration or runtime behavior were changed. No T-0 full-repository search or runtime lifecycle test is claimed.
- PR CI run `51405068393` was observed in progress for head `8af0768...` while the branch advanced. It does not validate the later head `1bb7325...` or the two subsequent commits. The latest head must receive its own completed PR workflow before claiming CI green.

### Next exact action

1. Refresh the branch, PR and workflow runs after commits `90682cf...` and `d2c38b5...`; wait for and verify a completed PR run on the exact latest head.
2. Finish the status/authority consistency pass over remaining PR files. Do not treat accepted ADR design as permission for implementation.
3. Keep PR #1 Draft and unmerged. Do not modify Baaravar, Yadavar or Khabavar.
4. Continue customer/operator discovery for the Keyavar mission and first journey; the first commercial journey remains unselected.


## 15. Latest installation-identity consistency pass and CI — 2026-12-23

- Latest branch/PR refresh before this handoff update: `docs/ecosystem-foundation` at `ffe590f90381960b3bc310a2dc425166576fd7a2`; PR #1 Open, Draft, unmerged, `mergeable=true`, 87 commits and 23 changed files. Base `main` remains `6efc1a84b99da431571867fd41627f1e49dedf4d`.
- The previously pending PR workflow run `51405214962` completed **success** for exact head `f13ca49757d1bfeb0ebac3ea1e86ee5f5e7be690`.
- A focused follow-up review found remaining historical wording inconsistencies in the Baaravar installation-identity documents. Corrected on this Keyavar documentation branch only:
  - `BAARAVAR_INSTALLATION_ID_ADR_REVIEW_GATE_v0.1.md` — commit `4e7b95dbd66483cf28537f7883375adb90be59a3`: clarified that §§1–3 contain historical review/recommendation text and that §4.1 is the operative owner decision; implementation authority remains explicitly excluded.
  - `BAARAVAR_INSTALLATION_ID_LIFECYCLE_ADR_PROPOSAL_v0.1.md` — commit `4a96d3b129f3f96254bc5103913d7a5c6ed47112`: persistence wording now directly specifies canonical plain UUIDv4 without an application prefix, consistent with Review Gate §3.1 and Implementation Spec §3.
  - `BAARAVAR_I-1.0_CURRENCY_UNIT_INSTALLATION_AUDIT.md` — commit `ffe590f90381960b3bc310a2dc425166576fd7a2`: initial identity gap and next action are marked historical/superseded by the source-level lifecycle review and accepted design; T-0 and I-1.5 remain open.
- Latest head check: GitHub Actions PR check `51406993332` for exact SHA `ffe590f90381960b3bc310a2dc425166576fd7a2` was **queued** at the time of this entry; no success is claimed for this head. The earlier success on `f13ca497...` does not validate the later documentation commits.
- No Baaravar, Yadavar or Khabavar files were changed. No product code, API, schema, migration, credentials, deployment or runtime behavior was changed. No T-0 full-repository identifier search or lifecycle runtime test is claimed.
- The ADR is accepted with clarifications for documentation/design only. The Implementation Spec is a planning reference; I-1.5 and owner-approved PRs are still required before Baaravar implementation. Candidate first commercial journey A/B/C/D remains unselected; no customer interviews/provider sandbox/E2E proof is newly evidenced.

### Next exact action

1. Refresh run `51406993332` and verify whether it completed for exact head `ffe590f90381960b3bc310a2dc425166576fd7a2`. If failed, inspect that run's job logs and fix only a demonstrated cause.
2. Continue the read-only authority/status pass over remaining PR documents; preserve distinction between accepted design, proposed journey, and implemented capability.
3. Keep PR #1 Open/Draft/unmerged. Do not write to `main` or the Baaravar/Yadavar/Khabavar repositories.
4. Continue customer/operator and provider discovery using the neutral interview guide and evidence register. Do not select A/B/C/D until evidence is recorded and the owner chooses.


## 16. Discovery document quality review — 2026-12-23

- Read-only review completed for:
  - `ECOSYSTEM_DISCOVERY_BRIEF_v0.2.md` (Draft; owner validation required);
  - `FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1.md` (Draft; owner decision required);
  - `DISCOVERY_EVIDENCE_REGISTER_v0.1.md` (evidence collection plan; no candidate selected);
  - `CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1.md` (research protocol; no interviews or recruitment claimed).
- Review found the four documents consistently distinguish owner-provided direction, repository evidence, customer evidence, operational evidence, provider evidence and approval evidence. Candidate A/B/C are not selected; D (bounded discovery/defer) remains valid.
- Interview guide starts from recent real workflows, asks about frequency/consequence/workarounds/decision roles/access constraints, delays candidate-specific probes until after open discovery, records disconfirming evidence, and explicitly avoids treating stated interest as validated demand. No document edits were needed in this pass.
- No customer/operator interviews, workflow observations, provider access confirmations or end-to-end proofs were available in this repository review. These evidence classes remain open; repository evidence alone cannot select the first commercial journey.
- The previous exact-head PR run `51407078508` was observed queued for `c700ca66ad888a468316b701f2b57b40ad7a677a` at the time of this review. Refresh it before reporting a final result. PR #1 remains Open/Draft/unmerged; do not merge.
- No product repository or product runtime was changed.

### Next exact action

1. Refresh workflow run `51407078508` for its exact head and confirm completion.
2. Start evidence collection with real target operators in both intended segments, using the interview guide; capture anonymized records in the evidence register. If provider-specific evidence becomes relevant, verify official access and sandbox conditions independently.
3. Keep all A/B/C/D choices open until the evidence register contains comparable customer, operational and provider facts. The owner then selects or explicitly defers the first journey.
4. Keep PR #1 Draft/unmerged and do not modify product repositories before the corresponding approval gates.


## 17. Discovery review CI refresh — 2026-12-23

- Branch/PR head before this handoff note: `1be2216a6603b536e5a36e6b78ca94d445610331`.
- PR workflow run `51407078508` for the preceding head `c700ca66ad888a468316b701f2b57b40ad7a677a` was cancelled when a newer commit superseded it. Its individual validation steps had completed successfully, but the run conclusion is **cancelled** and must not be reported as a successful workflow.
- New PR workflow run `51407196684` was created for exact head `1be2216a6603b536e5a36e6b78ca94d445610331` and was **queued** at the latest refresh. No success is claimed yet.
- PR #1 remained Open/Draft/unmerged and `mergeable=true` at the latest PR refresh. No merge was performed.
- The four Discovery documents passed the read-only quality review described in §16; no edits were required. Customer/operator/provider evidence remains uncollected, and first journey A/B/C/D remains unselected.

### Next exact action

1. Refresh the current branch head, PR #1 and workflow run `51407196684`. Confirm the run's `head_sha` equals the latest branch head; inspect logs only on failure.
2. Keep the four Discovery documents as drafts until actual evidence is collected. Do not select a journey or authorize implementation based only on repository evidence.
3. Keep PR #1 Draft/unmerged and all child repositories untouched.


## 18. Latest-head CI and ecosystem status-boundary review — 2026-12-23

- Refreshed PR #1 and branch `docs/ecosystem-foundation`. Before this handoff update, both pointed to `0eb86749379d77f5266e2e05596a8383a991b7c0`. PR #1 was Open/Draft/unmerged, `mergeable=true`, 90 commits and 23 changed files.
- PR workflow run `51407289126` completed **success** for the exact pre-review head `0eb86749379d77f5266e2e05596a8383a991b7c0`. The `Validate OpenAPI and JSON Schema` job and all its steps completed successfully. This confirms contract syntax/schema validation in CI, not API runtime behavior or cross-product E2E integration.
- Reviewed the repository's complete current `docs/` inventory (20 documentation files), README, development lifecycle gates, architecture/product-boundary drafts, integration contracts, both Catalog/Price Snapshot versions, reference commerce validation, Discovery documents, Installation ID ADR/spec/audit and baseline audit.
- Main status/authority finding: the development lifecycle document remains a **proposed governance baseline requiring owner approval**. This matches the user's explicitly stated working principle (understand goal → initial/product docs → development/design docs → execution docs → runbooks → implementation), but the exact written gate document has not itself been explicitly approved. Preserve that distinction.
- Integration contract status review:
  - `PRODUCT_INTEGRATION_CONTRACTS_v1.0.md` is a cross-product design reference; no runtime behavior is proven by the document.
  - Catalog/Price Snapshot v0.1 is explicitly conditional on candidate A; v0.2 is a conditional design candidate only. `source_instance_id` remains blocked pending Baaravar identity implementation/verification; I-1.5 remains separate.
  - `REFERENCE_COMMERCE_VALIDATION_v1.0.md` uses Khabavar as the chosen reference commerce instance, consistent with the owner's direction, while explicitly stating that integrations are not thereby proven and no marketplace provider is selected.
  - `REPOSITORY_BASELINE_AUDIT_2026-12-23.md` is a historical point-in-time audit with old SHA/count snapshots; it must not be used as current branch/PR status.
- One README clarity improvement was committed on this Keyavar documentation branch only:
  - `README.md` — commit `237ce619f82327d1f0c1c21ca4a59387c866bf0`: added explicit maturity boundaries for existing products, Khabavar's reference role, future Website Builder, proposed Unified Platform Core, and unproven integrations/plugins. It distinguishes repository presence, tests, operational evidence and owner approval.
- The four Discovery documents remain Drafts. No real customer/operator interviews, observed workflows, provider access confirmation or external E2E proof have been supplied or recorded. Candidate A/B/C/D remains unselected. No initial product brief can be finalized without the missing evidence and owner decision.
- No Baaravar, Yadavar or Khabavar repositories, product code, APIs, schemas, migrations, credentials, deployments or runtime environments were changed.

### Next exact action

1. Refresh the latest branch head, PR #1 and exact-head PR workflow after README commit `237ce619...`; do not reuse the preceding successful CI run as evidence for the new head.
2. Continue a focused review of the remaining integration/architecture wording and update the baseline audit only if a fresh, scoped audit is deliberately performed; do not silently rewrite its historical snapshot.
3. The next substantive project activity is Discovery evidence collection, not additional speculative architecture: obtain anonymized workflow evidence from both owner-defined target segments and verify provider access only for candidates that remain relevant.
4. Once evidence is recorded, present the owner with a concise mission/problem/scope decision brief. Only after explicit approval prepare the Initial Product Brief; then Development Specs, Execution Plan/Test Strategy, and Runbooks in sequence.
5. Keep PR #1 Open/Draft/unmerged and all child repositories read-only until their respective approval gates.


## 19. Latest PR validation and owner-decision register — 2026-12-23

- Fresh GitHub refresh confirmed branch `docs/ecosystem-foundation` and PR #1 head were both `a42728ca15f950a86f3f5d06349f943a81a67575`. PR #1 remains Open/Draft/unmerged, targets `main`, and reports `mergeable=true` / `mergeable_state=clean`. It contains 92 commits and 23 changed files.
- Main remains at `6efc1a84b99da431571867fd41627f1e49dedf4d`. Compare `main...docs/ecosystem-foundation`: 92 commits ahead, 0 behind. No main write or merge occurred.
- Exact-head PR workflow run `51408842430` for `a42728ca15f950a86f3f5d06349f943a81a67575` completed **success**. Job `Validate OpenAPI and JSON Schema` and all steps passed. This proves the checked-in OpenAPI/JSON Schema and fixtures pass that CI validator only; it is not runtime or cross-product E2E proof.
- Created `docs/PROJECT_CONTROL/OWNER_DIRECTION_AND_OPEN_DECISIONS_v0.1.md` — commit `c0f49e400ddafa903767ccdad24200ef8bb6e45a`. It records nine owner-provided directions (OD-01…OD-09), distinguishes proposed architecture principles from explicit owner decisions, and lists open decisions OD-10…OD-17. It deliberately grants no implementation authority.
- Linked the register from README — commit `d1714c57f1e4b3623611a6a8f571f78aaea14d63`.
- Re-read KEY-GOV-001 and Discovery documents. The user's stated sequence (understand purpose → initial/product docs → development/design docs → execution docs → runbooks → implementation) is accurately represented in KEY-GOV-001. The lifecycle document remains Proposed pending explicit approval. Discovery v0.2 already captures both target segments, the three existing products, Khabavar's reference role and the later website-builder direction; the decision brief and evidence register correctly leave A/B/C unselected and D available.
- No interviews, observed customer workflows, marketplace access confirmation or operational E2E proofs are evidenced. No product repository, product code, APIs, schemas, migrations, credentials, deployments or runtime environments were changed.

### Next exact action

1. Refresh branch/PR and exact-head CI after the two documentation commits `c0f49e4` and `d1714c5`; the success of run `51408842430` applies only to its earlier exact SHA.
2. Review KEY-GOV-001 and KEY-GOV-002 together for owner approval. Do not mark either Approved without explicit owner confirmation.
3. Use OD-01…OD-09 as recorded planning direction; do not ask the owner to restate them. Gather the missing customer/operator/provider/operational evidence needed for OD-10…OD-17.
4. After the owner confirms the mission and first journey, produce the Initial Product Brief for that journey. Follow the lifecycle in order; do not prepare implementation tasks or modify child repositories ahead of approval.
5. Keep PR #1 Draft/unmerged and `main` unchanged.


## 20. Traceability matrix and exact-head CI refresh — 2026-12-24

- Refreshed GitHub state before continuing: branch `docs/ecosystem-foundation` and PR #1 both point to `777b8f02514960188bb3ad6434469b5258b85ab1`; PR #1 is Open/Draft/unmerged and reports `mergeable=true` / `mergeable_state=clean`. Main remains `6efc1a84b99da431571867fd41627f1e49dedf4d`. No merge or main write occurred.
- Exact-head workflow run `51411471142` for `777b8f02514960188bb3ad6434469b5258b85ab1` is now **completed/success**. Job `Validate OpenAPI and JSON Schema` and all listed steps passed. This is contract/schema/fixture validation only; it is not runtime, customer, provider or cross-product E2E proof.
- Created `docs/PROJECT_CONTROL/OWNER_DIRECTION_TRACEABILITY_MATRIX_v0.1.md` (KEY-GOV-003). It maps OD-01…OD-09 to canonical documents, evidence gaps and decisions; maps OD-10…OD-17 to required inputs and exit artifacts; compares A/B/C/D evidence; and aligns the lifecycle stages with KEY-GOV-001. It explicitly grants no implementation authority and does not approve any open decision.
- The matrix confirms the current boundary: customer/operator interviews and workflow observations remain absent; marketplace provider access is unconfirmed; no commercial E2E journey is proven; A/B/C remain hypotheses and D remains a valid bounded-discovery option.
- No Baaravar, Yadavar or Khabavar repositories, product code, APIs, schemas, migrations, credentials, deployments or runtime environments were changed.

### Next exact action

1. Refresh branch/PR and CI after the traceability-matrix and handoff commits; only report CI success for the exact latest branch SHA.
2. Keep KEY-GOV-001, KEY-GOV-002 and KEY-GOV-003 in Draft until explicitly reviewed/approved by the owner; continuation is not approval.
3. Collect actual, anonymized customer/operator workflow evidence across both intended segments using the existing interview guide and evidence register. Do not fabricate interview records or infer demand from repository artifacts.
4. Retain A/B/C/D as open until comparable evidence supports a recommendation. Then obtain explicit owner decisions on mission, journey, segment and first-release boundary before producing the Initial Product Brief.
5. Keep PR #1 Open/Draft/unmerged, main unchanged and child repositories read-only until their applicable gates and explicit authorization pass.


## 21. Discovery consistency review — 2026-12-24

- Refreshed baseline before edits: branch and PR #1 head were `62e39443ae17759ed123ba3158e89a60e549568e`; PR #1 remained Open/Draft/unmerged, `mergeable=true`, `mergeable_state=clean`, with 97 commits and 25 changed files. Main remained `6efc1a84b99da431571867fd41627f1e49dedf4d`.
- Exact-head CI run `51493639698` for `62e39443ae17759ed123ba3158e89a60e549568e` completed **success**. The immediately older run `51493621636` for `e989a8e...` was cancelled; it is not the applicable result.
- Content review found a governance ambiguity in Discovery Brief v0.2: section 8 mixed recorded owner direction with proposed architecture principles and phrased candidate A (Baaravar→Khabavar) as though it should be the first commercially valuable workflow, despite A/B/C/D remaining unselected. Corrected section 8 to:
  - restate the three-product initial focus and both target segments as recorded owner direction;
  - separate autonomy, local-first, sponsored/organic distinction and shared identity/contract ideas into proposed principles requiring owner confirmation;
  - explicitly state A is one candidate, not a selected priority.
- Updated README to link the owner-direction traceability matrix directly.
- Changes: Discovery Brief commit `09ec88b8761e985cd9b575f41b0fae765894d27e`; README commit `e7b1c19ce5c099f1abcff7077ac268a964b3db96`.
- The interview guide, evidence register and journey decision brief were reviewed. They consistently keep A/B/C as hypotheses, D as a valid discovery option, and implementation blocked. No participant interviews, operational observations or provider access evidence were fabricated or added.
- No product child repository, product code, APIs, schemas, migrations, credentials, deployments or runtime environments were changed.

### Next exact action

1. Refresh the branch head and PR; run/read CI for the exact latest SHA after commits `09ec88b` and `e7b1c19`.
2. Continue a terminology/traceability pass across Discovery Brief, KEY-GOV-002 and KEY-GOV-003. Ensure product autonomy, local-first behavior, platform boundaries and sponsored-content policy remain proposed until explicitly approved.
3. Do not mark the lifecycle, mission or commercial journey approved based on the owner's instruction to continue.
4. Actual customer interviews/observations and provider access evidence must come from the owner/team or authorized participants; no such evidence is currently available in the repository.
5. Keep PR #1 Draft/unmerged and main unchanged. No child-repository implementation before approved Discovery, product documents, design, execution/test pack, runbooks and explicit implementation authorization.


## 22. Final Discovery audit, mission charter and exact-head CI — 2026-12-24

- Refreshed baseline before this session's edits: branch `docs/ecosystem-foundation` and PR #1 head were `3f977e32e33f1be8a4603e0db0216bd64e11f6d9`; PR was Open/Draft/unmerged with 100 commits and 25 changed files; main unchanged at `6efc1a84b99da431571867fd41627f1e49dedf4d`.
- Resolved the previously reported "CI Pending" state: exact-head check run `159137490805` (workflow run `51494315223`, `Validate OpenAPI and JSON Schema`) for `3f977e32...` completed **success** at 2026-12-24T02:46:04Z. This is schema/contract validation only; it is not runtime, customer, provider or cross-product E2E proof.
- Final Discovery-cluster audit completed across `ECOSYSTEM_DISCOVERY_BRIEF_v0.2.md` (KEY-DISC-001), `FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1.md` (KEY-DISC-002), `DISCOVERY_EVIDENCE_REGISTER_v0.1.md` (KEY-DISC-003), `CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1.md` (KEY-DISC-004), `OWNER_DIRECTION_AND_OPEN_DECISIONS_v0.1.md` (KEY-GOV-002) and `OWNER_DIRECTION_TRACEABILITY_MATRIX_v0.1.md` (KEY-GOV-003):
  - Owner direction, proposed principles, assumptions and unknowns remain correctly separated; journeys A/B/C remain hypotheses, D stays available and implementation stays BLOCKED. The journey decision brief, evidence register and interview guide required no edits.
  - Finding 1 (traceability): Discovery Brief §8 owner-direction bullets did not cite their OD register entries; OD-01…OD-09 cross-references and a KEY-GOV-004 pointer were added.
  - Finding 2 (mission drift risk): the only mission text lived inside this living handoff; a dedicated charter was required so OD-10 ratification has a stable, reviewable target.
  - Finding 3 (content honesty): the draft mission sentence does not explicitly name the three products, both target segments, or the OD-09 revenue direction; these are recorded as owner-facing flags in the charter rather than silently fixed.
- Created `docs/PROJECT_CONTROL/ECOSYSTEM_MISSION_CHARTER_v0.1.md` (KEY-GOV-004): canonical Draft mission text (provenance: owner verbal direction 2026-12-23), element table E-1…E-6 mapped to OD-01…OD-09, ratification checklist, an intentionally empty ratification-record section, and the explicit statement that ratification grants no journey selection, scope or implementation authority.
- Linked OD-10 to the charter in KEY-GOV-002 (§4 OD-10 row and §6 gate sequence item 1) and KEY-GOV-003 (§3 OD-10 row), each with a change-log entry.
- Handoff §1 now points to the charter as the canonical mission text to prevent a second copy from drifting.
- Commits in this pass: charter `acc794f602cbfcb719bfca3d73c5d1adef9a6403`; discovery/governance links `c2cf0cec63e332ae06312e4d1e58bad821b3846e`; README charter link `2a1b19df84488018dfc90dee1a555a18c62a63c7`; this handoff commit is the new head.
- CI status at time of writing: run `51497790290` for `c2cf0cec...` completed **success**; run `51498025564` for `2a1b19df...` was **queued**. The head created by this handoff commit has no CI result yet; refresh it before any claim.
- No Baaravar, Yadavar or Khabavar repository, product code, API, schema, migration, credential, deployment or runtime environment was changed. No interview, provider access or E2E evidence exists; none was fabricated.

### Next exact action

1. Refresh branch head, PR #1 and CI for the exact head created by this handoff commit; report only that exact-SHA result.
2. Owner ratification gate OD-10: review KEY-GOV-004 (element table E-1…E-6 and the three flags), confirm or amend, and record the decision in its §5. Only then move the charter to v1.0 and tick the first Discovery Brief exit criterion with a reference to the ratified charter.
3. Evidence collection remains the blocking external dependency for OD-11/OD-12: run `CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1.md` with real operators in both segments and record results in `DISCOVERY_EVIDENCE_REGISTER_v0.1.md`. This requires owner/team action outside this repository; no evidence may be inferred from repository artifacts.
4. Initial Product Brief preparation stays blocked until OD-10…OD-13 pass. Keep PR #1 Draft/unmerged and child repositories read-only.


## 23. Verification session — full PROJECT_CONTROL re-read and exact-head CI confirmation — 2026-12-24

- Refreshed live GitHub state at session start: branch `docs/ecosystem-foundation` and PR #1 head were both `587e1673d4f0f306ac9c5e462a218657b61c51d3`; PR #1 was Open/Draft/unmerged with `mergeable_state=clean`, 104 commits and 26 changed files; main remained `6efc1a84b99da431571867fd41627f1e49dedf4d`. No merge or main write occurred.
- The previously queued exact-head CI is now resolved: PR check run `159151484847` (workflow run `51498618159`, `Validate OpenAPI and JSON Schema`) for exactly `587e1673...` completed **success** at 2026-12-24T03:15:02Z. This validates OpenAPI/JSON Schema fixtures only; it is not runtime, customer, provider or cross-product E2E proof.
- A full verification pass re-read all nine `docs/PROJECT_CONTROL` documents from the live branch (not from session memory): KEY-GOV-001 lifecycle, KEY-GOV-002 owner-direction register, KEY-GOV-003 traceability matrix, KEY-GOV-004 mission charter, KEY-DISC-001 discovery brief v0.2, KEY-DISC-002 journey decision brief, KEY-DISC-003 evidence register, KEY-DISC-004 interview guide and this handoff.
- Cross-link integrity verified in live content: KEY-GOV-002 §4 OD-10 row and §6 gate item 1 point to KEY-GOV-004; KEY-GOV-003 §3 OD-10 row points to KEY-GOV-004; KEY-DISC-001 §8 and §11 point to KEY-GOV-004 as the ratification target; README links the charter labeled «پیش‌نویس؛ گیت تصویب OD-10»; handoff §1 defers to the charter as canonical mission text. Charter §5 ratification record remains empty.
- Status/authority audit result: all nine documents remain Draft/Proposed; journeys A/B/C remain hypotheses with D available; the interview guide and evidence register claim no real participants or evidence; implementation stays BLOCKED everywhere; OD-17 (lifecycle policy approval) remains open. No inconsistency requiring an edit was found in this pass; no control document was modified in this session beyond this handoff registration.
- Blockers unchanged: OD-10 requires explicit owner ratification of KEY-GOV-004 (record in its §5); OD-11/OD-12 require real customer/operator evidence gathered outside this repository; Initial Product Brief stays blocked until OD-10…OD-13.

### Next exact action

1. Owner ratification gate OD-10 (unchanged): review KEY-GOV-004 elements E-1…E-6 and the three owner-facing flags; record the decision in its §5; only then promote the charter to v1.0 and tick the first Discovery Brief exit criterion with a reference to the ratified charter.
2. Evidence collection (unchanged): run `CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1.md` with real operators in both segments and record results in `DISCOVERY_EVIDENCE_REGISTER_v0.1.md`. This requires owner/team action outside the repository; no evidence may be inferred from repository artifacts.
3. Keep PR #1 Draft/unmerged, main unchanged and child repositories read-only; Initial Product Brief stays blocked until OD-10…OD-13 pass.


## 24. Continuation session — exact-head CI confirmation and independent control-document re-verification — 2026-12-24

- Session-start re-verification from live GitHub (not from session memory or the PR description): branch `docs/ecosystem-foundation` and PR #1 head were both `517fb284e750335fb326127b281f60b92e904943`; PR #1 is Open/Draft/unmerged with `mergeable_state=clean`, 105 commits and 26 changed files; main remains `6efc1a84b99da431571867fd41627f1e49dedf4d`. No merge or main write occurred.
- The §23 open CI loop is closed with live evidence: PR check run `159162043731` (workflow run `51501837156`, `Validate OpenAPI and JSON Schema`) for exactly `517fb284...` completed **success** at 2026-12-24T03:36:37Z. This validates OpenAPI/JSON Schema fixtures only; it is not runtime, customer, provider or cross-product E2E proof. The head created by this §24 handoff commit has no CI result yet; refresh it before any claim.
- Independent live re-read of five control documents confirmed the §22/§23 claims without finding any inconsistency requiring an edit: KEY-GOV-004 (§5 ratification record still empty; element table E-1…E-6 and the three owner-facing flags present), KEY-GOV-002 (OD-01…OD-09 recorded, OD-10…OD-17 open, OD-10 and §6 gate item 1 point to KEY-GOV-004), KEY-GOV-003 (§3 OD-10 row exit artifact linked to KEY-GOV-004), KEY-DISC-001 (§8 separates recorded owner direction with OD-01…OD-09 citations, proposed principles and assumptions; §8/§11 point to KEY-GOV-004 as the ratification target) and this handoff (§1 defers to the charter as canonical mission text).
- Reader note: the §5 PR/CI snapshot in this handoff is historical (2026-12-23). Later sections (§11 onward) and this entry record the subsequent results, including exact-head success for `517fb284`. Historical snapshot sections are preserved as-is; do not read §5 as current status.
- No control document was modified in this session beyond this handoff registration. Blockers unchanged: OD-10 requires explicit owner ratification of KEY-GOV-004 recorded in its §5; OD-11/OD-12 require real customer/operator evidence gathered outside this repository; Initial Product Brief stays blocked until OD-10…OD-13; implementation stays BLOCKED.

### Next exact action

1. Owner ratification gate OD-10 (unchanged): review KEY-GOV-004 elements E-1…E-6 and the three flags; record the decision in its §5; only then promote the charter to v1.0 and tick the first Discovery Brief exit criterion with a reference to the ratified charter.
2. Evidence collection (unchanged): run `CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1.md` with real operators in both segments and record results in `DISCOVERY_EVIDENCE_REGISTER_v0.1.md`; owner/team action outside the repository.
3. Keep PR #1 Draft/unmerged, main unchanged and child repositories read-only.


## 25. Continuation session — exact-head CI confirmation, OD-10 decision packet and control-document re-verification — 2026-12-24

- Session-start re-verification from live GitHub (not from session memory or the PR description): branch `docs/ecosystem-foundation` and PR #1 head were both `563d22b6cfa418f8deee4c2497b8a98668375226`; PR #1 is Open/Draft/unmerged with `mergeable_state=clean`, 106 commits and 26 changed files; main remains `6efc1a84b99da431571867fd41627f1e49dedf4d`. No merge or main write occurred.
- The §24 CI loop is closed with live evidence: PR check run `159167572851` (workflow run `51503518514`, `Validate OpenAPI and JSON Schema`) for exactly `563d22b6...` completed **success** (completed 2026-12-24T03:48:37Z). This validates OpenAPI/JSON Schema fixtures only; it is not runtime, customer, provider or cross-product E2E proof. The head created by this §25 handoff commit has no CI result at the time of writing; refresh it before any claim.
- Independent live re-read of three control documents confirmed the §22–§24 claims without finding any inconsistency requiring an edit: KEY-GOV-004 (§5 ratification record still empty; element table E-1…E-6 and the three owner-facing flags present; status still Draft/OD-10 pending), KEY-GOV-002 (§4 OD-10 row and §6 gate item 1 point to KEY-GOV-004; OD-01…OD-09 recorded; OD-10…OD-17 open) and KEY-GOV-003 (§3 OD-10 row exit artifact linked to KEY-GOV-004 ratification to v1.0). This handoff was re-read live at session start; §1 still defers to the charter as canonical mission text.
- An owner-facing OD-10 decision packet was posted as a PR #1 comment (comment `8019868406`). It presents elements E-1…E-6, the three owner-facing flags and the canonical-wording question as explicit confirm/amend items, restates what ratification does and does not cover, and restates the OD-11/OD-12 external evidence steps. It records no decision: the owner's instruction to continue the documentation work is not treated as ratification, consistent with the rule kept in §22–§24.
- No control document was modified in this session beyond this handoff registration. Blockers unchanged: OD-10 requires explicit owner ratification of KEY-GOV-004 recorded in its §5; OD-11/OD-12 require real customer/operator evidence gathered outside this repository; Initial Product Brief stays blocked until OD-10…OD-13; implementation stays BLOCKED.

### Next exact action

1. Owner ratification gate OD-10 (unchanged): review KEY-GOV-004 elements E-1…E-6 and the three flags; record the decision in its §5; only then promote the charter to v1.0 and tick the first Discovery Brief exit criterion with a reference to the ratified charter.
2. Evidence collection (unchanged): run `CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1.md` with real operators in both segments and record results in `DISCOVERY_EVIDENCE_REGISTER_v0.1.md`; owner/team action outside the repository.
3. Keep PR #1 Draft/unmerged, main unchanged and child repositories read-only.


## 26. Continuation session — exact-head CI confirmation and independent control-document re-verification — 2026-12-24

- Session-start re-verification from live GitHub (not from session memory or the PR description): branch `docs/ecosystem-foundation` and PR #1 head are both `222207db9d8ab761056650089b9649b95bff505a`; PR #1 is Open/Draft/unmerged with `mergeable_state=clean`, 107 commits and 26 changed files; main remains `6efc1a84b99da431571867fd41627f1e49dedf4d`. No merge or main write occurred.
- The §25 CI loop is closed with live evidence: PR check run `159176680266` (workflow run `51506291708`, `Validate OpenAPI and JSON Schema`) for exactly `222207db...` completed **success** (completed 2026-12-24T04:07:49Z). This validates OpenAPI/JSON Schema fixtures only; it is not runtime, customer, provider or cross-product E2E proof. The head created by this §26 handoff commit has no CI result at the time of writing; refresh it before any claim.
- Independent live re-read of five control documents confirmed the §22–§25 claims without finding any inconsistency requiring an edit: KEY-GOV-004 (§5 ratification record still empty; element table E-1…E-6 and the three owner-facing flags present; status still Draft/OD-10 pending), KEY-GOV-002 (OD-01…OD-09 recorded as owner direction; OD-10…OD-17 open; §4 OD-10 row and §6 gate item 1 point to KEY-GOV-004), KEY-GOV-003 (§3 OD-10 row status "Pending; canonical draft mission text stabilized in KEY-GOV-004 v0.1; no approval inferred"; exit artifact "KEY-GOV-004 ratified to v1.0"; Initial Product Brief row still "Blocked pending OD-10…OD-13"), KEY-DISC-001 (§8 and §11 point to KEY-GOV-004 as the ratification target) and this handoff (§1 still defers to the charter as canonical mission text).
- No control document was modified in this session beyond this handoff registration. Blockers unchanged: OD-10 requires explicit owner ratification of KEY-GOV-004 recorded in its §5; OD-11/OD-12 require real customer/operator evidence gathered outside this repository; Initial Product Brief stays blocked until OD-10…OD-13; implementation stays BLOCKED. The owner's instruction to continue the documentation work is not treated as ratification or as any decision, consistent with the rule kept in §22–§25.

### Next exact action

1. Owner ratification gate OD-10 (unchanged): review KEY-GOV-004 elements E-1…E-6 and the three flags; record the decision in its §5; only then promote the charter to v1.0 and tick the first Discovery Brief exit criterion with a reference to the ratified charter.
2. Evidence collection (unchanged): run `CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1.md` with real operators in both segments and record results in `DISCOVERY_EVIDENCE_REGISTER_v0.1.md`; owner/team action outside the repository.
3. Keep PR #1 Draft/unmerged, main unchanged and child repositories read-only.