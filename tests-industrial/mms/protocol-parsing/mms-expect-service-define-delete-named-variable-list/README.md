# 预期结果

- `define_named_variable_list` 的 `confirmed_request` 和 `confirmed_response` 各 1 条，`direction` 分别为 `request` 和 `response`，两条记录的 `invoke_id` 均为 1。
- `delete_named_variable_list` 的 `confirmed_request` 和 `confirmed_response` 各 1 条，`direction` 分别为 `request` 和 `response`，两条记录的 `invoke_id` 均为 2。

EVE 中 `malformed_data` 事件数为 0。

# PCAP 来源

`input.pcap` 保留了 ADSC 上游提交 `3a5417fae47bb9d1e93bccc2d8e215729fb27d62` 中 `tests/Traces/defineNamedVariableList_deleteNamedVariableList.pcap` 的原始字节。 [ADSC MMS protocol parser for Zeek IDS](https://github.com/smartgridadsc/MMS-protocol-parser-for-Zeek-IDS/blob/3a5417fae47bb9d1e93bccc2d8e215729fb27d62/tests/Traces/defineNamedVariableList_deleteNamedVariableList.pcap)

SHA-256 为 `21444f9674c4913f04b8f3abffe785b8a7df7c26cd56b31bee842addfa9627ad`。许可见 [BSD 3-Clause](ADSC-COPYING.txt)。
