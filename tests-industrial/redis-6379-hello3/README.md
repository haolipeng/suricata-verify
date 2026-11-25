# Description

默认探测 6379 时，HELLO 3 认出 redis 7.2.4，并且流的协议名是 redis。 不加载规则。

# PCAP

`input.pcap` 来自原先的 `redis_6379_hello3.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  redis-6379-hello3 --exact --debug-failed
```
