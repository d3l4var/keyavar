# برنامه اعتبارسنجی پیاده‌سازی مرجع Commerce

شناسه: KEY-INT-REF-001 | نسخه: 1.0 | تاریخ: 2026-12-23  
وضعیت: برنامه اثبات؛ قابلیت‌های اتصال در محصولات مالک باید جداگانه پیاده‌سازی و آزموده شوند.

## 1. نقش Khabavar

Khabavar نخستین Reference Commerce Implementation اکوسیستم Keyavar است. این انتخاب برای کاهش ریسک اتصال‌هاست: ابتدا قراردادهای Baaravar، Commerce و Yadavar در یک فروشگاه مشخص و قابل کنترل آزموده می‌شوند؛ سپس الگو برای فروشگاه‌ها و Marketplaceهای دیگر تعمیم می‌یابد.

Khabavar خود Keyavar Platform Core نیست و نباید وابستگی اجباری برای اجرای مستقل Baaravar یا Yadavar ایجاد کند.

## 2. مسیرهای اثبات

1. **Baaravar → Khabavar:** کاتالوگ/قیمت پایه، snapshot موجودی قابل عرضه، رزرو معتبر، پذیرش سفارش و تطبیق وضعیت.
2. **Khabavar → Marketplace ایرانی:** انتشار listing، sync قیمت/موجودی، ingest سفارش، لغو/مرجوعی و reconciliation.
3. **Khabavar → Yadavar:** رویداد کمپین قابل اعتماد، اعلان Black Friday و lifecycle کمپین.
4. **Baaravar → Khabavar → Yadavar:** محصول تخفیف‌دار با قیمت پایه قابل ردیابی، قیمت کمپین، موجودی تازه، ناشر معتبر و لینک canonical.

## 3. مرز مالکیت

- Baaravar: مرجع کالا/variant پایه، قیمت پایه، موجودی فیزیکی و اسناد مالی.
- Khabavar: مرجع محتوای فروشگاه، انتشار، صفحه محصول، سفارش آنلاین و کمپین فروش.
- Yadavar: مرجع رضایت، context شخصی و نحوه نمایش/تعامل با Opportunity.
- Platform Core: هویت/سازمان، scopes، integration registry، event delivery و audit مشترک؛ فقط در محدوده‌ای که واقعاً ساخته شود.

هیچ دسترسی مستقیم به DB محصول دیگر مجاز نیست. snapshot یا event داده مالک را کپی می‌کند اما مرجع حقیقت را منتقل نمی‌کند.

## 4. قراردادهای الزامی

- Partner API versioned، tenant-scoped و least-privilege.
- Product/variant mapping با external reference پایدار.
- Catalog snapshot read-only شامل source_version و observed_at.
- Availability با freshness_status؛ stale هرگز stock قطعی نیست.
- Reservation command فقط پس از اثبات transaction boundary، idempotency، expiry/release و recovery.
- Event envelope شامل event_id، event_type/version، source، organization_id، occurred_at، correlation_id و payload schema.
- Outbox مبدأ، Inbox مقصد، at-least-once delivery و idempotent business effects.
- Consent برای Yadavar purpose-specific و revocable؛ ناشر فرصت داده خام شخصی را دریافت نمی‌کند.
- Verified publisher gate قبل از انتشار عمومی کمپین؛ Organic/Sponsored شفاف و relevance مستقل از budget.

## 5. معیارهای اثبات

| حوزه | معیار پذیرش |
|---|---|
| Catalog | mapping یکتا، نسخه‌دار، بدون افشای بهای تمام‌شده/حاشیه سود |
| Price | پایه و تخفیف جدا و قابل ردیابی؛ زمان اعتبار صریح |
| Availability | freshness قابل مشاهده؛ stock stale مانع سفارش قطعی |
| Reservation | دو درخواست هم‌زمان برای آخرین واحد فقط یک موفقیت |
| Orders | duplicate/retry بدون اثر دوم؛ وضعیت قابل reconciliation |
| Marketplace | listing/order/withdraw/revoke در provider منتخب با contract test |
| Campaign | شروع/پایان/لغو و timezone دقیق؛ اعلان غیرتکراری |
| Opportunity | قیمت و لینک معتبر؛ consent و relevance؛ expired/stale حذف |
| Resilience | disconnect، retry، DLQ، replay، recovery و revoke |
| Autonomy | Baaravar بدون اتصال همچنان کامل کار کند |

## 6. وضعیت

این سند معیار هدف است، نه اعلام پیاده‌سازی. Khabavar فعلاً به‌عنوان اولین implementation مرجع انتخاب شده؛ آماده بودن اتصال‌های واقعی فقط با شواهد مخزن و E2E اثبات می‌شود. هیچ provider یا قرارداد Marketplace در این سند انتخاب نشده است.

## 7. توالی فرضی و مشروط، نه برنامهٔ مصوب اجرا

توالی زیر صرفاً یک نقشهٔ وابستگی احتمالی برای بحث معماری است و **اولویت، ترتیب تحویل یا مجوز اجرا محسوب نمی‌شود**: I-0 قرارداد و احراز اتصال → I-1 catalog/price snapshot → I-2 availability/reservation/order → I-3 یک Marketplace ایرانی → I-4 campaign events به Yadavar → I-5 discounted-product Opportunity.

انتخاب نخستین journey همچنان در Discovery باز است. هر مسیر باید مستقل از این توالی فرضی، با شواهد مشتری/اپراتور و دسترسی عملیاتی بررسی شود. فقط پس از انتخاب صریح مالک، برای همان مسیر اسناد محصول، طراحی، اجرا و Runbook تهیه می‌شود. هر فاز در آینده gate مستقل خواهد داشت و شکست فاز قبلی مانع ورود به فاز بعدی است.
