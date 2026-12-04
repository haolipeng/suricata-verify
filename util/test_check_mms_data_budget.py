#!/usr/bin/env python3
"""Negative tests for the budget checker, using saved formal-case EVE output.

Run after the mms-data-* suite. Each corruption must fail at the stated path;
this ensures a missing fixture or unrelated failure cannot satisfy the test.
"""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

BASE = Path(__file__).resolve().parents[1]
CASE = BASE / 'tests-industrial/mms/protocol-parsing/mms-data-read-wide-structure'


class CheckerRejectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.events = [json.loads(line) for line in (CASE/'output/eve.json').read_text().splitlines()]

    def run_checker(self, events):
        with tempfile.TemporaryDirectory() as directory:
            eve = Path(directory)/'eve.json'
            eve.write_text(''.join(json.dumps(e)+'\n' for e in events))
            return subprocess.run([sys.executable, str(BASE/'util/check_mms_data_budget.py'),
                '--eve', str(eve), '--expected', str(CASE/'expected.json')],
                capture_output=True, text=True)

    def test_unchanged(self):
        self.assertEqual(self.run_checker(self.events).returncode, 0)

    def test_corruptions(self):
        for corruption, path in [('delete-child', '.children.length'), ('value', '.children[0].value'),
                                 ('index', '.children[0].index'), ('truncated', '.truncated'),
                                 ('missing-field', '.children[0].value'), ('missing-message', '.message_count'),
                                 ('duplicate-message', '.message_count'), ('anomaly', 'malformed_data')]:
            with self.subTest(corruption=corruption):
                events = copy.deepcopy(self.events)
                target = next(e for e in events if e.get('iec61850_mms', {}).get('invoke_id') == 100
                              and e['iec61850_mms'].get('direction') == 'response')
                tree = target['iec61850_mms']['results'][0]['data']
                if corruption == 'delete-child': tree['children'].pop()
                elif corruption == 'value': tree['children'][0]['value'] = 9999
                elif corruption == 'index': tree['children'][0]['index'] = 1
                elif corruption == 'truncated': tree['truncated'] = True
                elif corruption == 'missing-field': del tree['children'][0]['value']
                elif corruption == 'missing-message': events.remove(target)
                elif corruption == 'duplicate-message': events.append(target)
                elif corruption == 'anomaly':
                    events.append({'event_type':'anomaly', 'anomaly':{'app_proto':'iec61850-mms','event':'malformed_data'}})
                result = self.run_checker(events)
                self.assertEqual(result.returncode, 1, result.stdout+result.stderr)
                self.assertIn(path, result.stderr)


if __name__ == '__main__':
    unittest.main()
