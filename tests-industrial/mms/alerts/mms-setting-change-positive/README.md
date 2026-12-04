# Description

保护定值正例：EditSG → PTOC `$SE$` setVal → CnfEdit=TRUE。仅 SID `9000022` 告警。

# PCAP

```bash
python3 tools/mms_generate/generate_mms_setting_change_pcaps.py --case positive
```

# Run

```bash
../suricata-verify/run.py --testdir ../suricata-verify/tests-industrial \
  mms-setting-change-positive --exact --debug-failed
```
