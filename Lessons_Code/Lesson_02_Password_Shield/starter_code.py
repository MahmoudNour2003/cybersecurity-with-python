# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# 🔐 مهمة الدرس الثاني: فاحص ومولد كلمات المرور (كود البداية)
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
