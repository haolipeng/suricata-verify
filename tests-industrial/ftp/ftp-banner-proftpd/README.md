# Description

ProFTPD 220 banner 解析为 `software.name=ProFTPD`、`software.version=1.3.8`。不加载规则。

# PCAP

`input.pcap` 复制自 `/home/work/pcaps_dataset/software_version_test/ftp_proftpd.pcap`。

# Run

```bash
../suricata-verify/run.py --testdir ../suricata-verify/tests-industrial \
  ftp-banner-proftpd --exact --debug-failed
```
