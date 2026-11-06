# mms-name-list-boundaries

固定 GetNameList 端到端回归，需本项目扩展 MMS 解析器的 Suricata 8 构建。

0、1、64、65、100、127、128 项与 moreFollows 缺省/true/false 的 21 种组合；预算内全部保留，128 项不截断。

输入由 Suricata 仓库 `tools/generate_mms_name_list_pcaps.py` 与共享 `tools/mms_pcap/name_list.py` 生成。
含完整 TCP、COTP、ACSE/MMS 协商，双向应用数据最多 1024 字节连续 TCP 分段。
没有原始设备大抓包、现场地址或私人数据依赖。

## 固定断言

- invoke 100，`count0_none`：保留 0 项，more_follows=true，本地截断=false，错误=无。
- invoke 101，`count0_true`：保留 0 项，more_follows=true，本地截断=false，错误=无。
- invoke 102，`count0_false`：保留 0 项，more_follows=false，本地截断=false，错误=无。
- invoke 103，`count1_none`：保留 1 项，more_follows=true，本地截断=false，错误=无。
- invoke 104，`count1_true`：保留 1 项，more_follows=true，本地截断=false，错误=无。
- invoke 105，`count1_false`：保留 1 项，more_follows=false，本地截断=false，错误=无。
- invoke 106，`count64_none`：保留 64 项，more_follows=true，本地截断=false，错误=无。
- invoke 107，`count64_true`：保留 64 项，more_follows=true，本地截断=false，错误=无。
- invoke 108，`count64_false`：保留 64 项，more_follows=false，本地截断=false，错误=无。
- invoke 109，`count65_none`：保留 65 项，more_follows=true，本地截断=false，错误=无。
- invoke 110，`count65_true`：保留 65 项，more_follows=true，本地截断=false，错误=无。
- invoke 111，`count65_false`：保留 65 项，more_follows=false，本地截断=false，错误=无。
- invoke 112，`count100_none`：保留 100 项，more_follows=true，本地截断=false，错误=无。
- invoke 113，`count100_true`：保留 100 项，more_follows=true，本地截断=false，错误=无。
- invoke 114，`count100_false`：保留 100 项，more_follows=false，本地截断=false，错误=无。
- invoke 115，`count127_none`：保留 127 项，more_follows=true，本地截断=false，错误=无。
- invoke 116，`count127_true`：保留 127 项，more_follows=true，本地截断=false，错误=无。
- invoke 117，`count127_false`：保留 127 项，more_follows=false，本地截断=false，错误=无。
- invoke 118，`count128_none`：保留 128 项，more_follows=true，本地截断=false，错误=无。
- invoke 119，`count128_true`：保留 128 项，more_follows=true，本地截断=false，错误=无。
- invoke 120，`count128_false`：保留 128 项，more_follows=false，本地截断=false，错误=无。

`expected.json` 存储全部名称及明确期望，不读取解析器预算常量。
YAML 检查请求/响应唯一性与基本字段；共享 checker 逐项检查名称、顺序、重复项、计数、分页、截断及错误字段的存在性和类型，拒绝缺失/重复/额外响应与 malformed_data 异常。
损坏输入应通过 GetNameList 局部错误字段报告，不能丢弃整个响应。

## 生成与执行

从 Suricata 源码根目录运行（仅重新生成需要 Scapy）：

```bash
python3 tools/generate_mms_name_list_pcaps.py --out-dir ../suricata-verify/tests-industrial
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial mms-name-list-boundaries --exact --debug-failed
```

生成器只写 input.pcap 和 expected.json，保留 YAML 和说明。
正式运行只用框架、固定输入和标准库 checker，不调用 Scapy、tshark 或诊断回放执行器。
沿用现有 MMS 的 --no-validation：当前通用 schema 未声明扩展对象，所有用例断言仍执行。
框架 shell 检查不支持 Windows；本用例在 Linux 验证。深度超限由 Rust 单测覆盖，不计入本 pcap 场景。
