# -*- coding: utf-8 -*-
import os, sys
sys.stdout.reconfigure(encoding='utf-8')

def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content.strip() + '\n')
    print('Created:', path)

# Lesson 6
write('Lessons_Code/Lesson_06_Phishing_Detector/starter_code.py', '''# كود بداية كاشف التصيد
suspicious = ['free', 'gift', 'verify', 'robux', 'login-update']
def check_url(url):
    risk = 0
    if not url.startswith('https://'): risk += 30
    for w in suspicious:
        if w in url.lower(): risk += 25
    return min(risk, 100)

url = input('أدخل الرابط: ')
print('نسبة الخطورة:', check_url(url), '%')
''')

write('Lessons_Code/Lesson_06_Phishing_Detector/solution.py', '''# الحل الكامل لكاشف التصيد الاحتيالي
SUSPICIOUS_WORDS = ['free', 'gift', 'verify', 'update-login', 'robux', 'prize', 'bank']
SUSPICIOUS_TLDS = ['.xyz', '.tk', '.top', '.club', '.click']

def analyze_url(url):
    risk = 0
    reasons = []
    if not url.startswith('https://'):
        risk += 30
        reasons.append('الرابط غير مشفر (لا يستخدم HTTPS)')
    for w in SUSPICIOUS_WORDS:
        if w in url.lower():
            risk += 25
            reasons.append(f'يحتوي على كلمة مشبوهة: {w}')
    for tld in SUSPICIOUS_TLDS:
        if url.lower().endswith(tld) or (tld + '/') in url.lower():
            risk += 20
            reasons.append(f'نطاق مشبوه: {tld}')
    score = min(risk, 100)
    verdict = '🔴 احتيالي خطير' if score >= 60 else ('🟡 مشبوه' if score >= 30 else '🟢 آمن')
    return score, verdict, reasons

print('=== 🎣 كاشف التصيد الاحتيالي ===')
u = input('أدخل الرابط للفحص: ').strip()
s, v, r = analyze_url(u)
print(f'النتيجة: {s}% | {v}')
for w in r: print(' ⚠️', w)
''')

write('Lessons_Code/Lesson_06_Phishing_Detector/test_urls.txt', '''https://google.com
http://free-gift-account-verify.xyz/login
http://192.168.1.10/admin
https://saudi-vision2030.gov.sa
''')

write('Lessons_Code/Lesson_06_Phishing_Detector/README.md', '''# 🎣 الدرس السادس: كاشف التصيد الاحتيالي (Phishing Hunter)
- تحليل الروابط وكشف الهندسة الاجتماعية.
- حساب مؤشر الخطورة.
''')

# Lesson 7
write('Lessons_Code/Lesson_07_Steganography/starter_code.py', '''# كود بداية إخفاء النصوص في الصور
MARKER = b'###SECRET###'
def hide(img_path, secret, out_path):
    with open(img_path, 'rb') as f: data = f.read()
    with open(out_path, 'wb') as f: f.write(data + MARKER + secret.encode('utf-8'))

def read(stego_path):
    with open(stego_path, 'rb') as f: data = f.read()
    pos = data.find(MARKER)
    if pos != -1: return data[pos + len(MARKER):].decode('utf-8')
    return None
''')

write('Lessons_Code/Lesson_07_Steganography/solution.py', '''# الحل الكامل لإخفاء واستخراج البيانات داخل الصور
from PIL import Image, ImageDraw

DELIMITER = b'---SECRET_PAYLOAD---'

def create_badge():
    img = Image.new('RGB', (300, 150), color=(15, 23, 42))
    d = ImageDraw.Draw(img)
    d.text((30, 60), 'TOP SECRET BADGE', fill=(56, 189, 248))
    img.save('Lessons_Code/Lesson_07_Steganography/cover.png')

def hide_secret(img_in, text, img_out):
    with open(img_in, 'rb') as f: data = f.read()
    with open(img_out, 'wb') as f: f.write(data + DELIMITER + text.encode('utf-8'))
    print('✅ تم إخفاء النص داخل:', img_out)

def extract_secret(stego_img):
    with open(stego_img, 'rb') as f: data = f.read()
    pos = data.find(DELIMITER)
    if pos != -1: return data[pos + len(DELIMITER):].decode('utf-8')
    return '❌ لا توجد رسالة مخفية.'

create_badge()
hide_secret('Lessons_Code/Lesson_07_Steganography/cover.png', 'الرمز السري: SAUDI_CYBER_2026', 'Lessons_Code/Lesson_07_Steganography/stego.png')
print('الرسالة المستخرجة:', extract_secret('Lessons_Code/Lesson_07_Steganography/stego.png'))
''')

write('Lessons_Code/Lesson_07_Steganography/README.md', '''# 🖼️ الدرس السابع: فن إخفاء البيانات (Steganography)
- إخفاء البيانات داخل ملفات الصور الرقمية دون إتلافها.
- استخراج البيانات بعد علامة النهاية EOF.
''')

# Lesson 8
write('Lessons_Code/Lesson_08_Digital_Forensics/starter_code.py', '''# كود بداية المحقق الجنائي
from PIL import Image
from PIL.ExifTags import TAGS

def extract(img_path):
    img = Image.open(img_path)
    exif = img._getexif()
    res = {}
    if exif:
        for t, v in exif.items():
            res[TAGS.get(t, t)] = v
    return res
''')

write('Lessons_Code/Lesson_08_Digital_Forensics/solution.py', '''# الحل الكامل للمحقق الجنائي ومنظف الخصوصية
from PIL import Image
from PIL.ExifTags import TAGS

def clean_image(src, out_clean):
    img = Image.open(src)
    data = list(img.getdata())
    clean_img = Image.new(img.mode, img.size)
    clean_img.putdata(data)
    clean_img.save(out_clean)
    print('🛡️ تم حذف جميع بيانات EXIF وحماية الخصوصية:', out_clean)

img = Image.new('RGB', (200, 200), color=(15, 23, 42))
img.save('Lessons_Code/Lesson_08_Digital_Forensics/sample.jpg')
clean_image('Lessons_Code/Lesson_08_Digital_Forensics/sample.jpg', 'Lessons_Code/Lesson_08_Digital_Forensics/clean.jpg')
''')

write('Lessons_Code/Lesson_08_Digital_Forensics/README.md', '''# 🔍 الدرس الثامن: المحقق الجنائي الرقمي والبيانات الوصفية
- استخراج بيانات EXIF من الصور وحماية الخصوصية.
''')

# Lesson 9
write('Lessons_Code/Lesson_09_Log_Analyzer/starter_code.py', '''# كود بداية محلل السجلات
def count_failed(log_file):
    counts = {}
    with open(log_file, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 3:
                ip, status = parts[0], parts[-1]
                if status in ['401', '403']:
                    counts[ip] = counts.get(ip, 0) + 1
    return counts
''')

write('Lessons_Code/Lesson_09_Log_Analyzer/solution.py', '''# الحل الكامل لمحلل سجلات الخادم
def analyze_and_block(log_file, blacklist_file, threshold=3):
    failed = {}
    with open(log_file, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 3:
                ip, status = parts[0], parts[-1]
                if status in ['401', '403']:
                    failed[ip] = failed.get(ip, 0) + 1
    blocked = []
    print('=== 🚨 تقرير الإنذار المبكر بالسيرفر ===')
    for ip, cnt in failed.items():
        if cnt >= threshold:
            print(f'🔴 محظور: الـ IP {ip} فشل {cnt} مرات!')
            blocked.append(ip)
        else:
            print(f'🟡 مراقبة: الـ IP {ip} فشل {cnt} مرات.')
    with open(blacklist_file, 'w', encoding='utf-8') as f:
        for b in blocked: f.write(b + '\\n')
    print('تم تصدير الحظر إلى:', blacklist_file)

sample_log = \"\"\"192.168.1.100 GET /login 401
192.168.1.100 GET /login 401
192.168.1.100 GET /login 401
10.0.0.5 GET /index 200
172.16.1.1 POST /admin 403
\"\"\"
with open('Lessons_Code/Lesson_09_Log_Analyzer/server_access.log', 'w', encoding='utf-8') as f:
    f.write(sample_log.strip())

analyze_and_block('Lessons_Code/Lesson_09_Log_Analyzer/server_access.log', 'Lessons_Code/Lesson_09_Log_Analyzer/firewall_blocklist.txt')
''')

write('Lessons_Code/Lesson_09_Log_Analyzer/server_access.log', '''192.168.1.100 GET /login 401
192.168.1.100 GET /login 401
192.168.1.100 GET /login 401
10.0.0.5 GET /index 200
''')

write('Lessons_Code/Lesson_09_Log_Analyzer/README.md', '''# 🚨 الدرس التاسع: نظام الإنذار المبكر ومحلل السجلات (Log Analyzer)
- قراءة سجلات الخادم وكشف هجمات التخمين.
- تصدير قوائم الحظر لجدار الحماية.
''')

# Lesson 10
write('Lessons_Code/Lesson_10_Final_CTF/ctf_game.py', '''# محرك مسابقة صيد الراية التفاعلي CTF
CHALLENGES = [
    {'id': '1', 'title': 'بطاقة العميل السري', 'desc': \"اكتب رمز العميل 'Falcon' بصيغة AGENT-<NAME>-007\", 'flag': 'FLAG{AGENT-FALCON-007}'},
    {'id': '2', 'title': 'شفرة قيصر', 'desc': \"فك تشفير 'KHOOR FBEHU' بمفتاح 3\", 'flag': 'FLAG{HELLO CYBER}'},
    {'id': '3', 'title': 'البصمة الرقمية', 'desc': \"أول 6 خانات من هاش SHA-256 للكلمة 'Saudi2026'\", 'flag': 'FLAG{2fa661}'},
    {'id': '4', 'title': 'كاشف التصيد', 'desc': 'ما هو الرابط الآمن الرسمي لموقع الرؤية؟', 'flag': 'FLAG{https://saudi-vision2030.gov.sa}'},
    {'id': '5', 'title': 'حارس السجلات', 'desc': 'الراية النهائية لمحاربي الأمن السيبراني: FLAG{SOC_DEFENDER_2026}', 'flag': 'FLAG{SOC_DEFENDER_2026}'}
]

print('=' * 60)
print('🇸🇦 بطولة صيد الراية للأمن السيبراني | Cyber CTF 2026 🇸🇦')
print('=' * 60)
team = input('أدخل اسم الفريق / العميل: ')
score = 0

for ch in CHALLENGES:
    print(f\"\\n[{ch['id']}] {ch['title']}: {ch['desc']}\")
    ans = input('🚩 أدخل الراية (FLAG{...}): ').strip()
    if ans.lower() == ch['flag'].lower():
        print('🎉 إجابة صحيحة! +100 نقطة ⭐')
        score += 100
    else:
        print('❌ إجابة خاطئة.')

print('=' * 60)
print(f'🏅 مبروك للفريق {team}! مجموع النقاط النهائي: {score}/500')
print('=' * 60)
''')

write('Lessons_Code/Lesson_10_Final_CTF/flags_solution.py', '''# حلول مسابقة الـ CTF (خاص بالمدرب)
# 1: FLAG{AGENT-FALCON-007}
# 2: FLAG{HELLO CYBER}
# 3: FLAG{2fa661}
# 4: FLAG{https://saudi-vision2030.gov.sa}
# 5: FLAG{SOC_DEFENDER_2026}
''')

write('Lessons_Code/Lesson_10_Final_CTF/README.md', '''# 🏆 الدرس العاشر: بطولة صيد الراية الكبرى (Cyber CTF Championship)
- تطبيق جميع المفاهيم البرمجية والسيبرانية في لعبة تفاعلية.
''')

print('All code for Lessons 6 to 10 generated successfully!')

