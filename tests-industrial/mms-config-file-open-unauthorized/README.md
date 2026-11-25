# Description

未授权客户端打开 COMTRADE/CID/sample.cfg 时告警 SID 9000014。

规则复制自 `/home/work/suricata-8.0.4-study/examples/rules/mms-config-file-transfer.rules.example`。客户端是 10.10.10.1，IED 是 10.10.10.2。

# PCAP

`input.pcap` 由 `python3 tools/mms_generate/generate_mms_file_transfer_pcaps.py --case all` 生成，来源文件是 `iec61850_mms_file_download.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  mms-config-file-open-unauthorized --exact --debug-failed
```
