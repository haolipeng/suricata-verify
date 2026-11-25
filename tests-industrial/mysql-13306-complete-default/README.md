# Description

默认配置不把 13306 上的完整 Greeting 认成 MySQL。 不加载规则。

# PCAP

`input.pcap` 来自原先的 `mysql_13306_complete.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  mysql-13306-complete-default --exact --debug-failed
```
