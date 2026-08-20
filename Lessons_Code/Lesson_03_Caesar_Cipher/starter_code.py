# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# 🏛️ مهمة الدرس الثالث: شفرة قيصر (كود البداية)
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
