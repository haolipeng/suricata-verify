import os
import json
import tempfile
import unittest

import run


class RunChecksTests(unittest.TestCase):
    def test_file_compare_checks_content_when_metadata_matches(self):
        with tempfile.TemporaryDirectory() as directory:
            expected = os.path.join(directory, "expected")
            actual = os.path.join(directory, "actual")
            with open(expected, "w") as stream:
                stream.write("expected")
            with open(actual, "w") as stream:
                stream.write("different")
            timestamp = os.stat(expected).st_mtime
            os.utime(actual, (timestamp, timestamp))

            check = run.FileCompareCheck(
                {"filename": actual, "expected": "expected"}, directory, "")
            with self.assertRaises(run.TestError):
                check.run()

    def test_filter_special_match_with_missing_value_is_false(self):
        check = run.FilterCheck.__new__(run.FilterCheck)
        check.config = {"match": {"missing.__find": "needle"}}

        self.assertFalse(check.match({}))

    def test_filter_match_with_null_parent_is_false(self):
        check = run.FilterCheck.__new__(run.FilterCheck)
        check.config = {"match": {"parent.child": "value"}}

        self.assertFalse(check.match({"parent": None}))

    def test_find_eve_file_accepts_timestamped_filename(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "eve.2026-11-26_00-00-00.json")
            with open(path, "w") as stream:
                stream.write("{}\n")

            self.assertEqual(run.find_eve_file(directory), path)

    def test_find_eve_files_returns_all_files_deterministically(self):
        with tempfile.TemporaryDirectory() as directory:
            for name in ("eve.2.json", "eve.json", "eve.1.json"):
                open(os.path.join(directory, name), "w").close()

            self.assertEqual(
                run.find_eve_files(directory),
                [os.path.join(directory, name)
                 for name in ("eve.1.json", "eve.2.json", "eve.json")])

    def test_filter_counts_events_across_eve_files(self):
        with tempfile.TemporaryDirectory() as directory:
            for name, event in (("eve.1.json", {"event_type": "alert"}),
                                ("eve.2.json", {"event_type": "alert"})):
                with open(os.path.join(directory, name), "w") as stream:
                    stream.write(json.dumps(event) + "\n")

            check = run.FilterCheck.__new__(run.FilterCheck)
            check.config = {"count": 2, "match": {"event_type": "alert"}}
            check.outdir = directory
            check.suricata_config = type("Config", (), {"version": None})()
            check.test_version = {}
            check.script_cwd = None
            self.assertTrue(check.run())

    def test_retry_default_is_one_attempt(self):
        self.assertEqual(run.resolve_retry_attempts({}), 1)
        self.assertEqual(run.resolve_retry_attempts({"retry": 3}), 3)


if __name__ == "__main__":
    unittest.main()
