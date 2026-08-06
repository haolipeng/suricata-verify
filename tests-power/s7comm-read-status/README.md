# Description

S7Comm read-status E2E regression test for Suricata power-protocol extensions.

This case verifies that Suricata can identify S7Comm over TCP/102, emit
`s7comm` EVE JSON records, and preserve the expected setup communication and
userdata transaction sequence.

# PCAP

`input.pcap` is copied from:

`/home/work/pcaps_dataset/s7_common/s7comm_reading_plc_status.pcap`

The source capture contains 144 S7Comm events: one setup communication request,
one setup communication response, and 142 userdata records.

# Checks

- 144 `s7comm` events are emitted.
- The setup communication request and response contain the expected addresses,
  ports, `rosctr`, `pdu_reference`, and setup parameters.
- 142 userdata records are emitted.
- The existing project verifier compares event count and `rosctr` distribution
  against `tshark -Y s7comm`.

# Run

From the Suricata source tree:

```bash
tests/run_e2e_verify.sh s7comm-read-status --exact --debug-failed
```
