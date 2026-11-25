# Description

合成 DCP Hello 的请求和响应字段与冻结值一致。 不加载规则。

# PCAP

`input.pcap` 复制自 `/home/work/pcaps_dataset/profinet_synthetic/synthetic-hello-dcp.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  profinet-dcp-hello --exact --debug-failed
```
