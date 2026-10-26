"""Offline fallback only; production image uses the pinned pytest CTRF plugin."""
import json
import sys
import time
import xml.etree.ElementTree as ET


def main():
    entries = []
    try:
        root = ET.parse(sys.argv[1]).getroot()
        for test in root.iter('testcase'):
            status = 'failed' if test.find('failure') is not None or test.find('error') is not None else (
                     'skipped' if test.find('skipped') is not None else 'passed')
            entries.append({'name': test.attrib.get('name', 'unnamed'), 'status': status,
                            'duration': round(1000 * float(test.attrib.get('time', '0')))})
    except (FileNotFoundError, ET.ParseError):
        entries = [{'name': 'pytest startup', 'status': 'failed', 'duration': 0}]
    counts = {s: sum(t['status'] == s for t in entries) for s in ('passed', 'failed', 'skipped')}
    now = int(time.time() * 1000)
    report = {'results': {'tool': {'name': 'pytest (local offline CTRF fallback)'},
                          'summary': {'tests': len(entries), 'passed': counts['passed'],
                                      'failed': counts['failed'], 'skipped': counts['skipped'],
                                      'pending': 0, 'other': 0, 'start': now, 'stop': now},
                          'tests': entries}}
    with open(sys.argv[2], 'w', encoding='utf8') as f:
        json.dump(report, f, separators=(',', ':'))


if __name__ == '__main__':
    main()
