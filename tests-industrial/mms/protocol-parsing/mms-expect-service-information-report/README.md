# 预期结果

EVE 输出 1 条服务端（TCP 102）到客户端（TCP 41000）的 `information_report` 事件，`pdu_type` 为 `unconfirmed`，`direction` 为 `response`。

启用报告和值日志后，列表名为 `RPT`，`result_count` 为 4。访问结果依次为报告 ID `FixtureReport`、可选字段位图 `0000`、包含位图 `80` 和 unsigned 值 `7`。报告解码成功，包含 1 个成员。

EVE 中 `malformed_data` 事件数为 0。

# PCAP 来源

`input.pcap` 由 [generate_mms_service_pcaps.py](../../../../util/generate_mms_service_pcaps.py) 离线生成，复用 [mms-expect-named-list](../mms-expect-named-list/) 的 COTP/MMS 协商模板。客户端和服务端使用文档保留地址 `192.0.2.10` 和 `192.0.2.20`。
