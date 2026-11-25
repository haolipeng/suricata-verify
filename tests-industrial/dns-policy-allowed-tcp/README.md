# Description

允许的 TCP DNS 查询不告警。 客户端是 10.0.0.10，HOME_NET 是 10.0.0.0/8。允许的服务器是 192.168.1.53。

# PCAP

`input.pcap` 由 `tests/dns_policy/generate_dns_policy_pcaps.py` 生成，来源文件是 `dns_allowed_tcp.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  dns-policy-allowed-tcp --exact --debug-failed
```
