# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# الحل الكامل للمحقق الجنائي ومنظف الخصوصية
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
