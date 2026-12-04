# Description

变量列表属性样本没有 malformed_data。列表请求域名是 PQMR_1000_941，项是 LLN0$dsMmtr1，第 25 帧（调用号 1503081）的响应包含 20 个变量，`variable_list_truncated=false`。20 条读变量属性响应的类型树含 actVal 和 utc-time。Initiate 请求和响应各 1 条。不加载规则。

# PCAP

`input.pcap` 复制自 `pcaps_dataset/iec61850-mms/simulated/sessions/get_named_variable_list_and_variable_attributes_session.pcap`。

SHA-256 为 `3e6fafee3fff88511eb3b750ba4d271af895bd15c1eef75e8b5d53d42e4fbb97`。

# Run

```bash
../suricata-verify/run.py --testdir ../suricata-verify/tests-industrial \
  mms-expect-named-list --exact --debug-failed
```
