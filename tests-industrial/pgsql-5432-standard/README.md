# Description

标准端口 5432 认出 PostgreSQL 16.4。 不加载规则。pgsql 解析由参数显式打开。

# PCAP

`input.pcap` 来自原先的 `pgsql_5432_standard.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  pgsql-5432-standard --exact --debug-failed
```
