# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# 🛡️ مهمة الدرس الرابع: البصمة الرقمية والهاشينغ (كود البداية)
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
