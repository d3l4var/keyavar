# Keyavar — Master Project State & Continuity Handoff

> این سند نقطهٔ بازیابی و ادامهٔ کار اکوسیستم است. در شروع هر نشست توسعه، ابتدا این سند و سپس اسناد ارجاع‌شده را بخوانید. هیچ تصمیم یا وضعیت مهمی نباید فقط در تاریخچهٔ گفتگو باقی بماند.

- **نسخه سند:** 1.0
- **آخرین ثبت:** 2026-12-23 (Discovery owner direction + read-only repository baseline audit recorded)
- **وضعیت:** Living document — در هر تغییر معماری، قرارداد، وضعیت PR یا گیت پذیرش به‌روزرسانی شود.
- **مخزن مرجع:** `d3l4var/keyavar`
- **شاخه کاری مستندات:** `docs/ecosystem-foundation`
- **قاعده:** تا زمان تصمیم صریح مالک، هیچ PR ادغام نشود و هیچ `main` در مخازن محصول تغییر نکند.

## 1. مأموریت Keyavar

### مأموریت کاری (Draft — نیازمند تکمیل و تأیید مالک)

Keyavar در پی ایجاد اکوسیستمی برای توانمندسازی کسب‌وکارهای ایرانی در فضای دیجیتال است؛ با ارتقا و اتصال محصولات تخصصی موجود، کمک به مدیریت فروشگاه و فروش آنلاین، انتشار رویدادهای کسب‌وکار و فراهم‌کردن مسیر تبدیل راهکارهای اثبات‌شده به محصولات قابل عرضه برای کسب‌وکارهای مختلف.

این متن بازتاب جهت‌گیری شفاهی مالک در 2026-12-23 است؛ هنوز منشور نهایی محصول یا تأیید کامل Discovery محسوب نمی‌شود.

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
| Keyavar | #1 | `docs/ecosystem-foundation` | Open/Draft؛ آخرین head هنگام این ثبت `5c2e78e69a4a922d949e3ee06afce85a6ac70f39`؛ وضعیت mergeability در GitHub هنوز `false` گزارش شده و باید مجدداً بررسی شود | https://github.com/d3l4var/keyavar/pull/1 |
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

این snapshot جایگزین refresh زنده پیش از هر اقدام نیست. هیچ PRی صرفاً به‌دلیل سبز بودن CI یا Draft/mergeable بودن آماده ادغام نیست.

## 6. مسیر جاری: Baaravar → Khabavar (I-1 Catalog/Price Snapshot)

> **وضعیت فعلی: BLOCKED BY DISCOVERY GATE.** اسناد I-1.0/I-1.1، Catalog/Price Snapshot v0.2، OpenAPI/JSON Schema و Installation ID spec موجود در این شاخه صرفاً خروجی‌های ممیزی/اکتشاف فنی هستند. هیچ‌کدام به‌تنهایی نیازمندی محصول، طراحی نهایی یا مجوز پیاده‌سازی محسوب نمی‌شوند. ادامه I-1.2 یا trigger کردن workflow قراردادها تا تکمیل Discovery و اسناد اولیه متوقف است. اگر Discovery نشان دهد مسیر یا قرارداد فعلی مناسب نیست، باید بازطراحی یا کنار گذاشته شود.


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

### وضعیت مراحل I-1
مراحل زیر در نسخه قبلی این handoff به‌عنوان توالی فنی پیشنهاد شده بودند؛ با تصویب قاعده Discovery-first، این توالی فعلاً **اجرا نمی‌شود**. اسناد و خروجی‌های موجود فقط برای شناخت وضعیت فعلی نگهداری می‌شوند.

- I-1.0: گزارش ممیزی پول/واحد/شناسه نصب موجود است و باید در Discovery به‌عنوان شواهد فنی مرجع بررسی شود؛ انجام این ممیزی به معنی تأیید نیازمندی اتصال نیست.
- I-1.1: قرارداد v0.2 و OpenAPI/JSON Schema موجود، provisional technical exploration است؛ CI آن نیز هنوز سبز اثبات نشده است.
- I-1.2 تا I-1.4: mapping، staging، partner credentials و test matrix تا تکمیل اسناد اولیه و توسعه متوقف هستند.
- I-1.5: هرگونه پیاده‌سازی در مخازن محصول علاوه بر Definition of Ready به تأیید صریح و PR مستقل نیاز دارد.

**هیچ‌یک از مراحل فوق Next Action فعلی نیست. Next Action فقط Discovery و تکمیل اسناد محصولی است.**

### معیار پذیرش I-1
- تکرار Snapshot باعث رکورد تکراری نشود.
- تغییر SKU/نام هویت مبدأ را نشکند.
- حذف از یک صفحه به معنی حذف کالا نباشد؛ tombstone/full reconciliation لازم باشد.
- واحد پول/مقیاس یا واحد فروش مبهم به quarantine برود.
- محتوای ویترین بدون مجوز overwrite نشود.
- credential نامعتبر، revoke شده، scope اشتباه و installation اشتباه fail-closed باشند.
- دادهٔ بهای خرید، حاشیه سود، تأمین‌کننده، مشتری و حسابداری صادر نشود.
- اجرای snapshot هیچ اثر جانبی روی موجودی، حسابداری یا سفارش نداشته باشد.

## 7. جریان‌های کاندید برای اعتبارسنجی — هنوز اولویت‌بندی نشده‌اند

1. Baaravar → Khabavar: انتشار انتخابی کاتالوگ/قیمت پایه.
2. Khabavar → Baaravar: پذیرش سفارش آنلاین، رزرو امن، ثبت و reconciliation.
3. Khabavar ↔ Marketplace ایرانی: انتخاب یک provider، بررسی دسترسی رسمی و اثبات انتشار/سفارش.
4. Khabavar → Yadavar: انتشار رویداد کمپین معتبر، زمان‌مند و قابل لغو.
5. Baaravar → Khabavar → Yadavar: نمایش فرصت محصول تخفیف‌دار با provenance قیمت، freshness موجودی و رضایت کاربر.
6. Plugin برای اتصال فروشگاه‌های آماده به Baaravar.
7. Plugin/Publisher برای انتشار رویداد کسب‌وکارها در Yadavar.
8. استخراج قابلیت‌های عمومی Khabavar و تعریف سایت‌ساز پس از اثبات جریان‌های تجارت.

این فهرست ترتیب اجرا نیست. ترتیب باید با ارزش مشتری، ریسک، امکان دسترسی به API/sandbox، هزینه اثبات و معیار موفقیت انتخاب شود.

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

### 2026-12-23 — Owner direction and repository baseline audit
- مالک تأیید کرد هر دو گروه مشتری (فروشگاه سنتیِ در حال ورود به فروش آنلاین و کسب‌وکارِ خواهان حضور دیجیتال از ابتدا) در دامنه هدف‌اند.
- تمرکز آغازین روی سه مخزن موجود Baaravar، Yadavar و Khabavar ثبت شد؛ ارتقا باید با حفظ معماری و چرخه توسعه مستقل هر محصول انجام شود.
- Khabavar به‌عنوان اولین آنلاین‌شاپ مرجع و سایت‌ساز به‌عنوان مرحله آینده پس از اعتبارسنجی جریان‌های واقعی ثبت شد.
- گزارش ممیزی فقط‌خواندنی مخازن و وضعیت PR/CI در [REPOSITORY_BASELINE_AUDIT_2026-12-23.md](../audits/REPOSITORY_BASELINE_AUDIT_2026-12-23.md) اضافه شد.
- وضعیت زنده نشان داد Keyavar main هنوز فقط README دارد؛ Baaravar main از شاخه P0 عقب است؛ PRهای مستنداتی Yadavar از main عقب/منشعب شده‌اند؛ Khabavar CI در دو گیت شکست دارد.
- هیچ کدی در مخازن فرزند تغییر نکرد و هیچ PR ادغام نشد. همه اتصال‌های بین‌محصولی همچنان Proposed/Unproven هستند.
- گام فنی I-1.1 و I-1.2 متوقف شد؛ ابتدا باید Discovery و اسناد اولیه تکمیل و تأیید شوند.

### Next exact action

1. مالک [Discovery Brief v0.2](ECOSYSTEM_DISCOVERY_BRIEF_v0.2.md) و [First Commercial Proof Journey Decision Brief v0.1](FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1.md) را مرور کند و یکی از گزینه‌های A/B/C را انتخاب کند؛ یا گزینه D (تعویق انتخاب و جمع‌آوری شواهد مشتری/ارائه‌دهنده) را برگزیند.
2. پس از انتخاب، فقط همان journey را با یک مشتری/اپراتور واقعی، شواهد workflow فعلی، دادهٔ نمونهٔ پاک‌سازی‌شده و دسترسی واقعی به محیط/API اعتبارسنجی کنیم.
3. مسئله، actors، trigger، مسیر عادی/خطا/لغو، مرز proof، non-goals، داده‌های مالکیتی، مجوز/رضایت، معیارهای موفقیت و مسئولیت پشتیبانی را در اسناد اولیه تکمیل کنیم.
4. اسناد اولیه را برای تأیید صریح مالک ارائه کنیم؛ تنها پس از تأیید، اسناد توسعه، اجرا و Runbook به‌ترتیب تدوین شوند.
5. فقط پس از Definition of Ready و تأیید صریح مالک، برای هر مخزن فرزند PR اجرایی مستقل تعریف شود.

**کارهای متوقف‌شده تا عبور از Discovery:** ادامه Catalog/Price Snapshot v0.2 به‌عنوان طراحی فنی، تکمیل OpenAPI/JSON Schema، I-1.2 mapping/staging، ساخت API/plugin/adapter، migration، credential، deployment یا هر تغییر runtime. CI فعلی قرارداد فنی نیز شکست خورده و باید فقط پس از بازگشایی مجاز گیت طراحی، اصلاح و دوباره ارزیابی شود.

گزارش ممیزی فقط‌خواندنی: [REPOSITORY_BASELINE_AUDIT_2026-12-23.md](../audits/REPOSITORY_BASELINE_AUDIT_2026-12-23.md).
مقایسه جریان‌های اولویت‌دار: [FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1.md](FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1.md).


### 2026-12-23 — First commercial proof journey comparison

- سند [FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1.md](FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1.md) در شاخه PR1 اضافه شد.
- سه گزینه Baaravar → Khabavar catalog/price، Khabavar → marketplace ایرانی، و Khabavar → Yadavar campaign با ارزش فرضی، دشواری اثبات، وابستگی‌ها، ریسک‌ها و non-goals مقایسه شدند؛ هیچ امتیاز عددی یا انتخابی به‌جای مالک ثبت نشد.
- گزینه D برای تعویق انتخاب و جمع‌آوری شواهد بیشتر نیز باز گذاشته شد.
- PR #1 در بازبینی زنده Open/Draft و unmerged بود؛ head پیش از این ثبت a663f216bcae5da06766864f1fdd53ef2a759d2e بود. commit مقایسه: a830712e9e13d59dd9d15968e3b1b8b378a6d266.
- CI روی head قبلی اجرا شد و شکست خورد: workflow Contract Validation، run 51397066616؛ خطا در resolve ارجاع نسبی ./schemas/catalog-price-snapshot-page.v1.schema.json هنگام validate_spec. این خطا به‌عنوان نقص validator/مسیر مرجع ثبت می‌شود، نه اثبات ایراد رفتاری یک اتصال. اصلاح CI و ادامه قرارداد فنی تا عبور از Discovery gate متوقف است.
- هیچ تغییری در main یا مخازن فرزند انجام نشد؛ هیچ پیاده‌سازی یا merge انجام نشد.


## 9. ثبت ادامه کار — 2026-12-23 (پس از refresh زنده)

- PR #1 همچنان Open/Draft و unmerged است؛ main روی 6efc1a84b99da431571867fd41627f1e49dedf4d دست‌نخورده باقی مانده است.
- head شاخه docs/ecosystem-foundation پس از اصلاح اعتبارسنجی قراردادها: 5c2e78e69a4a922d949e3ee06afce85a6ac70f39.
- آخرین اجرای CI قابل مشاهده برای head قبلی، run 51397850015 از workflow «Contract Validation» بود و در مرحله اعتبارسنجی OpenAPI شکست خورد. علت دقیق: مسیر external schema در OpenAPI از پوشه openapi/ با ./schemas/... ارجاع داده شده بود، در حالی که فایل واقعی در پوشه خواهر schemas/ قرار دارد.
- اصلاح محدود و مستنداتی در همین شاخه انجام شد: هر دو ارجاع OpenAPI به ../schemas/catalog-price-snapshot-page.v1.schema.json تغییر یافت و مسیر assertion در validator نیز با همان محل واقعی هم‌راستا شد. این اصلاح فقط ابزار/مسیر اعتبارسنجی را درست می‌کند و به معنی تأیید قرارداد، API یا مجوز پیاده‌سازی نیست.
- برای head جدید هنوز workflow run ثبت نشده بود؛ بنابراین وضعیت CI جدید Pending / not yet observed است، نه سبز. وضعیت mergeability نیز در آخرین خواندن false بود و نباید از روی آن نتیجه قطعی درباره conflict گرفت.
- گام بعدی مجاز: تکمیل Discovery و گردآوری شواهد مشتری/اپراتور و دسترسی واقعی برای گزینه‌های A/B/C، بدون انتخاب مسیر به‌جای مالک. پس از تصمیم مالک، فقط همان journey وارد Initial Product Brief و تحلیل مسیرهای عادی/خطا/لغو می‌شود.
- هیچ تغییری در مخازن Yadavar، Baaravar یا Khabavar انجام نشده و هیچ runtime integration پیاده‌سازی نشده است.
