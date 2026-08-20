# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# 🏛️ الحل النموذجي للدرس الثالث: شفرة قيصر وكاسر التشفير الآلي

def caesar_cipher(text, shift, mode='encrypt'):
    result = ""
    if mode == 'decrypt':
        shift = -shift
        
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            new_pos = (ord(char) - start + shift) % 26
            result += chr(start + new_pos)
        else:
            result += char
    return result

def brute_force_caesar(cipher_text):
    print("\n🔍 بدء كسر التشفير الآلي وتجربة الـ 25 مفتاحاً:")
    print("-" * 50)
    for key in range(1, 26):
        attempt = caesar_cipher(cipher_text, key, mode='decrypt')
        print(f"المفتاح [{key:2d}] -> {attempt}")
    print("-" * 50)

# القائمة التفاعلية
print("=" * 50)
print("🏛️ أداة التشفير الكلاسيكي - شفرة قيصر 🏛️")
print("=" * 50)

print("1. تشفير رسالة جديدة")
print("2. فك تشفير رسالة بمفتاح معلوم")
print("3. كسر تشفير رسالة مجهولة المفتاح (Brute Force)")

choice = input("\nاختر العملية (1-3): ").strip()

if choice == "1":
    msg = input("أدخل الرسالة المراد تشفيرها: ")
    key = int(input("أدخل مفتاح الإزاحة (1-25): "))
    print("\n🔒 الرسالة المشفرة:", caesar_cipher(msg, key, mode='encrypt'))
elif choice == "2":
    msg = input("أدخل الرسالة المشفرة: ")
    key = int(input("أدخل المفتاح: "))
    print("\n🔓 الرسالة الأصلية:", caesar_cipher(msg, key, mode='decrypt'))
elif choice == "3":
    msg = input("أدخل الرسالة المشفرة المجهولة: ")
    brute_force_caesar(msg)
else:
    print("خيار غير صحيح!")
