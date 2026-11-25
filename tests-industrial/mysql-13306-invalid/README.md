# Description

即使探测端口包含 13306，结构非法的 Greeting 也不产生 mysql 事件。 不加载规则。

# PCAP

`input.pcap` 来自原先的 `mysql_13306_invalid.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  mysql-13306-invalid --exact --debug-failed
```
