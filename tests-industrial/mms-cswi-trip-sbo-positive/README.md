# Description

CSWI 分闸正例：同流 `SBOw(false)` → `Oper(false)`。

期望仅 SID `9000010` 告警；`9000009`/`9000011` 为 flowbits 辅助（noalert），告警计数为 0。

# PCAP

由本仓库生成：

```bash
python3 tools/mms_generate/generate_mms_cswi_trip_pcaps.py --case sbo-positive
```

拷贝自 `pcap/generated_mms_cswi_trip/iec61850_mms_cswi_trip_sbo_positive.pcap`。

# Run

```bash
../suricata-verify/run.py --testdir ../suricata-verify/tests-industrial \
  mms-cswi-trip-sbo-positive --exact --debug-failed
```
