# Description

15432 上的完整 Startup 认出 PostgreSQL 16.4，不需要把该端口写入 detection-ports。 不加载规则。pgsql 解析由参数显式打开。

# PCAP

`input.pcap` 来自原先的 `pgsql_15432_complete.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  pgsql-15432-complete --exact --debug-failed
```
