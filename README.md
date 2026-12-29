Last updated: 2026-12-05

# مكتبة simhash للغة APL

مكتبة simhash للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `simhash`.

## التثبيت

```
عمار مكتبة تحميل simhash
```

أو من داخل مشروعك:

```apl
استورد simhash
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `simhash`، فلازم تكون متسطبة:

```
pip install simhash
```

## الكلمات اللي بتضيفها

**12 عنصراً عربياً** (الدوال: 12، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيمهاش_بايتات_إلى_صحيح` | `simhash.bytes_to_int` | دالة |
| `سيمهاش_سيمهاش` | `simhash.Simhash` | دالة |
| `سيمهاش_سيمهاش_بويلد_حسب_فيتوريس` | `simhash.Simhash.build_by_features` | دالة |
| `سيمهاش_سيمهاش_بويلد_حسب_نص` | `simhash.Simhash.build_by_text` | دالة |
| `سيمهاش_سيمهاش_ديستانك` | `simhash.Simhash.distance` | دالة |
| `سيمهاش_سيمهاش_فهرس` | `simhash.SimhashIndex` | دالة |
| `سيمهاش_سيمهاش_فهرس_أضف` | `simhash.SimhashIndex.add` | دالة |
| `سيمهاش_سيمهاش_فهرس_احذف` | `simhash.SimhashIndex.delete` | دالة |
| `سيمهاش_سيمهاش_فهرس_بوكيت_حجم` | `simhash.SimhashIndex.bucket_size` | دالة |
| `سيمهاش_سيمهاش_فهرس_جلب_مفاتيح` | `simhash.SimhashIndex.get_keys` | دالة |
| `سيمهاش_سيمهاش_فهرس_جلب_نير_دوبس` | `simhash.SimhashIndex.get_near_dups` | دالة |
| `سيمهاش_صحيح_إلى_بايتات` | `simhash.int_to_bytes` | دالة |
