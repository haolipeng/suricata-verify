# mms-name-list-invalid-identifiers

固定 GetNameList 端到端回归，需本项目扩展 MMS 解析器的 Suricata 8 构建。

1 或 128 项后追加坏长度、错误标签、非法 VisibleString 的 6 种组合；保留合法前缀、报告 invalid_identifier_tlv，坏第 129 项不算预算截断，仍读取 moreFollows=false。

输入由 Suricata 仓库 `tools/generate_mms_name_list_pcaps.py` 与共享 `tools/mms_pcap/name_list.py` 生成。
含完整 TCP、COTP、ACSE/MMS 协商，双向应用数据最多 1024 字节连续 TCP 分段。
没有原始设备大抓包、现场地址或私人数据依赖。

## 固定断言

- invoke 100，`bad_length_after1`：保留 1 项，more_follows=false，本地截断=false，错误=invalid_identifier_tlv。
- invoke 101，`bad_tag_after1`：保留 1 项，more_follows=false，本地截断=false，错误=invalid_identifier_tlv。
- invoke 102，`bad_string_after1`：保留 1 项，more_follows=false，本地截断=false，错误=invalid_identifier_tlv。
- invoke 103，`bad_length_after128`：保留 128 项，more_follows=false，本地截断=false，错误=invalid_identifier_tlv。
- invoke 104，`bad_tag_after128`：保留 128 项，more_follows=false，本地截断=false，错误=invalid_identifier_tlv。
- invoke 105，`bad_string_after128`：保留 128 项，more_follows=false，本地截断=false，错误=invalid_identifier_tlv。

`expected.json` 存储全部名称及明确期望，不读取解析器预算常量。
YAML 检查请求/响应唯一性与基本字段；共享 checker 逐项检查名称、顺序、重复项、计数、分页、截断及错误字段的存在性和类型，拒绝缺失/重复/额外响应与 malformed_data 异常。
损坏输入应通过 GetNameList 局部错误字段报告，不能丢弃整个响应。

## 生成与执行

从 Suricata 源码根目录运行（仅重新生成需要 Scapy）：

```bash
python3 tools/generate_mms_name_list_pcaps.py --out-dir ../suricata-verify/tests-industrial
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial mms-name-list-invalid-identifiers --exact --debug-failed
```

生成器只写 input.pcap 和 expected.json，保留 YAML 和说明。
正式运行只用框架、固定输入和标准库 checker，不调用 Scapy、tshark 或诊断回放执行器。
沿用现有 MMS 的 --no-validation：当前通用 schema 未声明扩展对象，所有用例断言仍执行。
框架 shell 检查不支持 Windows；本用例在 Linux 验证。深度超限由 Rust 单测覆盖，不计入本 pcap 场景。
