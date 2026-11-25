# Description

变量列表属性样本没有 malformed_data。列表请求域名是 PQMR_1000_941，项是 LLN0$dsMmtr1，响应 variable_count 是 20。20 条读变量属性响应的类型树含 actVal 和 utc-time。Initiate 请求和响应各 1 条。不加载规则。

# PCAP

`input.pcap` 复制自 `/home/work/pcaps_dataset/mms/iec61850_get_named_variableList_attributes.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  mms-expect-named-list --exact --debug-failed
```
