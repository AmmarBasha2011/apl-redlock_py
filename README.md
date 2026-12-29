Last updated: 2026-12-07

# مكتبة redlock_py للغة APL

مكتبة redlock للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `redlock`.

## التثبيت

```
عمار مكتبة تحميل redlock_py
```

أو من داخل مشروعك:

```apl
استورد redlock
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `redlock`، فلازم تكون متسطبة:

```
pip install redlock-py
```

## الكلمات اللي بتضيفها

**13 عنصراً عربياً** (الدوال: 13، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريدلوك_ريدلوك` | `redlock.Redlock` | دالة |
| `ريدلوك_ريدلوك_جلب_فريد_يد` | `redlock.Redlock.get_unique_id` | دالة |
| `ريدلوك_ريدلوك_قفل` | `redlock.Redlock.lock` | دالة |
| `ريدلوك_ريدلوك_قفل_ينستانك` | `redlock.Redlock.lock_instance` | دالة |
| `ريدلوك_ريدلوك_ونلوك` | `redlock.Redlock.unlock` | دالة |
| `ريدلوك_ريدلوك_ونلوك_ينستانك` | `redlock.Redlock.unlock_instance` | دالة |
| `ريدلوك_قفل` | `redlock.Lock` | دالة |
| `ريدلوك_كانوت_وبتين_قفل` | `redlock.CannotObtainLock` | دالة |
| `ريدلوك_كلي_سجل` | `redlock.cli.log` | دالة |
| `ريدلوك_كلي_قفل` | `redlock.cli.lock` | دالة |
| `ريدلوك_كلي_مين` | `redlock.cli.main` | دالة |
| `ريدلوك_كلي_ونلوك` | `redlock.cli.unlock` | دالة |
| `ريدلوك_مولتيبل_ريدلوك_استثناء` | `redlock.MultipleRedlockException` | دالة |
