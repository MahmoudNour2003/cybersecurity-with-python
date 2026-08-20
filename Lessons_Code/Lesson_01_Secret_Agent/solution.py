# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# 🕵️‍♂️ الحل النموذجي للدرس الأول: بطاقة العميل السري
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
    
    print("\n" + "═" * 45)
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
    print("\n🚨 تنبيه أمني عاجل: رمز المرور غير صحيح! تم رفض الدخول.")
