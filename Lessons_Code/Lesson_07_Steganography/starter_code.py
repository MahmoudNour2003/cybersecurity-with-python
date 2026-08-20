# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# كود بداية إخفاء النصوص في الصور
MARKER = b'###SECRET###'
def hide(img_path, secret, out_path):
    with open(img_path, 'rb') as f: data = f.read()
    with open(out_path, 'wb') as f: f.write(data + MARKER + secret.encode('utf-8'))

def read(stego_path):
    with open(stego_path, 'rb') as f: data = f.read()
    pos = data.find(MARKER)
    if pos != -1: return data[pos + len(MARKER):].decode('utf-8')
    return None
