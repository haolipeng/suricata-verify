# Description

超大声明长度的相似首包不被认成 pgsql。 不加载规则。pgsql 解析由参数显式打开。

# PCAP

`input.pcap` 来自原先的 `pgsql_15432_oversized.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  pgsql-15432-oversized --exact --debug-failed
```
