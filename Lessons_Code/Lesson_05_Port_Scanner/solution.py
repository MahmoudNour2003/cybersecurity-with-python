# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# 🌐 الحل النموذجي للدرس الخامس: فاحص المنافذ والخدمات المتكامل
import socket, time

SERVICES = {
    21: "FTP (نقل الملفات)",
    22: "SSH (الاتصال الآمن)",
    25: "SMTP (البريد الإلكتروني)",
    53: "DNS (نظام أسماء النطاقات)",
    80: "HTTP (مواقع الويب العادية)",
    443: "HTTPS (مواقع الويب المشفرة)",
    8080: "HTTP-Proxy / خادم تطوير محلي"
}

def scan_target(host, ports):
    print("=" * 60)
    print(f"🔍 بدء فحص المنافذ والخدمات للهدف: {host}")
    print(f"🕒 وقت بدء الفحص: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    open_ports = []
    
    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.8)
        
        service_name = SERVICES.get(port, "خدمة مخصصة")
        result = s.connect_ex((host, port))
        
        if result == 0:
            print(f"🟢 المنفذ [{port:5d}] : مفتوح (OPEN)   -> الخدمة: {service_name}")
            open_ports.append(port)
        else:
            print(f"🔴 المنفذ [{port:5d}] : مغلق (CLOSED) -> الخدمة: {service_name}")
        s.close()
        
    print("=" * 60)
    print(f"📊 التقرير النهائي: تم العثور على {len(open_ports)} منفذ مفتوح.")
    print("=" * 60)

# تشغيل الفحص على الجهاز المحلي
scan_target("127.0.0.1", [21, 22, 25, 53, 80, 443, 8080])
