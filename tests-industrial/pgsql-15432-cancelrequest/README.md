# Description

15432 上的 CancelRequest 认成一条 pgsql 流。 不加载规则。pgsql 解析由参数显式打开。

# PCAP

`input.pcap` 来自原先的 `pgsql_15432_cancelrequest.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  pgsql-15432-cancelrequest --exact --debug-failed
```
