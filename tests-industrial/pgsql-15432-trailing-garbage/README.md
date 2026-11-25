# Description

帧内尾随垃圾的相似首包不被认成 pgsql。 不加载规则。pgsql 解析由参数显式打开。

# PCAP

`input.pcap` 来自原先的 `pgsql_15432_trailing_garbage.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  pgsql-15432-trailing-garbage --exact --debug-failed
```
