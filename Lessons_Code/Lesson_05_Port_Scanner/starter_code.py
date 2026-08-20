# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# 🌐 مهمة الدرس الخامس: فاحص المنافذ (كود البداية)
import socket

target = "127.0.0.1" # الجهاز المحلي بأمان
port = 80

# TODO: أنشئ socket وافحص هل المنفذ مفتوح
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(1.0)

result = s.connect_ex((target, port))
if result == 0:
    print(f"المنفذ {port} مفتوح!")
else:
    print(f"المنفذ {port} مغلق.")
s.close()
