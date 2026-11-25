# Description

探测端口包含 16379 时，完整 RESP 认出 redis 7.2.4，并且流的协议名是 redis。 不加载规则。

# PCAP

`input.pcap` 来自原先的 `redis_16379_complete.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  redis-16379-complete --exact --debug-failed
```
