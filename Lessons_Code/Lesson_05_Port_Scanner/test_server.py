# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# خادم بايثون تجريبي لاختبار فاحص المنافذ
import http.server, socketserver

PORT = 8080
Handler = http.server.SimpleHTTPRequestHandler

print(f"🚀 تم تشغيل الخادم التجريبي على المنفذ: {PORT}")
print("افحص المنفذ الآن باستخدام port_scanner.py ... (اضغط Ctrl+C للإيقاف)")

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    httpd.serve_forever()
