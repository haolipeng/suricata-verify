# InformationReport 显式变量列表

原始第 299 帧是 TCP/1102 上的普通 MMS 主动通知，无调用号。按顺序检查 `interop` 域的 `integer`、`boolean` 两个变量，成功结果依次为整数 −123 和布尔值 true，`truncated=false`。第 300 帧使用命名变量列表并携带相同的值。第 351 帧向端口 60744 再次上报这两个显式变量。用第 299 帧的端口对（1102 → 60710）和显式变量成员唯一定位该通知。

`input.pcap` 来自 `pcaps_dataset/iec61850-mms/real-traffic/lab-captures/ot-fabric-interop/dscsystems_mms-server_mms-client-libiec61850.pcap`。 [上游采集清单](https://github.com/otfabric/go-mms-trace/blob/ab3c977b9ed37c17c54225d91f2cb0dc2a9396f7/testdata/captures/interop/manifest.json) · [MIT](LICENSE.txt)

SHA-256 为 `fbce5e2c5bd2d7cd86711410935d17c675cf5846c756667345a479e688b620e7`。
