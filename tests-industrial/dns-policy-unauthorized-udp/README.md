# Description

未授权的 UDP DNS 查询告警 SID 900530001，且没有其他告警。 客户端是 10.0.0.10，HOME_NET 是 10.0.0.0/8。允许的服务器是 192.168.1.53。

# PCAP

`input.pcap` 是固定样本，原文件名是 `dns_unauthorized_udp.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  dns-policy-unauthorized-udp --exact --debug-failed
```
