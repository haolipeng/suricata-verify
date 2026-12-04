# Description

CSWI 分闸反例：`SBOw(false)` → `Cancel` → `Oper(false)`。Cancel 清 flowbit，后续 Oper 不应触发 `9000010`。

# PCAP

```bash
python3 tools/mms_generate/generate_mms_cswi_trip_pcaps.py --case sbo-cancel-oper
```

# Run

```bash
../suricata-verify/run.py --testdir ../suricata-verify/tests-industrial \
  mms-cswi-trip-sbo-cancel-oper --exact --debug-failed
```
