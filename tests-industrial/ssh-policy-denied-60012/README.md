# Description

未列入 SSH_ALLOW 的来源访问 60012，只告警 SID 900601201。 允许来源是 198.51.100.10，类别 SSH_ALLOW。

# PCAP

`input.pcap` 由 `tests/ssh_policy/generate_ssh_policy_pcaps.py` 生成，来源文件是 `ssh_denied_60012.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  ssh-policy-denied-60012 --exact --debug-failed
```
