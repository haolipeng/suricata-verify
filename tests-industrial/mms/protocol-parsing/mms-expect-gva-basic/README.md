# Description

验证 `GetVariableAccessAttributes` 的成功请求和响应。调用号为 `0`，请求的 scope 为 `vmd_specific`，变量名为 `mu`。响应的类型为 `boolean`，`mms_deletable` 为 `false`。预期产生 0 条 `malformed_data`。用例不加载规则。

# PCAP

`input.pcap` 由 `/home/work/pcaps_dataset/mms/iec61850_get_variable_access_attributes.pcap` 派生。第 10、14、18 帧分别修正了会话建立响应、变量属性响应和会话结束响应。会话协商参数和变量属性是合成测试值。

# Run

```bash
../suricata-verify/run.py --testdir ../suricata-verify/tests-industrial \
  mms-expect-gva-basic --exact --debug-failed
```
