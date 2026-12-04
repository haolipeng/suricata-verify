# Description

合闸反例：`SBOw(true)` → `Oper(true)`。规则只匹配 `boolean:false`，不应告 `9000010`。

# Run

```bash
../suricata-verify/run.py --testdir ../suricata-verify/tests-industrial \
  mms-cswi-trip-sbo-close --exact --debug-failed
```
