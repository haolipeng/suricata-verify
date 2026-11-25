# Description

畸形控制结构只输出 data，没有 control。 不加载规则，不检查告警。

# PCAP

`input.pcap` 由 `python3 tools/mms_generate/generate_mms_control_write_pcaps.py --case all` 生成，来源文件是 `iec61850_mms_control_malformed.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  mms-control-write-malformed --exact --debug-failed
```
