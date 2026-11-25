# Description

即使探测端口包含 16379，非法 RESP 也不认成 Redis。 不加载规则。

# PCAP

`input.pcap` 来自原先的 `redis_16379_invalid.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  redis-16379-invalid --exact --debug-failed
```
