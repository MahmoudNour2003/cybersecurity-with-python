# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# محرك مسابقة صيد الراية التفاعلي CTF
CHALLENGES = [
    {'id': '1', 'title': 'بطاقة العميل السري', 'desc': "اكتب رمز العميل 'Falcon' بصيغة AGENT-<NAME>-007", 'flag': 'FLAG{AGENT-FALCON-007}'},
    {'id': '2', 'title': 'شفرة قيصر', 'desc': "فك تشفير 'KHOOR FBEHU' بمفتاح 3", 'flag': 'FLAG{HELLO CYBER}'},
    {'id': '3', 'title': 'البصمة الرقمية', 'desc': "أول 6 خانات من هاش SHA-256 للكلمة 'Saudi2026'", 'flag': 'FLAG{2fa661}'},
    {'id': '4', 'title': 'كاشف التصيد', 'desc': 'ما هو الرابط الآمن الرسمي لموقع الرؤية؟', 'flag': 'FLAG{https://saudi-vision2030.gov.sa}'},
    {'id': '5', 'title': 'حارس السجلات', 'desc': 'الراية النهائية لمحاربي الأمن السيبراني: FLAG{SOC_DEFENDER_2026}', 'flag': 'FLAG{SOC_DEFENDER_2026}'}
]

print('=' * 60)
print('🇸🇦 بطولة صيد الراية للأمن السيبراني | Cyber CTF 2026 🇸🇦')
print('=' * 60)
team = input('أدخل اسم الفريق / العميل: ')
score = 0

for ch in CHALLENGES:
    print(f"\n[{ch['id']}] {ch['title']}: {ch['desc']}")
    ans = input('🚩 أدخل الراية (FLAG{...}): ').strip()
    if ans.lower() == ch['flag'].lower():
        print('🎉 إجابة صحيحة! +100 نقطة ⭐')
        score += 100
    else:
        print('❌ إجابة خاطئة.')

print('=' * 60)
print(f'🏅 مبروك للفريق {team}! مجموع النقاط النهائي: {score}/500')
print('=' * 60)
