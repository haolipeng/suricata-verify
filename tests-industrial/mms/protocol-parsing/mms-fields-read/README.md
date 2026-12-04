# mms-fields-read

样本取自 `pcaps_dataset/iec61850-mms/simulated/services/read/data-choice/iec61850_mms_read_data_structure.pcap`。
本目录的 `input.pcap` 是原始文件的副本，SHA-256 为 `2c256da192cb2dfaa37bd24a5c6e314584d98701061754558c2312634e1b7138`。

使用 TShark 3.6.2 标注。在本目录复核两帧的 MMS 解码：

```sh
tshark -n -r input.pcap -Y 'frame.number == 12 || frame.number == 14' -O mms
```

| 帧 | 报文与 EVE 字段 |
| --- | --- |
| 12 | Read 确认请求，`invokeID=100`。唯一的 `listOfVariable` 项为 domain-specific，`domainId` 和 `itemId` 分别映射到 `variables[0].domain="IED1LD0"` 和 `variables[0].item="ST$Structure"`，`scope="domain_specific"`。 |
| 14 | 同一调用的确认响应。一个成功的 AccessResult 对应 `result_count=1`、`results[0].success=true` 和 `data.type="structure"`。结构中的三个 Data 依次为 boolean `false`、unsigned `42`、visible-string `"S"`。 |

`result_count` 取报文结果数，`results[0].data.children[*].index` 取子项在报文中的位置，从 0 开始。回归按消息内容定位，严格核验子项的顺序、类型和值。
