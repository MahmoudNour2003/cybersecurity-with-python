# -*- coding: utf-8 -*-
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# كود بداية محلل السجلات
def count_failed(log_file):
    counts = {}
    with open(log_file, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 3:
                ip, status = parts[0], parts[-1]
                if status in ['401', '403']:
                    counts[ip] = counts.get(ip, 0) + 1
    return counts
