# Description

FileOpen、FileRead、FileClose 下载有 10 条 MMS 事件，字段与冻结的 invoke_id 序列一致。 不加载规则。

# PCAP

`input.pcap` 复制自 `/home/work/pcaps_dataset/mms_file_transfer/iec61850_mms_file_download.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  mms-file-transfer-download --exact --debug-failed
```
