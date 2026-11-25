# Description

读变量属性最小样本有 1 条 malformed_data。请求的 scope 是 vmd_specific，变量名是 mu。不加载规则。

# PCAP

`input.pcap` 复制自 `/home/work/pcaps_dataset/mms/iec61850_get_variable_access_attributes.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  mms-expect-gva-basic --exact --debug-failed
```
