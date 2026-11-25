# Description

SSH 出现在非 60012 端口，只告警 SID 900601202。 允许来源是 198.51.100.10，类别 SSH_ALLOW。

# PCAP

`input.pcap` 由 `tests/ssh_policy/generate_ssh_policy_pcaps.py` 生成，来源文件是 `ssh_wrong_port.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  ssh-policy-wrong-port --exact --debug-failed
```
