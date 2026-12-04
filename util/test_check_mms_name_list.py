#!/usr/bin/env python3
"""Prove the checker rejects corruptions of actual formal-case EVE output.

Run the mms-name-list-* suite first. Check the diagnostic path as well as the
exit code, so a missing input cannot satisfy a rejection test.
"""

import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

BASE = Path(__file__).resolve().parents[1]
CASES = BASE / "tests-industrial/mms/protocol-parsing"


class NameListCheckerTests(unittest.TestCase):
    def load(self, scenario):
        case = CASES / f"mms-name-list-{scenario}"
        events = [json.loads(line) for line in (case / "output/eve.json").read_text().splitlines()]
        expected = json.loads((case / "expected.json").read_text())
        return case, events, expected

    def run_checker(self, case, events):
        with tempfile.TemporaryDirectory() as directory:
            eve = Path(directory) / "eve.json"
            eve.write_text("".join(json.dumps(event) + "\n" for event in events))
            return subprocess.run([sys.executable, str(BASE / "util/check_mms_name_list.py"),
                                   "--eve", str(eve), "--expected", str(case / "expected.json")],
                                  capture_output=True, text=True)

    def test_original_outputs(self):
        cases = sorted(CASES.glob("mms-name-list-*"))
        self.assertEqual(len(cases), 8, "expected all 8 formal cases")
        for case in cases:
            with self.subTest(case=case.name):
                _, events, _ = self.load(case.name.removeprefix("mms-name-list-"))
                result = self.run_checker(case, events)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_corruptions(self):
        corruptions = [
            ("delete-name", "boundaries", "count100_false", ".identifiers.length"),
            ("name-value", "boundaries", "count100_false", ".identifiers[0]"),
            ("name-order", "boundaries", "count100_false", ".identifiers[0]"),
            ("count", "boundaries", "count100_false", ".identifier_count"),
            ("missing-count", "boundaries", "count100_false", ".identifier_count"),
            ("count-type", "boundaries", "count100_false", ".identifier_count"),
            ("missing-truncated", "boundaries", "count100_false", ".name_list_truncated"),
            ("truncated", "boundaries", "count100_false", ".name_list_truncated"),
            ("missing-reason", "identifier-limit", "count129_false", ".name_list_truncation_reason"),
            ("reason", "identifier-limit", "count129_false", ".name_list_truncation_reason"),
            ("extra-reason", "boundaries", "count100_false", ".name_list_truncation_reason"),
            ("missing-error", "response-errors", "missing_list", ".name_list_parse_error"),
            ("error", "invalid-identifiers", "bad_length_after1", ".name_list_parse_error"),
            ("extra-error", "boundaries", "count100_false", ".name_list_parse_error"),
            ("combined-flags", "limit-and-error", "bad_length_after129", ".name_list_truncated"),
            ("pagination", "boundaries", "count100_false", ".more_follows"),
            ("pagination-type", "boundaries", "count100_false", ".more_follows"),
            ("missing-pagination", "boundaries", "count100_false", ".more_follows"),
            ("empty-array", "boundaries", "count0_false", ".identifiers"),
            ("missing-message", "boundaries", "count100_false", ".message_count"),
            ("duplicate-message", "boundaries", "count100_false", ".message_count"),
            ("extra-message", "boundaries", "count100_false", ".response_count"),
            ("pdu", "boundaries", "count100_false", ".pdu_type"),
            ("direction", "boundaries", "count100_false", ".direction"),
            ("anomaly", "boundaries", "count100_false", "malformed_data"),
        ]
        for corruption, scenario, label, path in corruptions:
            with self.subTest(corruption=corruption):
                case, events, expected = self.load(scenario)
                invoke = next(m["invoke_id"] for m in expected["messages"] if m["case"] == label)
                target = next(e for e in events if e.get("iec61850_mms", {}).get("invoke_id") == invoke
                              and e["iec61850_mms"].get("direction") == "response")
                fields = target["iec61850_mms"]
                if corruption == "delete-name": fields["identifiers"].pop()
                elif corruption == "name-value": fields["identifiers"][0] = "WrongName"
                elif corruption == "name-order":
                    fields["identifiers"][0], fields["identifiers"][1] = fields["identifiers"][1], fields["identifiers"][0]
                elif corruption == "count": fields["identifier_count"] = 99
                elif corruption == "missing-count": del fields["identifier_count"]
                elif corruption == "count-type": fields["identifier_count"] = True
                elif corruption == "missing-truncated": del fields["name_list_truncated"]
                elif corruption == "truncated": fields["name_list_truncated"] = True
                elif corruption == "missing-reason": del fields["name_list_truncation_reason"]
                elif corruption in ("reason", "extra-reason"): fields["name_list_truncation_reason"] = "wrong"
                elif corruption == "missing-error": del fields["name_list_parse_error"]
                elif corruption in ("error", "extra-error"): fields["name_list_parse_error"] = "wrong"
                elif corruption == "combined-flags": fields["name_list_truncated"] = False
                elif corruption == "pagination": fields["more_follows"] = True
                elif corruption == "pagination-type": fields["more_follows"] = 0
                elif corruption == "missing-pagination": del fields["more_follows"]
                elif corruption == "empty-array": fields["identifiers"] = []
                elif corruption == "missing-message": events.remove(target)
                elif corruption == "duplicate-message": events.append(copy.deepcopy(target))
                elif corruption == "extra-message":
                    extra = copy.deepcopy(target)
                    extra["iec61850_mms"]["invoke_id"] = 9999
                    events.append(extra)
                elif corruption == "pdu": fields["pdu_type"] = "confirmed_error"
                elif corruption == "direction": fields["direction"] = "request"
                elif corruption == "anomaly":
                    events.append(dict(event_type="anomaly", anomaly=dict(event="malformed_data")))
                result = self.run_checker(case, events)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn(path, result.stderr)


if __name__ == "__main__":
    unittest.main()
