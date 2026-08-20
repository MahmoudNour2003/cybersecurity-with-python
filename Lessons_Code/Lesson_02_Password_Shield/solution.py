# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# 🔐 الحل النموذجي للدرس الثاني: فاحص ومولد كلمات المرور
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
    print("\nالتقييم:", result[1])
else:
    score, verdict, advice = result
    print(f"\nالنقاط : {score}/6")
    print(f"التقييم: {verdict}")
    if advice:
        print("\n💡 نصائح لتحسين كلمة المرور:")
        for a in advice:
            print(f"  • {a}")

print("\n" + "-" * 40)
print("✨ اقتراح كلمة مرور خارقة بديلة:")
print(f"👉 {generate_strong_password()}")
print("-" * 40)
