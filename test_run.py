import os
import json
from pathlib import Path
import tempfile
import unittest

import run


class TestConfigTests(unittest.TestCase):
    def test_rejects_invalid_yaml_with_location(self):
        with tempfile.TemporaryDirectory() as directory:
            config_path = Path(directory) / "test.yaml"
            config_path.write_text("checks:\n  @invalid: 8\n", encoding="utf-8")
            runner = run.TestRunner.__new__(run.TestRunner)
            runner.directory = directory
            runner.config = None

            with self.assertRaises(run.TestError) as error:
                runner.load_config()

            self.assertIn(str(config_path), str(error.exception))
            self.assertIn("line 2, column 3", str(error.exception))

    def test_accepts_yaml_without_eve_checks(self):
        with tempfile.TemporaryDirectory() as directory:
            config_path = Path(directory) / "test.yaml"
            for config in ("", "args:\n  - -k none\n"):
                with self.subTest(config=config):
                    config_path.write_text(config, encoding="utf-8")
                    runner = run.TestRunner.__new__(run.TestRunner)
                    runner.directory = directory
                    runner.config = None

                    runner.load_config()

                    self.assertEqual(
                        runner.check(), {"success": 1, "failure": 0, "skipped": 0}
                    )


class RunChecksTests(unittest.TestCase):
    def test_rejects_unknown_check_type(self):
        runner = run.TestRunner.__new__(run.TestRunner)
        runner.config = {"checks": [{"filtter": {"count": 1, "match": {"event_type": "alert"}}}]}

        with self.assertRaisesRegex(run.TestError, "Check #1: unknown check type: filtter"):
            runner.check()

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
