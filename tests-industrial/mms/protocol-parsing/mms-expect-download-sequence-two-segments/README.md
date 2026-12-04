# 两段域下载

同一连接向域 `IED1LD0` 下载。按调用号分别检查四对请求和成功响应。

| 原始帧（请求 / 响应） | 调用号 | 预期 |
|---|---:|---|
| 12 / 14 | 301 | 开始下载，能力列表仅含 `firmware`，`domain_sharable=false` |
| 16 / 18 | 302 | 首段 16 字节，`domain_more_follows=true` |
| 20 / 22 | 303 | 末段 16 字节，`domain_more_follows=false` |
| 24 / 26 | 304 | 结束同一域的下载 |

`input.pcap` 来自 `pcaps_dataset/iec61850-mms/simulated/services/firmware-download-to-ied/download_sequence_two_segments.pcap`。

SHA-256 为 `bbb475ce8a143ea74d3b0ab702c45e8f9f119353328a469162fb2e9c069d5bd3`。
