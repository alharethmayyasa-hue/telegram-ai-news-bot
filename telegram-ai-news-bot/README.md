# 🚀 دليل نشر بوت تليجرام على Railway

## الخطوة 1: رفع المشروع على GitHub

### 1.1 إنشاء مستودع جديد على GitHub
1. اذهب إلى: https://github.com/new
2. اكتب اسم المستودع: `telegram-ai-news-bot`
3. اختر **Public**
4. اضغط **Create repository**

### 1.2 رفع الملفات
افتح Terminal في جهازك وشغل:

```bash
# انتقل لمجلد المشروع
cd telegram-ai-news-bot

# Initialize git
git init

# أضف جميع الملفات
git add .

# عمل commit
git commit -m "Initial commit"

# ربط مع GitHub (استبدل USERNAME باسم حسابك)
git remote add origin https://github.com/USERNAME/telegram-ai-news-bot.git

# رفع الملفات
git branch -M main
git push -u origin main
```

---

## الخطوة 2: إنشاء حساب Railway

1. اذهب إلى: https://railway.app
2. اضغط **Sign Up**
3. سجل بحساب **GitHub** (الأسهل)

---

## الخطوة 3: نشر البوت على Railway

### 3.1 إنشاء مشروع جديد
1. في Railway، اضغط **New Project**
2. اختر **Deploy from GitHub repo**
3. اختر المستودع `telegram-ai-news-bot`

### 3.2 إضافة متغيرات البيئة
1. اضغط على المشروع
2. اذهب إلى **Variables**
3. أضف المتغيرات التالية:

| المتغير | القيمة |
|---------|--------|
| `TELEGRAM_BOT_TOKEN` | `8635581048:AAGiLzGvaEImVr_QRZpvszGxt9XqLA1KJB0` |
| `GOOGLE_API_KEY` | `AIzaSyBInPABMKvLGMc6LY_ui0BseGL1KlZD6VI` |

### 3.3 النشر
- Railway سيبني المشروع تلقائياً
- انتظر حتى يكتمل البناء
- البوت سيعمل تلقائياً!

---

## ✅ للتحقق

1. اذهب إلى: https://t.me/Alharethmayyasa380_bot
2. اضغط **START**
3. يجب أن تصل الأخبار!

---

## 🔄 تحديث البوت

بعد أي تعديل على الكود:

```bash
git add .
git commit -m "Update"
git push
```

Railway سيحدث تلقائياً!

---

## 💰 التكلفة

- **مجاني** حتى 500 ساعة شهرياً
- كافي لتشغيل البوت 24/7
