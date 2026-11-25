# Description

默认配置不把 HTTP、TLS、普通文本、截断或畸形 RESP 认成 Redis。 不加载规则。

# PCAP

`input.pcap` 来自原先的 `redis_6379_lookalikes.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  redis-6379-lookalikes --exact --debug-failed
```
