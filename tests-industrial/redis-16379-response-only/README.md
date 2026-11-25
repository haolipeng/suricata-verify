# Description

探测端口包含 16379 时，只有响应的流量记成一条 Redis 流。 不加载规则。

# PCAP

`input.pcap` 来自原先的 `redis_16379_response_only.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  redis-16379-response-only --exact --debug-failed
```
