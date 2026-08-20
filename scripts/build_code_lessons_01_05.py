# -*- coding: utf-8 -*-
import sys, os
sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = os.path.abspath("Lessons_Code")
os.makedirs(BASE_DIR, exist_ok=True)

def write_file(rel_path, content):
    full_path = os.path.join(BASE_DIR, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Created: {rel_path}")

# ==========================================
# LESSON 01: Secret Agent ID
# ==========================================
L1_STARTER = """# 🕵️‍♂️ مهمة الدرس الأول: بطاقة العميل السري (كود البداية)
# الاسم: __________________
# التاريخ: ________________

print("=== مرحباً بك في أكاديمية الأمن السيبراني للأجيال الواعدة ===")

# TODO 1: استقبل اسم العميل الرمزي من المستخدم باستخدام دالة input()
agent_name = input("أدخل اسمك الرمزي للعميل السري: ")

# TODO 2: استقبل تخصص العميل (دفاع سيبراني / تشفير / شبكات)
specialty = input("اختر تخصصك الأمني: ")

# TODO 3: أنشئ رقماً تعريفياً سرياً يدمج اسم العميل بحروف كبيرة
# تلميح: استخدم f-string ودالة .upper()
agent_id = f"AGENT-{agent_name.upper()}-007"

# TODO 4: اطبع بطاقة الهوية الرقمية بتنسيق احترافي
print("\\n--- 🛡️ بطاقة الهوية السيبرانية 🛡️ ---")
print(f"الاسم الرمزي : {agent_name}")
print(f"الرقم التعريفي: {agent_id}")
print(f"التخصص       : {specialty}")
print("الحالة       : مصرح له بالدفاع والتدريب الأخلاقي")
"""

L1_SOL = """# 🕵️‍♂️ الحل النموذجي للدرس الأول: بطاقة العميل السري
# أكاديمية الأمن السيبراني - فئة 13-16 سنة

print("=" * 55)
print("🇸🇦 أكاديمية الأمن السيبراني للأجيال الواعدة | صيف 2026")
print("=" * 55)

# 1. استقبال بيانات العميل
agent_name = input("👤 أدخل اسمك الرمزي: ").strip()
specialty = input("🛡️ اختر تخصصك (دفاع / تشفير / فحص شبكات): ").strip()
passcode = input("🔑 أدخل الرمز السري للدخول: ").strip()

# 2. التحقق من الهوية وصلاحية العميل
CORRECT_PASSCODE = "Cyber2026"

if passcode == CORRECT_PASSCODE:
    agent_id = f"KSA-AGENT-{agent_name.upper()}-99"
    
    print("\\n" + "═" * 45)
    print("      🛡️ بطاقة العميل السري المعتمدة 🛡️      ")
    print("═" * 45)
    print(f"• الاسم الرمزي  : {agent_name}")
    print(f"• الرقم التعريفي : {agent_id}")
    print(f"• مجال التدريب  : {specialty}")
    print(f"• مستوى التصريح : المستوى 1 (هكر أخلاقي متدرب)")
    print("• الحالة        : 🟢 نشط ومصرح له رسمياً")
    print("═" * 45)
    print("💡 نصيحة أمنية: لا تشارك بياناتك السرية مع أي شخص!")
else:
    print("\\n🚨 تنبيه أمني عاجل: رمز المرور غير صحيح! تم رفض الدخول.")
"""

L1_README = """# 🕵️‍♂️ الدرس الأول: بطاقة العميل السري (Secret Agent ID)

## 🎯 أهداف الدرس:
1. فهم مفهوم القرصنة الأخلاقية (White Hat Hacking) والقوانين والأنظمة السعودية (نظام مكافحة جرائم المعلوماتية).
2. إتقان استخدام الدوال الأساسية في بايثون: `print()` للطباعة و `input()` للإدخال.
3. التعامل مع المتغيرات (Variables) والتحويل النصي `f-strings` و `.upper()`.
4. بناء أول برنامج تفاعلي لتوليد بطاقة هوية سيبرانية رقمية.

## 🚀 كيفية تشغيل الكود:
```bash
python starter_code.py
# أو تشغيل الحل الكامل:
python solution.py
```

## ⚔️ التحدي الإضافي:
- أضف عداداً يتيح 3 محاولات فقط لإدخال الرمز السري قبل إغلاق البرنامج.
"""

write_file("Lesson_01_Secret_Agent/starter_code.py", L1_STARTER)
write_file("Lesson_01_Secret_Agent/solution.py", L1_SOL)
write_file("Lesson_01_Secret_Agent/README.md", L1_README)

# ==========================================
# LESSON 02: Password Shield
# ==========================================
L2_STARTER = """# 🔐 مهمة الدرس الثاني: فاحص ومولد كلمات المرور (كود البداية)
import random, string

print("=== 🔐 أداة حارس القلعة لفحص كلمات المرور ===")

def check_password_strength(password):
    score = 0
    # TODO 1: افحص طول كلمة المرور (إذا كانت 8 خانات أو أكثر أضف نقطة)
    if len(password) >= 8:
        score += 1
        
    # TODO 2: افحص وجود حرف كبير (Uppercase)
    if any(c.isupper() for c in password):
        score += 1
        
    # TODO 3: افحص وجود رقم (Digit)
    if any(c.isdigit() for c in password):
        score += 1
        
    # TODO 4: أرجع التقييم بناءً على النقاط (ضعيفة / متوسطة / قوية)
    if score == 3:
        return "🟢 كلمة مرور قوية"
    else:
        return "🔴 كلمة مرور تحتاج تحسين"

pwd = input("أدخل كلمة مرور لفحصها: ")
print("النتيجة:", check_password_strength(pwd))
"""

L2_SOL = """# 🔐 الحل النموذجي للدرس الثاني: فاحص ومولد كلمات المرور
import random, string

BLACKLIST = ["123456", "password", "saudi123", "admin", "qwerty", "12345678"]

def check_password(pwd):
    # 1. فحص قائمة الحظر السوداء
    if pwd.lower() in BLACKLIST:
        return 0, "🔴 خطيرة جداً! هذه الكلمة من أشهر الكلمات المخترقة في العالم!"
        
    score = 0
    advice = []
    
    # 2. فحص المعايير الأمنية
    if len(pwd) >= 10:
        score += 2
    elif len(pwd) >= 8:
        score += 1
    else:
        advice.append("اجعل كلمة المرور أطول من 10 خانات")
        
    if any(c.isupper() for c in pwd):
        score += 1
    else:
        advice.append("أضف حرفاً كبيراً (Uppercase)")
        
    if any(c.islower() for c in pwd):
        score += 1
    else:
        advice.append("أضف حرفاً صغيراً (Lowercase)")
        
    if any(c.isdigit() for c in pwd):
        score += 1
    else:
        advice.append("أضف أرقاماً (0-9)")
        
    if any(c in "!@#$%^&*()_+-=" for c in pwd):
        score += 1
    else:
        advice.append("أضف رمزاً خاصاً مثل (! @ # $ %)")
        
    # 3. تحديد التقييم النهائي
    if score >= 5:
        verdict = "🟢 خارقة وآمنة جداً (Brute Force Proof)"
    elif score >= 3:
        verdict = "🟡 متوسطة - مقبولة لكن يمكن تحسينها"
    else:
        verdict = "🔴 ضعيفة - يسهل كسرها في ثوانٍ!"
        
    return score, verdict, advice

def generate_strong_password(length=14):
    chars = string.ascii_letters + string.digits + "!@#$%^&*()_+"
    return ''.join(random.choice(chars) for _ in range(length))

# تجربة الأداة التفاعلية
print("=" * 50)
print("🛡️ أداة فحص وتوليد كلمات المرور السيبرانية 🛡️")
print("=" * 50)

user_pwd = input("🔑 أدخل كلمة المرور لفحصها: ").strip()
result = check_password(user_pwd)

if len(result) == 2:
    print("\\nالتقييم:", result[1])
else:
    score, verdict, advice = result
    print(f"\\nالنقاط : {score}/6")
    print(f"التقييم: {verdict}")
    if advice:
        print("\\n💡 نصائح لتحسين كلمة المرور:")
        for a in advice:
            print(f"  • {a}")

print("\\n" + "-" * 40)
print("✨ اقتراح كلمة مرور خارقة بديلة:")
print(f"👉 {generate_strong_password()}")
print("-" * 40)
"""

L2_README = """# 🔐 الدرس الثاني: حارس القلعة وفاحص كلمات المرور

## 🎯 أهداف الدرس:
1. فهم هجمات القوة الغاشمة (Brute Force Attacks) وهجمات القاموس.
2. استخدام الشروط المتعددة `if / elif / else` والعمليات المنطقية `and / or`.
3. استخدام مكتبتي `random` و `string` في بايثون.
4. توليد كلمات مرور معقدة وعشوائية لا يمكن التنبؤ بها.

## 🚀 تشغيل الكود:
```bash
python solution.py
```
"""

write_file("Lesson_02_Password_Shield/starter_code.py", L2_STARTER)
write_file("Lesson_02_Password_Shield/solution.py", L2_SOL)
write_file("Lesson_02_Password_Shield/README.md", L2_README)

# ==========================================
# LESSON 03: Caesar Cipher
# ==========================================
L3_STARTER = """# 🏛️ مهمة الدرس الثالث: شفرة قيصر (كود البداية)
print("=== 🏛️ تطبيق تشفير وفك تشفير شفرة قيصر ===")

def caesar(text, shift):
    result = ""
    # TODO: مر على كل حرف في النص وأزحه بمقدار shift
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            # معادلة الإزاحة مع الدوران % 26
            new_char = chr((ord(char) - start + shift) % 26 + start)
            result += new_char
        else:
            result += char
    return result

message = "HELLO CYBER AGENT"
key = 3

encrypted = caesar(message, key)
print("النص المشفر:", encrypted)
"""

L3_SOL = """# 🏛️ الحل النموذجي للدرس الثالث: شفرة قيصر وكاسر التشفير الآلي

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
    print("\\n🔍 بدء كسر التشفير الآلي وتجربة الـ 25 مفتاحاً:")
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

choice = input("\\nاختر العملية (1-3): ").strip()

if choice == "1":
    msg = input("أدخل الرسالة المراد تشفيرها: ")
    key = int(input("أدخل مفتاح الإزاحة (1-25): "))
    print("\\n🔒 الرسالة المشفرة:", caesar_cipher(msg, key, mode='encrypt'))
elif choice == "2":
    msg = input("أدخل الرسالة المشفرة: ")
    key = int(input("أدخل المفتاح: "))
    print("\\n🔓 الرسالة الأصلية:", caesar_cipher(msg, key, mode='decrypt'))
elif choice == "3":
    msg = input("أدخل الرسالة المشفرة المجهولة: ")
    brute_force_caesar(msg)
else:
    print("خيار غير صحيح!")
"""

L3_README = """# 🏛️ الدرس الثالث: شفرة قيصر وأسرار علم التشفير

## 🎯 أهداف الدرس:
1. فهم مبادئ علم التشفير (Cryptography) والتشفير المتناظر.
2. استخدام الحلقات التكرارية `for loop` ومعالجة النصوص.
3. فهم جدول كود ASCII واستخدام الدالتين `ord()` و `chr()`.
4. بناء أداة كسر التشفير بالتخمين التلقائي لجميع المفاتيح (Brute Force Cracker).

## 🚀 تشغيل الكود:
```bash
python solution.py
```
"""

write_file("Lesson_03_Caesar_Cipher/starter_code.py", L3_STARTER)
write_file("Lesson_03_Caesar_Cipher/solution.py", L3_SOL)
write_file("Lesson_03_Caesar_Cipher/secret_message.txt", "KHOOR VDXGL FBEHU DJHQWV 2026")
write_file("Lesson_03_Caesar_Cipher/README.md", L3_README)

# ==========================================
# LESSON 04: Hash Integrity Checker
# ==========================================
L4_STARTER = """# 🛡️ مهمة الدرس الرابع: البصمة الرقمية والهاشينغ (كود البداية)
import hashlib

def get_hash(text):
    # TODO: احسب هاش SHA-256 للنص
    sha = hashlib.sha256()
    sha.update(text.encode('utf-8'))
    return sha.hexdigest()

text1 = "Transfer 500 SAR"
text2 = "Transfer 5000 SAR"

print("هاش النص الأول:", get_hash(text1))
print("هاش النص الثاني:", get_hash(text2))
"""

L4_SOL = """# 🛡️ الحل النموذجي للدرس الرابع: كاشف التلاعب بالملفات والهاشينغ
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
print(f"🔑 البصمة الرقمية الأصلية (SHA-256):\\n👉 {hash_original}")

# محاكاة هجوم وتعديل مسافة واحدة
tampered_file = "Lesson_04_Hash_Integrity/tampered_document.txt"
with open(tampered_file, "w", encoding="utf-8") as f:
    f.write("وثيقة رسمية: جميع الأنظمة تعمل بأمان وسرية تامة! ")

hash_tampered = hash_file(tampered_file)
print(f"\\n📄 الملف المعدل : tampered_document.txt")
print(f"🔑 البصمة بعد التعديل (SHA-256):\\n👉 {hash_tampered}")

print("\\n" + "=" * 55)
if hash_original == hash_tampered:
    print("🟢 النتيجة: الملف أصلي ولم يتم التلاعب به أبداً.")
else:
    print("🚨 تحذير أمني: تم التلاعب بمحتوى الملف! البصمات غير متطابقة.")
print("=" * 55)
"""

L4_README = """# 🛡️ الدرس الرابع: البصمة الرقمية والهاشينغ (Data Integrity)

## 🎯 أهداف الدرس:
1. فهم مفهوم تكامل البيانات (Data Integrity) والفرق بين الهاش والتشفير.
2. استخدام مكتبة `hashlib` المدمجة لحساب هاش SHA-256 و MD5.
3. قراءة الملفات في الوضع الثنائي `rb` (Binary Mode).
4. بناء أداة لاكتشاف أي تلاعب أو تعديل بالملفات الرقمية.

## 🚀 تشغيل الكود:
```bash
python solution.py
```
"""

write_file("Lesson_04_Hash_Integrity/starter_code.py", L4_STARTER)
write_file("Lesson_04_Hash_Integrity/solution.py", L4_SOL)
write_file("Lesson_04_Hash_Integrity/secret_document.txt", "تقرير أمني مصرح للعملاء السريين فقط.")
write_file("Lesson_04_Hash_Integrity/README.md", L4_README)

# ==========================================
# LESSON 05: Port Scanner
# ==========================================
L5_STARTER = """# 🌐 مهمة الدرس الخامس: فاحص المنافذ (كود البداية)
import socket

target = "127.0.0.1" # الجهاز المحلي بأمان
port = 80

# TODO: أنشئ socket وافحص هل المنفذ مفتوح
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(1.0)

result = s.connect_ex((target, port))
if result == 0:
    print(f"المنفذ {port} مفتوح!")
else:
    print(f"المنفذ {port} مغلق.")
s.close()
"""

L5_SOL = """# 🌐 الحل النموذجي للدرس الخامس: فاحص المنافذ والخدمات المتكامل
import socket, time

SERVICES = {
    21: "FTP (نقل الملفات)",
    22: "SSH (الاتصال الآمن)",
    25: "SMTP (البريد الإلكتروني)",
    53: "DNS (نظام أسماء النطاقات)",
    80: "HTTP (مواقع الويب العادية)",
    443: "HTTPS (مواقع الويب المشفرة)",
    8080: "HTTP-Proxy / خادم تطوير محلي"
}

def scan_target(host, ports):
    print("=" * 60)
    print(f"🔍 بدء فحص المنافذ والخدمات للهدف: {host}")
    print(f"🕒 وقت بدء الفحص: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    open_ports = []
    
    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.8)
        
        service_name = SERVICES.get(port, "خدمة مخصصة")
        result = s.connect_ex((host, port))
        
        if result == 0:
            print(f"🟢 المنفذ [{port:5d}] : مفتوح (OPEN)   -> الخدمة: {service_name}")
            open_ports.append(port)
        else:
            print(f"🔴 المنفذ [{port:5d}] : مغلق (CLOSED) -> الخدمة: {service_name}")
        s.close()
        
    print("=" * 60)
    print(f"📊 التقرير النهائي: تم العثور على {len(open_ports)} منفذ مفتوح.")
    print("=" * 60)

# تشغيل الفحص على الجهاز المحلي
scan_target("127.0.0.1", [21, 22, 25, 53, 80, 443, 8080])
"""

L5_SERVER = """# خادم بايثون تجريبي لاختبار فاحص المنافذ
import http.server, socketserver

PORT = 8080
Handler = http.server.SimpleHTTPRequestHandler

print(f"🚀 تم تشغيل الخادم التجريبي على المنفذ: {PORT}")
print("افحص المنفذ الآن باستخدام port_scanner.py ... (اضغط Ctrl+C للإيقاف)")

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    httpd.serve_forever()
"""

L5_README = """# 🌐 الدرس الخامس: مستكشف الشبكات وفاحص المنافذ (Port Scanner)

## 🎯 أهداف الدرس:
1. فهم عناوين الـ IP وأرقام المنافذ (Ports) وأشهر خدمات الشبكة.
2. استخدام مكتبة `socket` في بايثون لإنشاء اتصالات TCP.
3. معالجة مهلة الاتصال `settimeout()` لتسريع عملية الفحص.
4. بناء فاحص منافذ أخلاقي لفحص الأجهزة المحلية بأمان.

## 🚀 تشغيل الكود:
```bash
# 1. في نافذة Terminal أولى، شغل الخادم التجريبي:
python test_server.py

# 2. في نافذة Terminal ثانية، شغل فاحص المنافذ:
python solution.py
```
"""

write_file("Lesson_05_Port_Scanner/starter_code.py", L5_STARTER)
write_file("Lesson_05_Port_Scanner/solution.py", L5_SOL)
write_file("Lesson_05_Port_Scanner/test_server.py", L5_SERVER)
write_file("Lesson_05_Port_Scanner/README.md", L5_README)

print("Lessons 1 to 5 code packages created successfully.")
