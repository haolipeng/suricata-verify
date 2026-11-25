# Description

cancel 动作为 cancel，编号 5，没有检查位。 不加载规则，不检查告警。

# PCAP

`input.pcap` 由 `python3 tools/mms_generate/generate_mms_control_write_pcaps.py --case all` 生成，来源文件是 `iec61850_mms_control_cancel.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  mms-control-write-cancel --exact --debug-failed
```
