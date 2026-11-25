# Description

四个 S7 事件的 rosctr 顺序和 IP、端口、MAC 方向与抓包一致。 不加载规则。

# PCAP

`input.pcap` 复制自 `/home/work/suricata-8.0.4-study/tests/s7comm/fixtures/s7comm_plc_control_full.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  s7comm-eve-direction --exact --debug-failed
```
