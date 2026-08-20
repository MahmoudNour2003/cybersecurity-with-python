# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# 🛡️ الحل النموذجي للدرس الرابع: كاشف التلاعب بالملفات والهاشينغ
import hashlib, os

def hash_string(text):
    sha = hashlib.sha256()
    sha.update(text.encode('utf-8'))
    return sha.hexdigest()

def hash_file(file_path):
    sha = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(4096):
            sha.update(chunk)
    return sha.hexdigest()

# تجربة عملية على ملفات حقيقية
print("=" * 55)
print("🛡️ نظام التحقق من سلامة وتكامل البيانات (Data Integrity) 🛡️")
print("=" * 55)

orig_file = "Lesson_04_Hash_Integrity/secret_document.txt"
with open(orig_file, "w", encoding="utf-8") as f:
    f.write("وثيقة رسمية: جميع الأنظمة تعمل بأمان وسرية تامة.")

hash_original = hash_file(orig_file)
print(f"📄 الملف الأصلي: secret_document.txt")
print(f"🔑 البصمة الرقمية الأصلية (SHA-256):\n👉 {hash_original}")

# محاكاة هجوم وتعديل مسافة واحدة
tampered_file = "Lesson_04_Hash_Integrity/tampered_document.txt"
with open(tampered_file, "w", encoding="utf-8") as f:
    f.write("وثيقة رسمية: جميع الأنظمة تعمل بأمان وسرية تامة! ")

hash_tampered = hash_file(tampered_file)
print(f"\n📄 الملف المعدل : tampered_document.txt")
print(f"🔑 البصمة بعد التعديل (SHA-256):\n👉 {hash_tampered}")

print("\n" + "=" * 55)
if hash_original == hash_tampered:
    print("🟢 النتيجة: الملف أصلي ولم يتم التلاعب به أبداً.")
else:
    print("🚨 تحذير أمني: تم التلاعب بمحتوى الملف! البصمات غير متطابقة.")
print("=" * 55)
