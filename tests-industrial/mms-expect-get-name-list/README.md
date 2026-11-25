# Description

GetNameList 最小样本有 1 条 malformed_data、1 条 get_name_list、1 条 named_variable、1 条 initiate_request 和 1 条 conclude_request。没有 initiate_response。不加载规则。

# PCAP

`input.pcap` 复制自 `/home/work/pcaps_dataset/mms/iec61850_get_name_list.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  mms-expect-get-name-list --exact --debug-failed
```
