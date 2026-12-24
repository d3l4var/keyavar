# قراردادهای یکپارچگی بین محصولات

شناسه: KEY-INT-001 | نسخه: 1.0 | وضعیت: طراحی پیشنهادی؛ قابلیت اجرایی فرض نشده

## 1. قواعد
1. هر محصول API/Adapter مالک خود را ارائه می‌کند؛ دسترسی مستقیم به DB محصول دیگر ممنوع است.
2. Query/Command فوری از API و اعلان تغییرات از Event استفاده می‌کند.
3. command دارای actor، organization، scope، idempotency_key و correlation_id است.
4. payloadها نسخه‌دار و حداقلی‌اند؛ انتشار Event فقط پس از commit موفق.
5. مصرف‌کننده باید تکرار، تأخیر، ترتیب نامطمئن و replay را مدیریت کند.

## 2. رویداد استاندارد
~~~json
{
  "specversion": "1.0",
  "id": "event-uuid",
  "type": "com.keyavar.baaravar.catalog.snapshot-published.v1",
  "source": "baaravar",
  "subject": "product/opaque-id",
  "time": "2026-12-23T12:00:00Z",
  "data": {
    "organization_id": "org-uuid",
    "schema_version": 1,
    "correlation_id": "correlation-uuid",
    "payload": {}
  }
}
~~~

## 3. Baaravar → Commerce
### Catalog Snapshot (read-only)
فیلدهای مجاز پیشنهادی: external_product_ref، SKU/barcode با مجوز، عنوان، دسته، قیمت پایه و ارز، طبقه‌بندی مالیاتی لازم برای کانال، media reference، version و published_at.
اطلاعات بهای تمام‌شده، حاشیه سود، طرف حساب، شماره اسناد و تاریخچه حسابداری هرگز در خروجی عمومی نیستند.

### Availability Snapshot
physical quantity برای مصرف‌کننده عمومی افشا نمی‌شود. available_to_channel فقط با safety stock و رزروهای معتبر محاسبه می‌شود. observed_at، source_version و freshness_status الزامی‌اند. Snapshot قدیمی موجودی قطعی نیست.

### Reservation / Order
رزرو موجودی و ثبت سفارش آنلاین در Baravar قابلیت موجود فرض نمی‌شود. پیش از پیاده‌سازی باید مرز تراکنش، API، idempotency، expiry/release و recovery طراحی و E2E آزموده شوند. پیشنهاد یا کلیک، موجودی را رزرو نمی‌کند.

## 4. Commerce → Baaravar
Commerce سفارش را از مسیر command مجاز ارسال می‌کند؛ Baravar مرجع ثبت عملیاتی و مالی است. تکرار command نباید اثر مالی دوم بسازد. رد/تأخیر باید به وضعیت سفارش قابل بازیابی منجر شود.

## 5. Baaravar → Yadavar
رویدادهای مجاز می‌توانند شامل low_stock_alert (فقط برای اعضای مجاز سازمان)، order_due، delivery_due، business_event_published و supplier_follow_up_due باشند. هر رویداد ابتدا Notification/Activity/Action Item طبقه‌بندی می‌شود؛ تبدیل خودکار به Task یا Calendar Entry بدون قاعده/رضایت مجاز نیست.

## 6. Yadavar → Opportunity Engine
Context فقط context_type، categories، scope، time_window اختیاری، location_scope رضایت‌محور، budget اختیاری، consent_purpose و expires_at را حمل می‌کند. متن کامل Task/Note و جزئیات تقویم خصوصی ممنوع است.

## 7. اعتماد و امنیت
OIDC/OAuth2 و PKCE برای public clients؛ scope مستقل؛ revocation سریع؛ tenant isolation؛ audit. ناشر فرصت شناسه کاربر یا داده خام Context را دریافت نمی‌کند. کسب‌وکار ناشر باید احراز هویت شده باشد. Sponsored content برچسب روشن دارد.

## 8. قابلیت اطمینان
Outbox در تولیدکننده؛ Inbox و unique event_id در مصرف‌کننده؛ exponential backoff؛ DLQ؛ replay محدود؛ idempotency روی commandهای مالی و رزرو؛ aggregate version برای ترتیب. Retry بی‌نهایت ممنوع.

## 9. آزمون‌های پذیرش
1. قطع اینترنت Baravar: فروش محلی انجام و بعداً snapshot مجاز منتشر شود.
2. Snapshot قدیمی: موجودی نامطمئن نمایش داده شود و سفارش قطعی بدون رزرو معتبر انجام نشود.
3. Duplicate order command: فقط یک اثر مالی/عملیاتی ایجاد شود.
4. Revoked integration: command بعدی رد و queue متوقف/قابل بررسی شود.
5. Consent لغوشده: Context جدید ارسال نشود.
6. ناشر احرازنشده: انتشار عمومی/کمپین رد شود.
7. بودجه کمپین relevance score را تغییر ندهد.
8. Baravar بدون افزونه: همه سناریوهای پایه همچنان کار کنند.

## 10. وضعیت
این سند قرارداد طراحی است، نه اعلام وجود endpoint یا قابلیت اجرایی. هر endpoint، reservation، marketplace connector و event publisher فقط پس از پیاده‌سازی و تست قراردادی/E2E در مخزن مالک قابل اعلام به‌عنوان قابلیت موجود است.
