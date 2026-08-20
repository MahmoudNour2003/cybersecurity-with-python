# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# كود بداية المحقق الجنائي
from PIL import Image
from PIL.ExifTags import TAGS

def extract(img_path):
    img = Image.open(img_path)
    exif = img._getexif()
    res = {}
    if exif:
        for t, v in exif.items():
            res[TAGS.get(t, t)] = v
    return res
