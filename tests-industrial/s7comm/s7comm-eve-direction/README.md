# Description

检查第 7 至 10 帧的四条 S7 事件。请求与响应的 `rosctr`、IP、端口和 MAC 方向均须与抓包一致。
其中两条为 PLC Control。第 9 帧请求的 `pi_service` 为 `_INSE`，第 10 帧响应省略该字段。

# PCAP

固定输入 `input.pcap` 与 `pcaps_dataset/s7_common/s7comm_plc_control_full.pcap` 的 SHA-256 相同。

# Run

```bash
../suricata-verify/run.py --testdir ../suricata-verify/tests-industrial \
  s7comm-eve-direction --exact --debug-failed
```
