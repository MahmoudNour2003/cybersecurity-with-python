# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# الحل الكامل لإخفاء واستخراج البيانات داخل الصور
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
