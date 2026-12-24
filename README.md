# Keyavar — Unified Product Ecosystem

کی‌آور مخزن مرجع معماری و هماهنگی اکوسیستم محصولات مستقل زیر یک برند مادر است.

## محصولات
- **Yadavar (یادآور):** تقویم و برنامه‌ریزی شخصی؛ هدف تجاری شامل Android Native با ویجت‌های کاربردی و Responsive Web App.
- **Baaravar (بارآور):** حسابداری و مدیریت فروشگاه با Go و SQLite؛ هسته مستقل، Local-First و کم‌مصرف.
- **Khabavar (خواب‌آور):** نخستین آنلاین‌شاپ مرجع برای آزمون فروش آنلاین، کمپین‌ها و اتصال به کانال‌های فروش؛ در وضعیت فعلی فروشگاه تخصصی حوزه خواب است.
- **Website Builder آینده:** محصولی جداگانه برای استخراج قابلیت‌های عمومی و تکرارپذیر Khabavar و تحویل سایت‌های شخصی‌سازی‌شده؛ فقط پس از اثبات جریان‌های واقعی.
- **Unified Platform Core:** هویت، سازمان، مجوز، اتصال‌ها، رویدادها، همگام‌سازی و ممیزی بین‌محصولی.

## وضعیت و سطح قطعیت محصولات و پلتفرم

این فهرست، جهت‌گیری فعلی اکوسیستم را خلاصه می‌کند و به‌معنای تصویب همه اجزای هدف یا وجود پیاده‌سازی آن‌ها نیست:

- **محصولات موجود:** Baaravar، Yadavar و Khabavar در مخازن مستقل خود توسعه می‌یابند؛ میزان بلوغ و قابلیت‌های قابل اتکای هرکدام باید با ممیزی همان مخزن و SHA مشخص گزارش شود.
- **نقش مرجع Khabavar:** Khabavar فروشگاه تخصصی فعلی و محیط مرجع پیشنهادی برای اثبات جریان‌های تجارت الکترونیکی است؛ این نقش به‌معنای اثبات اتصال عملیاتی به Baaravar، Yadavar یا Marketplaceها نیست.
- **Website Builder:** محصول آینده و مشروط به اثبات جریان‌های قابل‌تکرار Khabavar است؛ در حال حاضر نباید آن را قابلیت موجود Khabavar تلقی کرد.
- **Unified Platform Core:** مجموعه‌ای از قابلیت‌های احتمالی مشترک در سطح اکوسیستم است، نه الزام به ساخت یک سرویس مرکزی واحد. ضرورت، مرز و زمان ایجاد هر قابلیت باید در Discovery و اسناد طراحی تصویب شود.
- **اتصال‌ها و افزونه‌ها:** تا زمان ارائه شواهد آزمون عملیاتی و تأیید قرارداد و مجوزها، در وضعیت پیشنهاد/طراحی باقی می‌مانند.

طبقه‌بندی ادعاها در اسناد Keyavar باید صریح باشد: **موجود در مخزن، آزموده‌شده، مشاهده‌شده در محیط عملیاتی، مصوب مالک، پیشنهادی یا نامعلوم**. وجود سند، کد عمومی، تست واحد یا CI به‌تنهایی اثبات‌کننده عملکرد انتها‌به‌انتها نیست.

## اصول غیرقابل‌مذاکره
1. استقلال اجرایی هر محصول؛ خرابی سرویس مرکزی نباید عملیات پایه محصول محلی را متوقف کند.
2. هسته بارآور آفلاین و قابل اجرا روی سخت‌افزار ضعیف باقی می‌ماند.
3. آنلاین‌شاپ، بازارگاه و افزونه‌های تجاری بارآور امکانات اختیاری/تجاری‌اند، نه وابستگی نسخه پایه.
4. یادآور در بلوغ تجاری دو کلاینت مکمل Android Native و Responsive Web خواهد داشت.
5. کسب‌وکار برای انتشار عمومی فرصت یا تبلیغ باید احراز هویت شود.
6. نمایش فرصت‌ها در یادآور تطبیقی است؛ Sponsored از Organic جداست و پرداخت بر relevance اثر ندارد.
7. مدل افزونه‌ها Hybrid است؛ افزونه ثالث فقط با مجوزدهی، کنترل امنیت و ایزوله‌سازی.
8. هیچ محصولی مستقیماً پایگاه داده محصول دیگر را نمی‌خواند یا تغییر نمی‌دهد.

## حاکمیت چرخه توسعه
- [منشور مأموریت اکوسیستم — v1.0؛ تصویب‌شده 2026-12-24 (OD-10)](docs/PROJECT_CONTROL/ECOSYSTEM_MISSION_CHARTER_v1.0.md)
- [ثبت جهت‌گیری مالک و تصمیم‌های باز اکوسیستم](docs/PROJECT_CONTROL/OWNER_DIRECTION_AND_OPEN_DECISIONS_v0.1.md)
- [ماتریس ردیابی جهت‌گیری مالک، شواهد و گیت‌ها](docs/PROJECT_CONTROL/OWNER_DIRECTION_TRACEABILITY_MATRIX_v0.1.md)
- [ثبت بستهٔ اسناد (Document Pack Register) — پوشش گیت‌های چرخه عمر](docs/PROJECT_CONTROL/DOCUMENT_PACK_REGISTER_v0.1.md)
- [چرخه عمر توسعه و گیت‌های مستندسازی](docs/PROJECT_CONTROL/DEVELOPMENT_LIFECYCLE_AND_DOCUMENT_GATES_v1.0.md)
- [ممیزی فقط‌خواندنی وضعیت چهار مخزن](docs/audits/REPOSITORY_BASELINE_AUDIT_2026-12-23.md)

## اسناد مرجع
- [معماری کلان اکوسیستم](docs/architecture/ECOSYSTEM_ARCHITECTURE_v1.0.md)
- [سند معماری نرم‌افزار — SAD v1.0؛ تصویب‌شده برای مسیر A (KEY-ARCH-003)](docs/architecture/SOFTWARE_ARCHITECTURE_DOCUMENT_v1.0.md)
- [مشخصات نیازمندی‌ها و NFR v1.0 — تصویب‌شده برای مسیر A](docs/PROJECT_CONTROL/REQUIREMENTS_AND_NFR_SPEC_v1.0.md)
- [طراحی امنیت و حریم خصوصی v1.0 — تصویب‌شده برای مسیر A](docs/PROJECT_CONTROL/SECURITY_PRIVACY_DESIGN_v1.0.md)
- [طراحی خطا و بازپخش v1.0 — تصویب‌شده برای مسیر A](docs/PROJECT_CONTROL/FAILURE_REPLAY_DESIGN_v1.0.md)
- [طرح اجرا و آزمون v1.0 — تصویب‌شده برای مسیر A](docs/PROJECT_CONTROL/EXECUTION_AND_TEST_PLAN_v1.0.md)
- [رانبوک و آمادگی عملیاتی v1.0 — تصویب‌شده برای مسیر A](docs/PROJECT_CONTROL/RUNBOOK_OPERATIONAL_READINESS_v1.0.md)
- [طرح پذیرش استانداردها در مخازن محصول (yadavar/baaravar/khabavar) v0.1](docs/PROJECT_CONTROL/PRODUCT_REPOSITORY_STANDARD_ADOPTION_PLAN_v0.1.md)
- [مرزبندی محصولات و Entitlements](docs/architecture/PRODUCT_BOUNDARIES_AND_ENTITLEMENTS_v1.0.md)
- [قراردادهای یکپارچگی](docs/integration/PRODUCT_INTEGRATION_CONTRACTS_v1.0.md)
- [قرارداد اولیه Catalog/Price Snapshot v0.1](docs/integration/CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.1.md)
- [قرارداد تفصیلی Catalog/Price Snapshot v0.2 — نامزد بازبینی](docs/integration/CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.2.md)
- [OpenAPI 3.1 برای Catalog/Price Snapshot](docs/integration/openapi/catalog-price-snapshot.v1.yaml)
- [JSON Schema صفحه Snapshot](docs/integration/schemas/catalog-price-snapshot-page.v1.schema.json)
- [نمونه معتبر Snapshot](docs/integration/examples/catalog-snapshot-page.valid.json)
- [اسکریپت اعتبارسنجی قراردادها](.github/scripts/validate_contracts.py)
- [Workflow اعتبارسنجی قراردادها](.github/workflows/contract-validation.yml)
- [اسکریپت بررسی بهداشت مستندات](.github/scripts/check_docs.py)
- [Workflow بهداشت مستندات](.github/workflows/docs-hygiene.yml)
- [گزارش ممیزی پول، واحد و شناسه نصب بارآور](docs/audits/BAARAVAR_I-1.0_CURRENCY_UNIT_INSTALLATION_AUDIT.md)
- [پیشنهاد چرخه عمر شناسه نصب بارآور](docs/architecture/BAARAVAR_INSTALLATION_ID_LIFECYCLE_ADR_PROPOSAL_v0.1.md)
- [گیت بازبینی و تصمیم ADR شناسه نصب](docs/architecture/BAARAVAR_INSTALLATION_ID_ADR_REVIEW_GATE_v0.1.md)
- [Spec پیاده‌سازی شناسه نصب بارآور](docs/architecture/BAARAVAR_INSTALLATION_ID_IMPLEMENTATION_SPEC_v0.1.md)
- [وضعیت کلان و راهنمای ادامهٔ مستقل از نشست](docs/PROJECT_CONTROL/MASTER_STATE_AND_CONTINUITY_HANDOFF.md)
- [آرشیو تاریخچهٔ نشست‌ها — Handoff §8–§26 (تاریخی)](docs/PROJECT_CONTROL/HANDOFF_SESSION_LOG_2026-12.md)
- [پیش‌نویس کشف مسئله و تعریف هدف اکوسیستم](docs/PROJECT_CONTROL/ECOSYSTEM_DISCOVERY_BRIEF_v0.2.md)
- [تصمیم‌نامهٔ انتخاب اولین مسیر اثبات تجاری A/B/C/D](docs/PROJECT_CONTROL/FIRST_COMMERCIAL_PROOF_JOURNEY_DECISION_BRIEF_v0.1.md)
- [سند اولیهٔ محصول — Initial Product Brief v1.0؛ تصویب‌شده برای مسیر A](docs/PROJECT_CONTROL/INITIAL_PRODUCT_BRIEF_v1.0.md)
- [ثبت شواهد کشف — تفکیک شواهد مخزن/عملیاتی/مشتری/provider/تأیید مالک](docs/PROJECT_CONTROL/DISCOVERY_EVIDENCE_REGISTER_v0.1.md)
- [پروتکل مصاحبه و مشاهدهٔ مشتری](docs/PROJECT_CONTROL/CUSTOMER_DISCOVERY_INTERVIEW_GUIDE_v0.1.md)
- [قالب ثبت هر مصاحبهٔ کشف — قابل پرکردن](docs/PROJECT_CONTROL/DISCOVERY_INTERVIEW_RECORD_TEMPLATE_v0.1.md)
- [اعتبارسنجی Khabavar به‌عنوان Reference Commerce](docs/integration/REFERENCE_COMMERCE_VALIDATION_v1.0.md)

## روش ادامهٔ توسعه
**مخزن Keyavar مرجع canonical برنامهٔ اکوسیستم است.** تصمیم‌ها، قراردادها، ممیزی‌ها، برنامهٔ آزمون، وضعیت PRها و handoffها ابتدا اینجا ثبت می‌شوند. در جریان جاری، مخازن Yadavar، Baaravar و Khabavar فقط برای ممیزی خوانده می‌شوند؛ هیچ تغییر اجرایی در آن‌ها بدون ثبت مشخصات، گیت پذیرش و تأیید مالک انجام نمی‌شود.

در شروع هر نشست، ابتدا [Master State & Continuity Handoff](docs/PROJECT_CONTROL/MASTER_STATE_AND_CONTINUITY_HANDOFF.md) را بخوانید و از بخش **Next exact action** ادامه دهید. پس از هر گام، سند وضعیت و Change Log را به‌روزرسانی کنید تا کار پس از محدودیت نشست یا توکن قابل بازیابی باشد.

## وضعیت
این مخزن مرجع تصمیم‌ها و قراردادهای بین‌محصولی است؛ پیاده‌سازی هر محصول در مخزن خودش باقی می‌ماند. اسناد میان تصمیم‌های محصولی ثبت‌شده، پیشنهادهای فنی و قابلیت‌های واقعاً پیاده‌سازی‌شده تمایز می‌گذارند.
