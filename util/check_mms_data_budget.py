#!/usr/bin/env python3
"""Assert MMS Data trees in an existing EVE file, without starting Suricata."""
import argparse
import json
import sys


def equal(actual, expected, path):
    if type(actual) is not type(expected) or actual != expected:
        raise ValueError(f'{path}: expected {expected!r}, actual {actual!r}')


def node(actual, expected, path):
    if not isinstance(actual, dict):
        raise ValueError(f'{path}: expected node object, actual {actual!r}')
    for key, value in expected.items():
        if key == 'children':
            children = actual.get(key)
            if not isinstance(children, list):
                raise ValueError(f'{path}.children: expected list, actual {children!r}')
            equal(len(children), len(value), path+'.children.length')
            for i, (a, e) in enumerate(zip(children, value)):
                node(a, e, f'{path}.children[{i}]')
        else:
            equal(actual.get(key), value, path+'.'+key)
    for key in ('index', 'children', 'truncated', 'value', 'tag', 'value_hex'):
        if key not in expected and key in actual:
            raise ValueError(f'{path}.{key}: expected absent, actual {actual[key]!r}')
    return 1 + sum(count(c) for c in actual.get('children', []))


def count(tree):
    return 1 + sum(count(c) for c in tree.get('children', []))


def check(eve, expected):
    events = [json.loads(line) for line in eve if line.strip()]
    for event in events:
        if 'malformed_data' in json.dumps(event):
            raise ValueError('EVE: unexpected MMS malformed_data anomaly')
    for message in expected['messages']:
        label = f"{expected['service']}/{message['direction']}/invoke={message['invoke_id']}"
        matches = [e['iec61850_mms'] for e in events if e.get('event_type') == 'iec61850_mms'
                   and all(e.get('iec61850_mms', {}).get(k) == v for k, v in
                           dict(service=expected['service'], direction=message['direction'],
                                invoke_id=message['invoke_id']).items())]
        equal(len(matches), 1, label+'.message_count')
        mms = matches[0]
        equal(mms.get('pdu_type'), 'confirmed_'+message['direction'], label+'.pdu_type')
        field = 'results' if expected['service'] == 'read' else 'write_items'
        items = mms.get(field)
        if not isinstance(items, list):
            raise ValueError(f'{label}.{field}: expected list, actual {items!r}')
        equal(len(items), len(message['trees']), label+'.'+field+'.length')
        if field == 'results':
            equal(mms.get('result_count'), len(items), label+'.result_count')
        else:
            equal(mms.get('write_item_count_mismatch', False), False, label+'.write_item_count_mismatch')
        for i, (item, tree, total) in enumerate(zip(items, message['trees'], message['node_counts'])):
            path = f'{label}.{field}[{i}]'
            if field == 'results':
                equal(item.get('success'), True, path+'.success')
            actual_total = node(item.get('data'), tree, path+'.data')
            equal(actual_total, total, path+'.node_count')
    print(f"OK: {expected['service']}/{expected['scenario']}: {len(expected['messages'])} messages")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--eve', required=True)
    parser.add_argument('--expected', required=True)
    args = parser.parse_args()
    try:
        with open(args.expected) as f:
            expected = json.load(f)
        with open(args.eve) as f:
            check(f, expected)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f'FAIL: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
