# 预期结果

EVE 输出 1 条服务端（TCP 102）到客户端（TCP 41000）的 `event_notification` 事件，`pdu_type` 为 `unconfirmed`，`direction` 为 `response`。

EVE 中 `malformed_data` 事件数为 0。

# PCAP 来源

`input.pcap` 由 [generate_mms_service_pcaps.py](../../../../util/generate_mms_service_pcaps.py) 离线生成，复用 [mms-expect-named-list](../mms-expect-named-list/) 的 COTP/MMS 协商模板。客户端和服务端使用文档保留地址 `192.0.2.10` 和 `192.0.2.20`。
