# Description

PLC 停止请求 pi_service 为 P_PROGRAM，响应没有 pi_service。 不加载规则。

# PCAP

`input.pcap` 复制自 `/home/work/pcaps_dataset/s7_common/s7comm_plc_stop_full.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  s7comm-plc-stop --exact --debug-failed
```
