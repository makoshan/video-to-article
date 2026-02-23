#!/usr/bin/env python3
"""Step 2: 清理 VTT 字幕"""
import re
import sys

def clean_vtt(vtt_file):
    with open(vtt_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    lines = []
    seen = set()
    
    for line in content.split('\n'):
        # 跳过时间戳
        if re.match(r'\d{2}:\d{2}:\d{2}', line):
            continue
        if line.startswith(('WEBVTT', 'Kind:', 'Language:')):
            continue
        
        # 移除 HTML 标签
        line = re.sub(r'<[^>]+>', '', line).strip()
        
        # 去重同时保留顺序
        if line and line not in seen:
            seen.add(line)
            lines.append(line)
    
    return '\n'.join(lines)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python 2_clean.py <vtt_file>")
        sys.exit(1)
    print(clean_vtt(sys.argv[1]))
