# Description

默认只探测 3306 时，标准端口 Greeting 产生 1 条 mysql 事件。 不加载规则。

# PCAP

`input.pcap` 来自原先的 `mysql_3306_standard.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  mysql-3306-standard --exact --debug-failed
```
