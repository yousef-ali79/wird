#!/usr/bin/env python3
"""Writes today.txt for the 3-page and 5-page paces, in Cairo time."""
import json, datetime, os, sys
from zoneinfo import ZoneInfo
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def main():
    day = datetime.datetime.now(ZoneInfo('Africa/Cairo')).date()
    rc = 0
    for pace in (3, 5):
        path = os.path.join(ROOT, f'p{pace}', 'days', f'{day.year}-{day.month:02d}.json')
        out = os.path.join(ROOT, f'p{pace}', 'today.txt')
        if not os.path.exists(path):
            print(f'no data for p{pace} {day}', file=sys.stderr); rc = 1; continue
        text = json.load(open(path, encoding='utf-8')).get(day.isoformat())
        if not text:
            print(f'no entry for p{pace} {day}', file=sys.stderr); rc = 1; continue
        old = open(out, encoding='utf-8').read() if os.path.exists(out) else None
        if old != text + '\n':
            open(out, 'w', encoding='utf-8').write(text + '\n')
            print(f'p{pace}: today.txt updated for {day}')
        else:
            print(f'p{pace}: already current for {day}')
    return rc

if __name__ == '__main__':
    raise SystemExit(main())
