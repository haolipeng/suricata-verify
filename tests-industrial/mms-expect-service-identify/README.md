# 预期结果

- `identify` 的 `confirmed_request` 和 `confirmed_response` 各 1 条，`direction` 分别为 `request` 和 `response`，两条记录的 `invoke_id` 均为 1。

EVE 中 `malformed_data` 事件数为 0。

# PCAP 来源

`input.pcap` 保留了 ADSC 上游提交 `3a5417fae47bb9d1e93bccc2d8e215729fb27d62` 中 `tests/Traces/identify.pcap` 的原始字节。 [ADSC MMS protocol parser for Zeek IDS](https://github.com/smartgridadsc/MMS-protocol-parser-for-Zeek-IDS/blob/3a5417fae47bb9d1e93bccc2d8e215729fb27d62/tests/Traces/identify.pcap)

SHA-256 为 `9fa70671c4f49ba5fdf8b7088c74582c215949c5074d0ee0856bec8b618436d7`。许可见 [BSD 3-Clause](ADSC-COPYING.txt)。
