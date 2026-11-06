#!/usr/bin/env python3
"""Check saved GetNameList EVE against a fixed manifest; never start an engine."""

import argparse
import json
import sys

METADATA = ("identifier_count", "name_list_truncated",
            "name_list_truncation_reason", "name_list_parse_error")


def equal(actual, expected, path):
    if type(actual) is not type(expected) or actual != expected:
        raise ValueError(f"{path}: expected {expected!r}, actual {actual!r}")


def fields(actual, expected, path):
    wanted = expected["identifiers"]
    identifiers = actual.get("identifiers", [])
    if not isinstance(identifiers, list):
        raise ValueError(f"{path}.identifiers: expected list, actual {identifiers!r}")
    equal(len(identifiers), len(wanted), path + ".identifiers.length")
    for index, (value, name) in enumerate(zip(identifiers, wanted)):
        equal(value, name, f"{path}.identifiers[{index}]")
    if not wanted and "identifiers" in actual:
        raise ValueError(f"{path}.identifiers: expected absent for empty list")
    equal(actual.get("more_follows"), expected["more_follows"], path + ".more_follows")
    # Presence and types matter: false != missing, and count 0 != boolean false.
    for key in METADATA:
        if key in expected:
            equal(actual.get(key), expected[key], path + "." + key)
        elif key in actual:
            raise ValueError(f"{path}.{key}: expected absent, actual {actual[key]!r}")


def check(eve, expected):
    equal(expected["format_version"], 1, "manifest.format_version")
    equal(expected["service"], "get_name_list", "manifest.service")
    messages = expected["messages"]
    if not messages or len({m["invoke_id"] for m in messages}) != len(messages):
        raise ValueError("manifest.messages: require nonempty, unique invoke IDs")
    events = [json.loads(line) for line in eve if line.strip()]
    for event in events:
        if event.get("event_type") == "anomaly" and "malformed_data" in json.dumps(event.get("anomaly", {})):
            raise ValueError("EVE: unexpected malformed_data anomaly")
    responses = [e["iec61850_mms"] for e in events
                 if e.get("event_type") == "iec61850_mms"
                 and e.get("iec61850_mms", {}).get("service") == "get_name_list"
                 and (e["iec61850_mms"].get("pdu_type") == "confirmed_response"
                      or e["iec61850_mms"].get("direction") == "response")]
    for message in messages:
        path = f"get_name_list/{message['case']}/invoke={message['invoke_id']}"
        matches = [m for m in responses if m.get("invoke_id") == message["invoke_id"]]
        equal(len(matches), 1, path + ".message_count")
        actual = matches[0]
        equal(actual.get("pdu_type"), "confirmed_response", path + ".pdu_type")
        equal(actual.get("direction"), "response", path + ".direction")
        fields(actual, message["fields"], path)
    equal(len(responses), len(messages), "get_name_list.response_count")
    print(f"OK: get_name_list/{expected['scenario']}: {len(messages)} responses")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--eve", required=True)
    parser.add_argument("--expected", required=True)
    args = parser.parse_args()
    try:
        with open(args.expected) as source:
            expected = json.load(source)
        with open(args.eve) as source:
            check(source, expected)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
