# Description

Read 请求的 invoke_id 是 1，变量范围是 vmd_specific，变量名是 $MSG$1$$。不加载规则。样本里的 malformed_data 和空 MMS 事件不作为失败条件。

# PCAP

`input.pcap` 复制自 `/home/work/pcaps_dataset/mms/mms-readRequest.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  mms-read-request --exact --debug-failed
```
