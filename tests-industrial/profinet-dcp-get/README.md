# Description

合成 DCP Get 的请求选择器和响应地址字段与冻结值一致。 不加载规则。

# PCAP

`input.pcap` 复制自 `/home/work/pcaps_dataset/profinet_synthetic/synthetic-get-dcp.pcap`。

# Run

```bash
../suricata-verify/run.py --no-validation --testdir ../suricata-verify/tests-industrial \
  profinet-dcp-get --exact --debug-failed
```
