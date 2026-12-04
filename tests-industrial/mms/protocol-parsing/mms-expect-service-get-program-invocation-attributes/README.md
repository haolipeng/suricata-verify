# 预期结果

- `get_program_invocation_attributes` 的 `confirmed_request` 和 `confirmed_response` 各 1 条，`direction` 分别为 `request` 和 `response`，两条记录的 `invoke_id` 均为 7。

EVE 中 `malformed_data` 事件数为 0。

# PCAP 来源

`input.pcap` 由 [generate_mms_service_pcaps.py](../../../../util/generate_mms_service_pcaps.py) 离线生成，复用 [mms-expect-named-list](../mms-expect-named-list/) 的 COTP/MMS 协商模板。客户端和服务端使用文档保留地址 `192.0.2.10` 和 `192.0.2.20`。
