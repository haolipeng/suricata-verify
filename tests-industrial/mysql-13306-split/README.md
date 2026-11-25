# Description

探测端口包含 13306 时，分段 Greeting 认出 MySQL 8.0.36，协议版本 10。 不加载规则。

# PCAP

`input.pcap` 来自原先的 `mysql_13306_split.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  mysql-13306-split --exact --debug-failed
```
