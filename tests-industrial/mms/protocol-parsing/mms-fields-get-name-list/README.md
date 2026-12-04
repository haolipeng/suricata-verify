# mms-fields-get-name-list

样本取自 `pcaps_dataset/iec61850-mms/simulated/services/enumeration/get_name_list_request_response.pcap`。
本目录的 `input.pcap` 是原始文件的副本，SHA-256 为 `00544cb393d717c74370bee8bcb55f494d39fd19c8749be101b291abe7b4e71c`。

使用 TShark 3.6.2 标注。在本目录复核两帧的 MMS 解码：

```sh
tshark -n -r input.pcap -Y 'frame.number == 12 || frame.number == 14' -O mms
```

| 帧 | 报文与 EVE 字段 |
| --- | --- |
| 12 | GetNameList 确认请求。`objectClass` 的枚举值 0 映射到 `object_class="named_variable"`，`objectScope=vmdSpecific` 映射到 `object_scope="vmd_specific"`。 |
| 14 | 同一调用的确认响应。`listOfIdentifier` 仅含 `mu`，对应 `identifiers=["mu"]`。报文的 `moreFollows: False` 对应 `more_follows=false`。 |

两帧都携带 `invokeID=0`，EVE 应保留整数 `invoke_id=0`。响应的 `identifier_count=1` 由名称列表长度导出。检查器分别核验编号、分页布尔值和字段是否存在。
