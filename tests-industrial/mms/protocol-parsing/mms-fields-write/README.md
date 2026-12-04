# mms-fields-write

样本取自 `pcaps_dataset/iec61850-mms/simulated/services/write/write_03_multi_variable_struct_partial_failure.pcap`。
本目录的 `input.pcap` 是原始文件的副本，SHA-256 为 `5456f4bcd5509a3b0c550ed664ef087f9f25d14d2553972766e1fb500ee95f82`。

使用 TShark 3.6.2 标注。在本目录复核两帧的 MMS 解码：

```sh
tshark -n -r input.pcap -Y 'frame.number == 12 || frame.number == 14' -O mms
```

| 帧 | 报文与 EVE 字段 |
| --- | --- |
| 12 | Write 确认请求，`invokeID=2`。按位置配对 `listOfVariable` 和 `listOfData` 得到 `write_items`。第一项为域 `LD1` 下的 `XCBR1$CO$Pos`，值为结构，子项 0 是 boolean `true`，子项 1 是 unsigned `7`。第二项为 VMD 范围的 `GlobalWrite`，值为 visible-string `"ON"`。 |
| 14 | 同一调用的确认响应。第一个 Write-Response 项为 success，对应 `write_results[0].success=true`。第二项为 failure (3)，对应 `write_results[1].success=false` 和 `write_results[1].error="object-access-denied"`。 |

EVE 的 `variable.scope` 分别为 `domain_specific` 和 `vmd_specific`，结构子项的 `index` 由报文顺序导出。预期文件中成功项的 `"$absent": ["error"]` 要求 EVE 省略该字段，显式的 `null` 也会触发失败。
