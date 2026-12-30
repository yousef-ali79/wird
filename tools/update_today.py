#!/usr/bin/env python3
"""Writes today.txt from the dated wird data, in Cairo time."""
import json, datetime, os, sys
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def main():
    now = datetime.datetime.now(ZoneInfo('Africa/Cairo'))
    day = now.date()
    path = os.path.join(ROOT, 'days', f'{day.year}-{day.month:02d}.json')
    if not os.path.exists(path):
        print(f'no data file for {day}', file=sys.stderr)
        return 1
    data = json.load(open(path, encoding='utf-8'))
    text = data.get(day.isoformat())
    if not text:
        print(f'no entry for {day}', file=sys.stderr)
        return 1
    out = os.path.join(ROOT, 'today.txt')
    old = open(out, encoding='utf-8').read() if os.path.exists(out) else None
    if old != text + '\n':
        open(out, 'w', encoding='utf-8').write(text + '\n')
        print(f'updated today.txt for {day}')
    else:
        print(f'today.txt already current for {day}')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
