# Description

Basic IEC 61850 GOOSE E2E regression test for Suricata power-protocol extensions.

This case verifies that Suricata can decode a simple Ethernet GOOSE capture and
emit `iec61850_goose` EVE JSON records with the expected header and PDU fields.

# PCAP

`input.pcap` is copied from:

`/home/work/pcaps_dataset/iec61850-goose/GOOSE.pcap`

The source capture contains 8 basic GOOSE packets covering common boolean and
bit-string dataset values.

# Checks

- 8 `iec61850_goose` events are emitted.
- Core GOOSE header and PDU fields match the known sample values.
- The first packet has the expected `st_num`, `sq_num`, timestamp, and boolean flags.
- Decoder stats report 8 GOOSE packets.

# Run

From the Suricata source tree:

```bash
../suricata-verify/run.py --testdir ../suricata-verify/tests-industrial \
  goose-basic --exact --debug-failed
```

The downstream Suricata schema at `etc/schema.json` includes the
`iec61850_goose` EVE object, so this test is expected to pass with default EVE
schema validation enabled.
