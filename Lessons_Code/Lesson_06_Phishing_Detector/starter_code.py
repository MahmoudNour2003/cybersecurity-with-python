# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# كود بداية كاشف التصيد
suspicious = ['free', 'gift', 'verify', 'robux', 'login-update']
def check_url(url):
    risk = 0
    if not url.startswith('https://'): risk += 30
    for w in suspicious:
        if w in url.lower(): risk += 25
    return min(risk, 100)

url = input('أدخل الرابط: ')
print('نسبة الخطورة:', check_url(url), '%')
