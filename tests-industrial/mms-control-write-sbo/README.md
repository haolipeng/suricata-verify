# Description

SBO：select_with_value 与随后的 operate。核对动作、控制值、来源、编号、test 和两个检查位。 不加载规则，不检查告警。

# PCAP

`input.pcap` 由 `python3 tools/mms_generate/generate_mms_control_write_pcaps.py --case all` 生成，来源文件是 `iec61850_mms_control_sbo.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  mms-control-write-sbo --exact --debug-failed
```
