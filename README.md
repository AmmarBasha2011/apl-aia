# مكتبة aia للغة APL

مكتبة aia للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aia`.

## التثبيت

```
عمار مكتبة تحميل aia
```

أو من داخل مشروعك:

```apl
استورد aia
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aia`، فلازم تكون متسطبة:

```
pip install aia
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 15، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يا_AIA_خطأ` | `aia.AIAError` | دالة |
| `يا_AIA_دونلود_خطأ` | `aia.AIADownloadError` | دالة |
| `يا_AIA_ستشيم_خطأ` | `aia.AIASchemeError` | دالة |
| `يا_AIA_سيسيون` | `aia.AIASession` | دالة |
| `يا_AIA_سيسيون_دونلود` | `aia.AIASession.download` | دالة |
| `يا_AIA_سيسيون_سل_كونتيكست_فروم_هوست` | `aia.AIASession.ssl_context_from_host` | دالة |
| `يا_AIA_سيسيون_سل_كونتيكست_فروم_ورل` | `aia.AIASession.ssl_context_from_url` | دالة |
| `يا_AIA_سيسيون_فاليدات_سيرتيفيكات_سلسلة` | `aia.AIASession.validate_certificate_chain` | دالة |
| `يا_AIA_سيسيون_كاداتا_فروم_ورل` | `aia.AIASession.cadata_from_url` | دالة |
| `يا_AIA_سيسيون_ورلوبين` | `aia.AIASession.urlopen` | دالة |
| `يا_AIA_سيسيون_يا_تشاس` | `aia.AIASession.aia_chase` | دالة |
| `يا_دونلود_خطأ` | `aia.DownloadError` | دالة |
| `يا_طريقة_مخزّنة` | `aia.CachedMethod` | دالة |
| `يا_وبينسل_جلب_سيرت_معلومات` | `aia.openssl_get_cert_info` | دالة |
| `يا_ينفاليد_CA_خطأ` | `aia.InvalidCAError` | دالة |
| `يا_افتراضي_USER_AGENT` | `aia.DEFAULT_USER_AGENT` | ثابت |
