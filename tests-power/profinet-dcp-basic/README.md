# Description

Basic PROFINET DCP E2E regression test for Suricata power-protocol extensions.

This case verifies that Suricata can decode a pure PROFINET DCP identify capture
and emit `profinet_dcp` EVE JSON records with expected request and response
fields.

# PCAP

`input.pcap` is copied from:

`/home/work/pcaps_dataset/profinet/profinet_pure_dcp.pcap`

The source capture contains 36 PROFINET DCP identify events.

# Checks

- 36 `profinet_dcp` events are emitted.
- The first identify request has the expected frame id, transaction id, delay,
  data length, and block count.
- The first identify response has the expected VLAN, station, device, and IP
  fields.
- The existing project verifier compares all `profinet_dcp` events against
  `tshark -Y pn_dcp`.

# Run

From the Suricata source tree:

```bash
tests/run_e2e_verify.sh profinet-dcp-basic --exact --debug-failed
```
