# Description

ObtainFile 上传有 4 条 MMS 事件。请求源路径是 UPLOAD/report.bin，目标是 IED1LD0/report.bin，响应 invoke_id 为 201。 不加载规则。

# PCAP

`input.pcap` 复制自 `/home/work/pcaps_dataset/mms_file_transfer/iec61850_mms_file_upload.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  mms-file-transfer-upload --exact --debug-failed
```
