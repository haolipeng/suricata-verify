# Description

默认配置不把 16379 上的完整 RESP 认成 Redis。 不加载规则。

# PCAP

`input.pcap` 来自原先的 `redis_16379_complete.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  redis-16379-complete-default --exact --debug-failed
```
