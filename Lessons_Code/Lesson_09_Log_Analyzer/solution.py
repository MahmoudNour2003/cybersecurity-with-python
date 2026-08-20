# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# الحل الكامل لمحلل سجلات الخادم
def analyze_and_block(log_file, blacklist_file, threshold=3):
    failed = {}
    with open(log_file, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 3:
                ip, status = parts[0], parts[-1]
                if status in ['401', '403']:
                    failed[ip] = failed.get(ip, 0) + 1
    blocked = []
    print('=== 🚨 تقرير الإنذار المبكر بالسيرفر ===')
    for ip, cnt in failed.items():
        if cnt >= threshold:
            print(f'🔴 محظور: الـ IP {ip} فشل {cnt} مرات!')
            blocked.append(ip)
        else:
            print(f'🟡 مراقبة: الـ IP {ip} فشل {cnt} مرات.')
    with open(blacklist_file, 'w', encoding='utf-8') as f:
        for b in blocked: f.write(b + '\n')
    print('تم تصدير الحظر إلى:', blacklist_file)

sample_log = """192.168.1.100 GET /login 401
192.168.1.100 GET /login 401
192.168.1.100 GET /login 401
10.0.0.5 GET /index 200
172.16.1.1 POST /admin 403
"""
with open('Lessons_Code/Lesson_09_Log_Analyzer/server_access.log', 'w', encoding='utf-8') as f:
    f.write(sample_log.strip())

analyze_and_block('Lessons_Code/Lesson_09_Log_Analyzer/server_access.log', 'Lessons_Code/Lesson_09_Log_Analyzer/firewall_blocklist.txt')
