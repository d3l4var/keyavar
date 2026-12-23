# Keyavar — Master Project State & Continuity Handoff

> این سند نقطهٔ بازیابی و ادامهٔ کار اکوسیستم است. در شروع هر نشست توسعه، ابتدا این سند و سپس اسناد ارجاع‌شده را بخوانید. هیچ تصمیم یا وضعیت مهمی نباید فقط در تاریخچهٔ گفتگو باقی بماند.

- **نسخه سند:** 1.0
- **آخرین ثبت:** 2026-12-23 (گیت ADR بسته شد: پذیرش با توضیحات؛ Implementation Spec v0.1 ثبت شد)
- **وضعیت:** Living document — در هر تغییر معماری، قرارداد، وضعیت PR یا گیت پذیرش به‌روزرسانی شود.
- **مخزن مرجع:** `d3l4var/keyavar`
- **شاخه کاری مستندات:** `docs/ecosystem-foundation`
- **قاعده:** تا زمان تصمیم صریح مالک، هیچ PR ادغام نشود و هیچ `main` در مخازن محصول تغییر نکند.

## 1. مأموریت Keyavar

Keyavar مرجع معماری، قراردادهای بین‌محصولی، تصمیم‌ها، نقشه راه، وضعیت شواهد و هماهنگی توسعهٔ محصولات مستقل است. کد اجرایی هر محصول در مخزن خودش باقی می‌ماند؛ اما هر کاری که به طراحی، اتصال، هماهنگی، آزمون مشترک یا تصمیم بین‌محصولی مربوط است ابتدا در Keyavar ثبت می‌شود.

هدف این است که حتی با پایان یافتن نشست، محدودیت توکن یا تغییر دستیار، توسعه‌دهنده بتواند تنها با خواندن مخزن Keyavar بداند:
- اکوسیستم چیست و چرا ساخته می‌شود؛
- هر محصول چه مسئولیتی دارد؛
- کدام تصمیم قطعی، پیشنهادی یا باز است؛
- آخرین وضعیت تأییدشدهٔ هر مخزن چیست؛
- گام بعدی دقیقاً چیست و چه چیزی نباید انجام شود؛
- چه شواهدی برای ادعای تکمیل یک اتصال لازم است.

## 2. اصول معماری تثبیت‌شده

1. **هویت اکوسیستم: Unified** — محصولات مستقل‌اند اما هویت، قرارداد و تجربهٔ یکپارچه دارند.
2. **فروشگاه‌ساز: Both** — ساخت آنلاین‌شاپ مستقل و وب‌سایت کسب‌وکار هر دو در دامنه‌اند.
3. **رویدادها: Automatic** — رویدادهای واجد شرایط می‌توانند با سیاست رضایت، مجوز، حریم خصوصی و کنترل کیفیت به یادآور ارسال شوند.
4. **میزبانی: Hybrid** — عملیات محلی/آفلاین در کنار خدمات ابری اختیاری.
5. **Baaravar Local-First** — عملیات اصلی فروش، خرید، انبار و حسابداری باید بدون اینترنت کار کند و روی سخت‌افزار ضعیف Linux/Windows قابل اجرا بماند.
6. اتصال آنلاین‌شاپ، Marketplace، افزونه و سرویس ابری قابلیت اختصاصی/اختیاری است؛ نباید شرط کارکرد پایهٔ بارآور باشد.
7. **Yadavar dual-client** — هدف تجاری شامل Android Native با ویجت‌های واقعی و Responsive Web App برای نمایشگرهای مختلف است. انتخاب فناوری و مسیر مهاجرت باید با ممیزی مخزن و ADR انجام شود، نه با فرض.
8. کسب‌وکار برای انتشار عمومی رویداد، پیشنهاد یا تبلیغ باید احراز هویت شود.
9. نمایش فرصت‌ها در یادآور تطبیقی است؛ محتوای Sponsored از Organic تفکیک می‌شود. پرداخت نباید رتبهٔ ارتباط محتوایی را جعل کند.
10. هیچ محصولی مستقیماً پایگاه دادهٔ محصول دیگر را نمی‌خواند یا تغییر نمی‌دهد.
11. افزونه‌های رسمی و ثالث باید مجوز، سطح دسترسی، محدودیت منابع و ایزوله‌سازی متناسب داشته باشند؛ کد ثالث نباید در process هسته اجرا شود.
12. عملیات مالی و موجودی فقط از مسیر قراردادهای مالکیت‌دار و تراکنش‌های محصول مبدأ انجام می‌شوند.

## 3. نقشهٔ مسئولیت محصولات

| محصول | مسئولیت اصلی | مالکیت داده |
|---|---|---|
| Yadavar | تقویم، برنامه‌ریزی، وظایف، رویدادهای اجتماعی/کسب‌وکار و پیشنهاد فرصت | کاربر، برنامه و تعاملات یادآور |
| Baaravar | POS، کالا، واحد، قیمت، خرید، موجودی، حسابداری و اسناد فروشگاه | دادهٔ عملیاتی و مالی فروشگاه |
| Commerce / Khabavar | آنلاین‌شاپ مرجع، محتوای ویترین، قیمت قابل انتشار، سفارش آنلاین و اتصال Marketplace | محتوای فروشگاه، ویترین و چرخه سفارش آنلاین |
| Keyavar Core | قراردادها، هویت/اتصال، رویداد، رضایت، رجیستری و سیاست‌های بین‌محصولی | فقط دادهٔ مشترک ضروری و متادیتای اتصال |

Khabavar در مرحلهٔ اعتبارسنجی، Reference Commerce Implementation است؛ این نقش به معنی آماده بودن اتصال Marketplace یا تمام اتصال‌های تجاری نیست.

## 4. رجیستری مخازن و وضعیت کاری

| مخزن | نقش | وضعیت اقدام در این جریان |
|---|---|---|
| `d3l4var/keyavar` | مرجع معماری و هماهنگی | تنها مخزن مجاز برای ادامهٔ این جریان تا زمان تأیید گیت‌ها |
| `d3l4var/yadavar` | کلاینت‌ها و موتور تقویم/فرصت | فقط ممیزی/قرارداد از طریق Keyavar؛ فعلاً بدون نوشتن در مخزن فرزند |
| `d3l4var/baaravar` | هستهٔ حسابداری و فروشگاه محلی | فقط ممیزی/قرارداد از طریق Keyavar؛ فعلاً بدون نوشتن در مخزن فرزند |
| `d3l4var/khabavar` | فروشگاه مرجع و تجارت آنلاین | فقط ممیزی/قرارداد از طریق Keyavar؛ فعلاً بدون نوشتن در مخزن فرزند |

**سیاست کاربر:** همهٔ مستندات، تصمیم‌ها، برنامه‌ها، قراردادها، نتایج ممیزی، آزمون‌های طراحی‌شده، وضعیت‌ها و handoffهای این برنامه ابتدا و به‌صورت canonical در مخزن Keyavar نگهداری شوند. در این فاز برای ادامهٔ کار، مخازن فرزند تغییر داده نشوند. وقتی اجرای کد ضروری شد، ابتدا patch/spec و acceptance criteria در Keyavar آماده و بازبینی شود؛ سپس یک PR مشخص در مخزن مقصد ایجاد و لینک/commit آن در Keyavar ثبت گردد. در صورت نبود دسترسی یا محدودیت ابزار، کار در Keyavar ادامه یابد و patch قابل انتقال ارائه شود.

## 5. وضعیت PRهای مرتبط (آخرین snapshot ثبت‌شده)

| مخزن | PR | شاخه | وضعیت آخرین مشاهده | لینک |
|---|---:|---|---|---|
| Keyavar | #1 | `docs/ecosystem-foundation` | Open, Draft, not merged؛ آخرین مشاهده mergeable=true | https://github.com/d3l4var/keyavar/pull/1 |
| Khabavar | #5 | `docs/keyavar-reference-integration-plan` | Open, Draft, not merged؛ وضعیت باید هنگام شروع مجدد refresh شود | https://github.com/d3l4var/khabavar/pull/5 |
| Baaravar | #6 | `fix/p0-financial-integrity` / PR description updated | Open, Draft, not merged؛ وضعیت باید هنگام شروع مجدد refresh شود | https://github.com/d3l4var/baaravar/pull/6 |
| Yadavar | #111 | شاخهٔ PR موجود | Open, Draft, not merged؛ وضعیت باید هنگام شروع مجدد refresh شود | https://github.com/d3l4var/yadavar/pull/111 |

این جدول snapshot تاریخی است، نه ادعای وضعیت زنده. در هر نشست، وضعیت PR، SHA شاخه و base، CI و فایل‌های تغییرکرده را از GitHub دوباره بخوانید. هیچ PRی صرفاً به‌دلیل Draft بودن یا mergeable=true بودن آمادهٔ ادغام تلقی نشود.

**تنظیمات محافظتی مخزن (مشاهدهٔ زنده 2026-12-23):** شاخهٔ main در GitHub با `protected=false` گزارش شد و required status check ندارد. پیش از اولین merge باید پس از اثبات CI، حفاظت شاخه و الزام بررسی/چک‌ها تنظیم شود؛ در این جریان هیچ تنظیم مخزن بدون تأیید صریح تغییر نمی‌کند.

## 6. مسیر جاری: Baaravar → Khabavar (I-1 Catalog/Price Snapshot)

### هدف
اولین اتصال مرجع، انتقال کنترل‌شده و فقط‌خواندنی کاتالوگ و قیمت از بارآور به خواب‌آور است. این مرحله سفارش، رزرو، کسر موجودی یا سند مالی ایجاد نمی‌کند.

### سند قرارداد
`docs/integration/CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.1.md`

### شواهد کد مشاهده‌شده در ممیزی
**Baaravar**
- مسیرهای محلی مشاهده‌شده: `GET /api/products`, `GET /api/products/{id}/detail`, `GET /api/products/{id}/units`, `POST /api/products/{id}/prices`.
- API فعلی از Bearer Token محلی استفاده می‌کند؛ شریک تجاری با scope و installation isolation در route surface بررسی‌شده تأیید نشده است.
- کالا و واحدها از سرویس محصولات و `product_units` می‌آیند؛ قیمت جاری/تاریخچه در `product_prices` مدیریت می‌شود.
- موجودی منفی در رفتار فعلی مجاز است؛ مانده از گردش موجودی قابل بازسازی است.
- API رزرو شریک تجاری در مسیرهای بررسی‌شده تأیید نشده است.

**Khabavar**
- مدل Product/Variant و اعتبارسنجی انتشار وجود دارد.
- قیمت ویترین از قیمت تأییدشده و معتبر در بازه زمانی به‌دست می‌آید؛ ارز در ماژول قیمت‌گذاری IRR است.
- سرویس رزرو داخلی وجود دارد، اما API شریک تجاری نیست.
- Outbox/Dispatcher وجود دارد؛ مصرف‌کنندهٔ کاتالوگ Baaravar در مسیرهای بررسی‌شده تأیید نشده است.

این موارد مشاهدات source-code هستند؛ آزمون runtime یا اتصال واقعی محسوب نمی‌شوند.

### موانع حل‌نشده
1. واحد پول و مقیاس مبلغ با شواهد کد حل شد: Baaravar مبلغ را به‌صورت INTEGER ریال ذخیره می‌کند؛ تبدیل تومان فقط برای ورودی/نمایش است. جزئیات در گزارش I-1.0 ثبت شده است.
2. شناسهٔ پایدار installation/store در Baaravar تعیین شد: مدل و lifecycle با تصمیم مالک پذیرفته شده و در [Implementation Spec v0.1](../architecture/BAARAVAR_INSTALLATION_ID_IMPLEMENTATION_SPEC_v0.1.md) به تفصیل آمده است؛ پیاده‌سازی در کد همچنان به گیت I-1.5 وابسته است.
3. نگاشت باید بر پایهٔ `source_system + source_instance_id + source_product_id + source_product_unit_id` باشد؛ SKU به‌تنهایی هویت پایدار نیست.
4. مالکیت محتوای ویترین در Khabavar حفظ شود؛ Snapshot نباید عنوان/توضیحات ویترین را بی‌اجازه overwrite کند.
5. قیمت واردشده از Baaravar ابتدا باید در حالت proposal/staging باشد؛ انتشار عمومی فقط از workflow تأیید قیمت Khabavar.
6. موجودی و available-to-sell در I-1 خارج از دامنه‌اند.

### گام‌های اجرایی
- **I-1.0:** بررسی دقیق پول/واحد/شناسه نصب در schema و تست‌های Baaravar؛ ثبت یافته‌ها در Keyavar.
- **I-1.1:** تکمیل JSON Schema/OpenAPI و قرارداد خطا، cursor، snapshot، tombstone و audit.
- **I-1.2:** تعریف مدل mapping و staging در Khabavar در سطح spec و migration proposal.
- **I-1.3:** طراحی partner credential، scope، rotation، revoke و audit.
- **I-1.4:** طراحی contract tests و failure/replay matrix.
- **I-1.5:** پس از تأیید مالک، اجرای تغییرات در مخازن محصول در PRهای مستقل.

### معیار پذیرش I-1
- تکرار Snapshot باعث رکورد تکراری نشود.
- تغییر SKU/نام هویت مبدأ را نشکند.
- حذف از یک صفحه به معنی حذف کالا نباشد؛ tombstone/full reconciliation لازم باشد.
- واحد پول/مقیاس یا واحد فروش مبهم به quarantine برود.
- محتوای ویترین بدون مجوز overwrite نشود.
- credential نامعتبر، revoke شده، scope اشتباه و installation اشتباه fail-closed باشند.
- دادهٔ بهای خرید، حاشیه سود، تأمین‌کننده، مشتری و حسابداری صادر نشود.
- اجرای snapshot هیچ اثر جانبی روی موجودی، حسابداری یا سفارش نداشته باشد.

## 7. فازهای بعدی اکوسیستم

1. I-1: Baaravar → Khabavar catalog/price snapshot.
2. I-2: سفارش آنلاین Khabavar و چرخهٔ تأیید/رزرو امن در Baaravar؛ فقط پس از طراحی idempotency و concurrency.
3. I-3: اتصال Khabavar به یک Marketplace ایرانی با API رسمی و sandbox واقعی.
4. I-4: انتشار رویدادهای کسب‌وکار/کمپین از Commerce به Yadavar با consent، verification، expiry، deduplication و delivery receipt.
5. I-5: پیشنهاد محصول تخفیف‌دار از Baaravar/Khabavar در Yadavar با ranking شفاف، relevance، محدودیت تکرار و تفکیک Sponsored/Organic.
6. I-6: اثبات اعلان کمپین واقعی (از جمله Black Friday) و سنجش end-to-end.
7. I-7: توسعه افزونه‌ها و کانال‌های اتصال، با حفظ local-first و sandbox.

هر فاز باید سند قرارداد، threat model، data ownership، sequence diagram، failure matrix، test plan و معیار خروج داشته باشد.

## 8. پروتکل ادامهٔ کار پس از قطع نشست/محدودیت

در شروع هر نشست جدید:
1. این سند را بخوان.
2. اسناد معماری و قراردادهای لینک‌شده در README را بخوان.
3. آخرین commit شاخه و PR #1 را بررسی کن؛ مطمئن شو تغییرات قبلی هنوز موجودند.
4. وضعیت زندهٔ PRهای فرزند را فقط برای اطلاع refresh کن؛ در این جریان روی آن‌ها write نکن.
5. مخازن فرزند را read-only بررسی کن و یافته‌ها را با مسیر فایل، محدوده خطوط، SHA و تاریخ ممیزی در Keyavar ثبت کن.
6. گام بعدی باز در بخش 6 را انجام بده؛ از کار تکراری یا بازنویسی سند بدون ثبت دلیل خودداری کن.
7. بعد از هر تغییر، همین سند، Change Log و README را به‌روزرسانی کن.
8. اگر به محدودیت ابزار/توکن رسیدی، یک checkpoint جدید با «آخرین کار انجام‌شده، SHAها، فایل‌ها، نتیجه، موانع، دستور دقیق گام بعد» ثبت کن.

### قواعد ایمنی توسعه
- هیچ Merge، push به main، release، deployment، credential creation یا production activation بدون تأیید صریح انجام نشود.
- هیچ مبلغی بدون اثبات currency و scale تبدیل نشود.
- هیچ stock snapshot به‌عنوان رزرو یا تضمین فروش معرفی نشود.
- هیچ سفارش آنلاین بدون طراحی transaction boundary، idempotency و reconciliation به حسابداری منتقل نشود.
- هیچ دادهٔ خصوصی/مالی بارآور به Commerce یا Yadavar صادر نشود مگر قرارداد و رضایت صریح آن را مجاز کند.
- تست اجرا نشده را سبز، قابلیت طراحی‌شده را پیاده‌سازی‌شده و سند را اثبات اتصال معرفی نکن.

## 9. Change Log

### 2026-12-23 — I-1.1 contract design and validation baseline (provisional; gate not passed)
- برای جلوگیری از خطای گردکردن در کلاینت‌های JavaScript، مبلغ ریالی و ضرایب تبدیل واحد در payload به‌صورت رشته‌های عدد صحیح ده‌دهی canonical تعریف شدند؛ validator دامنهٔ int64، کاهش‌یافتگی کسر و یکتایی کلید محصول/واحد را نیز بررسی می‌کند.
- نامزد تفصیلی I-1.1 در `docs/integration/CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.2.md` ثبت شد؛ نسخه اولیه v0.1 حفظ شده و حذف/بازنویسی نشده است.
- OpenAPI 3.1، JSON Schema 2020-12، نمونه معتبر payload، اسکریپت اعتبارسنجی و GitHub Actions workflow اضافه شدند.
- برای تضمین سازگاری چندصفحه‌ای، snapshot باید از یک read-consistent source view به‌صورت immutable materialize شود؛ cursor فقط روی همان snapshot کار می‌کند. Pagination زنده با offset یا watermark به‌تنهایی کافی نیست.
- قرارداد همچنان Proposed / design-only است. این کار پیش از تکمیل Discovery و تأیید نیازمندی‌های I-1 انجام شده و طبق قاعده جدید صرفاً technical exploration محسوب می‌شود؛ اجرای CI یا تکمیل schema مجوز پیاده‌سازی ایجاد نمی‌کند. workflow نتیجه تأییدشده ندارد.
- جست‌وجوی GitHub Code Search برای installation_id، install_id، device_id، machine_id، fingerprint و hostid در Baaravar نتیجه‌ای نداد، اما پاسخ API دارای `incomplete_results=true` بود؛ بنابراین T-0 full-repo audit **انجام‌شده محسوب نمی‌شود** و نبود شناسه در کل مخزن اثبات نشده است.
- هیچ مخزن فرزند تغییر نکرده، هیچ endpoint یا runtime integration ساخته نشده، PR ادغام نشده و main دست‌نخورده مانده است.

### 2026-12-23 — ADR gate closed; Installation ID implementation spec v0.1
- مالک در پاسخ به گزارش گیت تصمیم («ادامه بده»)، گزینهٔ **Approve with clarifications** را انتخاب کرد؛ وضعیت ADR شناسهٔ نصب از Proposed به Accepted با الزام بندهای 3.1–3.6 تغییر یافت و تصمیم در سند Review Gate (§4.1) ثبت شد.
- سند [Implementation Spec v0.1](../architecture/BAARAVAR_INSTALLATION_ID_IMPLEMENTATION_SPEC_v0.1.md) اضافه شد: UUIDv4 خام به‌عنوان نمای canonical، مهاجرت `0045` (جدول کنترل re-key تک‌ردیفه، audit محلی append-only، تریگرهای DB-level با پنجرهٔ تراکنشی)، bootstrap هم‌گرا با `INSERT OR IGNORE` روی `UNIQUE(category,key)`، نگهبانی مسیرهای نوشتن settings، re-key اتمیک CLI، قرارداد آیندهٔ credential، taxonomi خطا، ۹ آزمون پذیرش و traceability با ADR.
- بازبینی read-only اسکیمای `settings` (UNIQUE(category,key) موجود است، STRICT table)، ابزار `ids.New` (UUIDv4 بدون پیشوند) و شماره‌گذاری migrationها (۴۴ فایل، بعدی 0045) روی `main@1166fce1` انجام شد؛ بدون drift نسبت به ممیزی I-1.0. SHAهای blob در سند Spec ثبت شدند.
- قرارداد Catalog/Price Snapshot: تصمیم مالک ثبت شد؛ فیلد `source_instance_id` تا پیاده‌سازی و تأیید واقعی blocked می‌ماند و کارهای I-1.1 آزاد شدند. هیچ فایل در مخازن فرزند تغییر نکرد؛ PR #1 همچنان Open/Draft است.

### 2026-12-23 — Installation ID ADR review gate
- سند بازبینی مستقل برای پیشنهاد Installation ID اضافه شد؛ توصیه: تأیید مدل اصلی با الزام رفع ابهام‌های canonical UUID، حفاظت واقعی settings، bootstrap هم‌زمان، restore-vs-clone، ابطال اعتبارنامه در حالت آفلاین و atomic recovery.
- پیشنهاد ADR همچنان Proposed است و هیچ مجوز پیاده‌سازی ایجاد نشده است.
- PR #1 روی SHA `43f1965c72d23f38ac25c3e30e0fe977b14e8578` باز و Draft است؛ `mergeable=true`، اما برای این SHA هیچ workflow run از نوع pull_request برنگشت و commit status برابر pending با صفر status ثبت‌شده است؛ CI سبز اثبات نشده.

### 2026-12-23 — Installation lifecycle trace
- مسیر دیتابیس CLI از `--db` یا `BARAVAR_DATA_DIR` و مسیر Desktop از `os.UserConfigDir()` تعیین می‌شود.
- startup پس از اتصال، Migration را اجرا می‌کند؛ سرویس Desktop نیز همین DB را باز می‌کند.
- Backup با SQLite `VACUUM INTO` ساخته می‌شود و Restore فایل DB را با فایل موقت و Rename اتمیک جایگزین می‌کند؛ بنابراین شناسهٔ ذخیره‌شده داخل DB در backup/restore عادی حفظ خواهد شد.
- شناسه نصب فعلی وجود ندارد؛ نام/تلفن/آدرس فروشگاه مناسب نیست.
- پیشنهاد ADR برای شناسه immutable داخل settings، حفظ در restore، و re-key صریح در clone در Keyavar ثبت شد.

### 2026-12-23 — I-1.0 currency/unit audit
- از کد و تست‌های Baaravar تأیید شد مبلغ INTEGER بر حسب ریال است؛ تبدیل تومان فقط ×/÷۱۰ برای ورودی/نمایش است.
- ضریب واحد کالا کسر مثبت دقیق numerator/denominator نسبت به واحد پایه است.
- شناسهٔ installation در فایل‌های بررسی‌شده پیدا نشد؛ نام/تلفن/آدرس فروشگاه هویت نصب محسوب نمی‌شوند.
- قرارداد Catalog/Price Snapshot با فیلد amount_rial و source_product_unit_id به‌روزرسانی شد.
- گزارش شواهد و SHAها: [BAARAVAR_I-1.0_CURRENCY_UNIT_INSTALLATION_AUDIT.md](../audits/BAARAVAR_I-1.0_CURRENCY_UNIT_INSTALLATION_AUDIT.md).

### 2026-12-23 — Initial continuity baseline
- تثبیت Keyavar به‌عنوان تنها مرجع canonical برای برنامهٔ یکپارچه‌سازی جاری.
- ثبت اصول Unified / Both / Automatic / Hybrid و مرزهای local-first.
- ثبت وضعیت snapshot مخازن و PRها.
- ثبت یافته‌های اولیهٔ Baaravar/Khabavar و تعریف گام I-1.
- تعیین پروتکل handoff برای ادامهٔ مستقل از نشست و محدودیت توکن.

### Next exact action
1. **اعتبارسنجی I-1.1:** workflow در GitHub فعال است اما برای SHA فعلی هنوز run ثبت نشده و status صفر check دارد. اجرای آن را با push/PR event از یک مسیر مجاز GitHub Actions trigger کن؛ خطاهای واقعی OpenAPI/JSON Schema را اصلاح کن و تا run موفق، I-1.1 را تکمیل‌شده اعلام نکن. بررسی دستی فعلی فقط JSON parsing، ساختار fixture، UUIDv4، cursor، page-size، یکتایی fixture و نسبت‌های کاهش‌یافته را پوشش داده و جایگزین اجرای validator نیست. سپس قرارداد v0.2 را به‌عنوان نامزد برای بازبینی مالک ارائه کن.
2. **T-0 (read-only):** full-repo audit شناسه نصب در Baaravar را با checkout/فایل‌های کامل انجام بده؛ GitHub Code Search فعلی به‌دلیل `incomplete_results=true` برای اثبات نبودن شناسه کافی نیست. نتیجه و SHA فایل‌های بررسی‌شده را در گزارش I-1.0 ثبت کن.
3. پس از تثبیت I-1.1 و T-0، **I-1.2** را در Keyavar آغاز کن: مدل mapping، staging قیمت، مالکیت فیلدها، migration proposal و reconciliation در Khabavar.

گیت Installation ID بسته است: پذیرش با توضیحات (تصمیم مالک 2026-12-23) و مرجع پیاده‌سازی [Implementation Spec v0.1](../architecture/BAARAVAR_INSTALLATION_ID_IMPLEMENTATION_SPEC_v0.1.md). هیچ فایل Baaravar یا Khabavar بدون PR مستقل و تأیید صریح مالک (I-1.5) تغییر نمی‌کند.
