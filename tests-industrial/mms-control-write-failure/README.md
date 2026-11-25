# Description

操作失败：请求仍有控制对象，响应 write_results.success 为 false。 不加载规则，不检查告警。

# PCAP

`input.pcap` 由 `python3 tools/mms_generate/generate_mms_control_write_pcaps.py --case all` 生成，来源文件是 `iec61850_mms_control_failure.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  mms-control-write-failure --exact --debug-failed
```
