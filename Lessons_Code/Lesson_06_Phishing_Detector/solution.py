# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# الحل الكامل لكاشف التصيد الاحتيالي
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
