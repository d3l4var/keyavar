# Keyavar — Unified Product Ecosystem

کی‌آور مخزن مرجع معماری و هماهنگی اکوسیستم محصولات مستقل زیر یک برند مادر است.

## محصولات
- **Yadavar (یادآور):** تقویم و برنامه‌ریزی شخصی؛ هدف تجاری شامل Android Native با ویجت‌های کاربردی و Responsive Web App.
- **Baaravar (بارآور):** حسابداری و مدیریت فروشگاه با Go و SQLite؛ هسته مستقل، Local-First و کم‌مصرف.
- **Khabavar (خواب‌آور):** نخستین آنلاین‌شاپ مرجع برای آزمون فروش آنلاین، کمپین‌ها و اتصال به کانال‌های فروش؛ در وضعیت فعلی فروشگاه تخصصی حوزه خواب است.
- **Website Builder آینده:** محصولی جداگانه برای استخراج قابلیت‌های عمومی و تکرارپذیر Khabavar و تحویل سایت‌های شخصی‌سازی‌شده؛ فقط پس از اثبات جریان‌های واقعی.
- **Unified Platform Core:** هویت، سازمان، مجوز، اتصال‌ها، رویدادها، همگام‌سازی و ممیزی بین‌محصولی.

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
- [چرخه عمر توسعه و گیت‌های مستندسازی](docs/PROJECT_CONTROL/DEVELOPMENT_LIFECYCLE_AND_DOCUMENT_GATES_v1.0.md)
- [پیش‌نویس کشف و تعریف مسئله اکوسیستم](docs/PROJECT_CONTROL/ECOSYSTEM_DISCOVERY_BRIEF_v0.1.md)
- [ممیزی فقط‌خواندنی وضعیت چهار مخزن](docs/audits/REPOSITORY_BASELINE_AUDIT_2026-12-23.md)

## اسناد مرجع
- [معماری کلان اکوسیستم](docs/architecture/ECOSYSTEM_ARCHITECTURE_v1.0.md)
- [مرزبندی محصولات و Entitlements](docs/architecture/PRODUCT_BOUNDARIES_AND_ENTITLEMENTS_v1.0.md)
- [قراردادهای یکپارچگی](docs/integration/PRODUCT_INTEGRATION_CONTRACTS_v1.0.md)
- [قرارداد اولیه Catalog/Price Snapshot v0.1](docs/integration/CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.1.md)
- [قرارداد تفصیلی Catalog/Price Snapshot v0.2 — نامزد بازبینی](docs/integration/CATALOG_PRICE_SNAPSHOT_CONTRACT_v0.2.md)
- [OpenAPI 3.1 برای Catalog/Price Snapshot](docs/integration/openapi/catalog-price-snapshot.v1.yaml)
- [JSON Schema صفحه Snapshot](docs/integration/schemas/catalog-price-snapshot-page.v1.schema.json)
- [نمونه معتبر Snapshot](docs/integration/examples/catalog-snapshot-page.valid.json)
- [اسکریپت اعتبارسنجی قراردادها](.github/scripts/validate_contracts.py)
- [Workflow اعتبارسنجی قراردادها](.github/workflows/contract-validation.yml)
- [گزارش ممیزی پول، واحد و شناسه نصب بارآور](docs/audits/BAARAVAR_I-1.0_CURRENCY_UNIT_INSTALLATION_AUDIT.md)
- [پیشنهاد چرخه عمر شناسه نصب بارآور](docs/architecture/BAARAVAR_INSTALLATION_ID_LIFECYCLE_ADR_PROPOSAL_v0.1.md)
- [گیت بازبینی و تصمیم ADR شناسه نصب](docs/architecture/BAARAVAR_INSTALLATION_ID_ADR_REVIEW_GATE_v0.1.md)
- [Spec پیاده‌سازی شناسه نصب بارآور](docs/architecture/BAARAVAR_INSTALLATION_ID_IMPLEMENTATION_SPEC_v0.1.md)
- [وضعیت کلان و راهنمای ادامهٔ مستقل از نشست](docs/PROJECT_CONTROL/MASTER_STATE_AND_CONTINUITY_HANDOFF.md)

## روش ادامهٔ توسعه
**مخزن Keyavar مرجع canonical برنامهٔ اکوسیستم است.** تصمیم‌ها، قراردادها، ممیزی‌ها، برنامهٔ آزمون، وضعیت PRها و handoffها ابتدا اینجا ثبت می‌شوند. در جریان جاری، مخازن Yadavar، Baaravar و Khabavar فقط برای ممیزی خوانده می‌شوند؛ هیچ تغییر اجرایی در آن‌ها بدون ثبت مشخصات، گیت پذیرش و تأیید مالک انجام نمی‌شود.

در شروع هر نشست، ابتدا [Master State & Continuity Handoff](docs/PROJECT_CONTROL/MASTER_STATE_AND_CONTINUITY_HANDOFF.md) را بخوانید و از بخش **Next exact action** ادامه دهید. پس از هر گام، سند وضعیت و Change Log را به‌روزرسانی کنید تا کار پس از محدودیت نشست یا توکن قابل بازیابی باشد.

## وضعیت
این مخزن مرجع تصمیم‌ها و قراردادهای بین‌محصولی است؛ پیاده‌سازی هر محصول در مخزن خودش باقی می‌ماند. اسناد میان تصمیم‌های محصولی ثبت‌شده، پیشنهادهای فنی و قابلیت‌های واقعاً پیاده‌سازی‌شده تمایز می‌گذارند.
