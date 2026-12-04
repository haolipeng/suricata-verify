"""Exercise the MMS checker CLI with small, synthetic EVE records."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECKER = Path(__file__).with_name("check_mms_fields.py")


def event(**fields):
    return {"event_type": "iec61850_mms", "iec61850_mms": fields}


class MmsFieldTests(unittest.TestCase):
    def setUp(self):
        self.expected = {
            "service": "write",
            "invoke_id": 2,
            "request": {"write_items": [{"data": {"value": 7}}, {"data": {"value": "ON"}}]},
            "response": {"write_results": [
                {"success": True, "$absent": ["error"]},
                {"success": False, "error": "object-access-denied"},
            ]},
        }
        self.request = event(
            service="write", direction="request", pdu_type="confirmed_request", invoke_id=2,
            write_items=[{"data": {"type": "unsigned", "value": 7}}, {"data": {"value": "ON"}}],
        )
        self.response = event(
            service="write", direction="response", pdu_type="confirmed_response", invoke_id=2,
            write_results=[{"success": True}, {"success": False, "error": "object-access-denied"}],
        )
        self.events = [self.request, self.response]

    def run_checker(self):
        with tempfile.TemporaryDirectory() as directory:
            eve = Path(directory) / "eve.json"
            eve.write_text("".join(json.dumps(item) + "\n" for item in self.events))
            expected = Path(directory) / "expected.json"
            expected.write_text(json.dumps(self.expected))
            return subprocess.run(
                [sys.executable, str(CHECKER), "--eve", str(eve), "--expected", str(expected)],
                capture_output=True, text=True,
            )

    def assert_rejected(self, diagnostic):
        result = self.run_checker()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(diagnostic, result.stderr)

    def test_matches_by_content_with_unrelated_fields_and_events(self):
        self.events = [event(pdu_type="initiate_request"), self.response, {"event_type": "flow"},
                       self.request, event(pdu_type="conclude_response")]
        result = self.run_checker()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_boolean_is_distinct_from_zero(self):
        self.response["iec61850_mms"]["write_results"][1]["success"] = 0
        self.assert_rejected("write/response/invoke=2/write_results[1].success: "
                             "expected false (boolean), actual 0 (integer)")

    def test_required_field_missing(self):
        del self.response["iec61850_mms"]["write_results"][1]["error"]
        self.assert_rejected('write/response/invoke=2/write_results[1].error: '
                             'expected "object-access-denied" (string), actual <missing>')

    def test_missing_is_distinct_from_null(self):
        self.expected["request"]["example"] = None
        self.assert_rejected("write/request/invoke=2/example: expected null (null), actual <missing>")
        self.request["iec61850_mms"]["example"] = None
        result = self.run_checker()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_array_order(self):
        self.request["iec61850_mms"]["write_items"].reverse()
        self.assert_rejected("write/request/invoke=2/write_items[0].data.value")

    def test_array_length(self):
        self.request["iec61850_mms"]["write_items"].pop()
        self.assert_rejected("write/request/invoke=2/write_items.length: "
                             "expected 2 (integer), actual 1 (integer)")

    def test_write_error_on_wrong_result(self):
        success, failure = self.response["iec61850_mms"]["write_results"]
        success["error"] = failure.pop("error")
        self.assert_rejected('write/response/invoke=2/write_results[0].error: '
                             'expected <missing>, actual "object-access-denied" (string)')

    def test_write_success_must_omit_even_null_error(self):
        self.response["iec61850_mms"]["write_results"][0]["error"] = None
        self.assert_rejected("write/response/invoke=2/write_results[0].error: "
                             "expected <missing>, actual null (null)")

    def test_duplicate_response(self):
        self.events.append(self.response)
        self.assert_rejected("write/response/invoke=2/message_count: "
                             "expected 1 (integer), actual 2 (integer)")

    def test_missing_response(self):
        self.events.remove(self.response)
        self.assert_rejected("write/response/invoke=2/message_count: "
                             "expected 1 (integer), actual 0 (integer)")

    def test_additional_service_call(self):
        self.events.append(event(pdu_type="confirmed_request", direction="request",
                                 service="read", invoke_id=3))
        self.assert_rejected('write/request/invoke=2/service: '
                             'expected "write" (string), actual "read" (string)')

    def test_additional_confirmed_error(self):
        self.events.append(event(pdu_type="confirmed_error", direction="response", invoke_id=2))
        self.assert_rejected('write/response/invoke=2/pdu_type: expected "confirmed_response" (string), '
                             'actual "confirmed_error" (string)')

    def test_direction_disagrees_with_pdu(self):
        self.response["iec61850_mms"]["direction"] = "request"
        self.assert_rejected('write/response/invoke=2/direction: '
                             'expected "response" (string), actual "request" (string)')

    def test_invoke_zero_is_distinct_from_false(self):
        self.expected["invoke_id"] = 0
        self.request["iec61850_mms"]["invoke_id"] = 0
        self.response["iec61850_mms"]["invoke_id"] = False
        self.assert_rejected("write/response/invoke=0/invoke_id: expected 0 (integer), actual false (boolean)")


if __name__ == "__main__":
    unittest.main()
