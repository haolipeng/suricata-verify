#!/usr/bin/env python3
"""Check one MMS request and response in saved EVE against a fixed field manifest."""

import argparse
import json
import sys


MISSING = object()
JSON_TYPES = {dict: "object", list: "array", str: "string", int: "integer",
              float: "number", bool: "boolean", type(None): "null"}


def describe(value):
    if value is MISSING:
        return "<missing>"
    return f"{json.dumps(value, ensure_ascii=False)} ({JSON_TYPES[type(value)]})"


def mismatch(path, expected, actual):
    raise ValueError(f"{path}: expected {describe(expected)}, actual {describe(actual)}")


def check_fields(fields, actual, prefix):
    for key, value in fields.items():
        if key == "$absent":
            if not isinstance(value, list) or not all(isinstance(name, str) for name in value):
                raise ValueError(f"{prefix}$absent must list field names")
            for name in value:
                if name in actual:
                    mismatch(prefix + name, MISSING, actual[name])
        else:
            compare(value, actual.get(key, MISSING), prefix + key)


def compare(expected, actual, path):
    if type(actual) is not type(expected):
        mismatch(path, expected, actual)
    if isinstance(expected, dict):
        check_fields(expected, actual, path + ".")
    elif isinstance(expected, list):
        if len(expected) != len(actual):
            mismatch(path + ".length", len(expected), len(actual))
        for index, (wanted, found) in enumerate(zip(expected, actual)):
            compare(wanted, found, f"{path}[{index}]")
    elif actual != expected:
        mismatch(path, expected, actual)


def check(eve, expected):
    service = expected["service"]
    invoke_id = expected["invoke_id"]
    counts = {"request": 0, "response": 0}
    for line in eve:
        if not line.strip():
            continue
        event = json.loads(line)
        if event["event_type"] != "iec61850_mms":
            continue
        mms = event["iec61850_mms"]
        pdu = mms.get("pdu_type")
        if not isinstance(pdu, str) or not pdu.startswith("confirmed_"):
            continue
        # A confirmed_error is also a reply and must fail the normal response check.
        direction = "request" if pdu == "confirmed_request" else "response"
        prefix = f"{service}/{direction}/invoke={invoke_id}/"
        check_fields({"pdu_type": f"confirmed_{direction}", "direction": direction,
                      "service": service, "invoke_id": invoke_id}, mms, prefix)
        counts[direction] += 1
        check_fields(expected[direction], mms, prefix)
    for direction, count in counts.items():
        compare(1, count, f"{service}/{direction}/invoke={invoke_id}/message_count")
    print(f"OK: {service}/invoke={invoke_id}: 1 request, 1 response")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--eve", required=True)
    parser.add_argument("--expected", required=True)
    args = parser.parse_args()
    try:
        with open(args.expected, encoding="utf-8") as source:
            expected = json.load(source)
        with open(args.eve, encoding="utf-8") as eve:
            check(eve, expected)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
