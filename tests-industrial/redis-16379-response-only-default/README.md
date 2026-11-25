# Description

默认配置不把 16379 上只有响应的流量认成 Redis。 不加载规则。

# PCAP

`input.pcap` 来自原先的 `redis_16379_response_only.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  redis-16379-response-only-default --exact --debug-failed
```
