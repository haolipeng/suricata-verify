# Description

IEC 60870-5-104 流量识别为 `app_proto: iec104`（6 条 flow），并输出 52 条
`iec104` 事务日志：I 帧 19、S 帧 17、U 帧 16。不加载规则。

# PCAP

`input.pcap` 复制自 `/home/work/pcaps_dataset/iec104/iec60780-5-104.pcap`
（上游文件名写作 `iec60780`，对应标准为 IEC 60870-5-104）。

# Run

```bash
../suricata-verify/run.py --testdir ../suricata-verify/tests-industrial \
  iec104-basic --exact --debug-failed
```
