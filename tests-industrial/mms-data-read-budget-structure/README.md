# mms-data-read-budget-structure

固定 MMS Data 节点预算端到端回归。完整 TCP、COTP、ACSE/MMS 协商，匹配请求和响应；双向应用数据最多 1024 字节分段。

## 固定验收

- invoke 100，方向 response，参数 `{"sent_leaves": 4095, "retained_leaves": 4095, "unknown_every": 257}`；各树节点数 `[4096]`。
- invoke 101，方向 response，参数 `{"sent_leaves": 4096, "retained_leaves": 4095, "unknown_every": 257}`；各树节点数 `[4096]`。

expected.json 明确记录每个节点的类型、index、值、children 和截断状态。预算含根、空容器和 Unknown；每棵顶层树独立。
预算边界中的合法 objId（1.0.9506.1.1）预期输出 Unknown；不得产生 MMS malformed_data。
所有输入 BER 均合法。

## 重建与执行

从 Suricata 仓库根目录（Python 需安装 scapy）：

```bash
python3 tools/generate_mms_data_budget_pcaps.py --out-dir ../suricata-verify/tests-industrial
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial mms-data-read-budget-structure --exact --debug-failed
```

生成器仅写 input.pcap 和 expected.json。test.yaml 检查消息元数据，util/check_mms_data_budget.py 递归检查全部树，按服务、方向和 invoke ID 唯一定位。--no-validation 仅跳过尚不支持 MMS 扩展对象的通用 schema。
