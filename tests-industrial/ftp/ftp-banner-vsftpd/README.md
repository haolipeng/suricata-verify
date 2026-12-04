# Description

vsFTPd 220 banner 解析为 `software.name=vsFTPd`、`software.version=3.0.5`。不加载规则。

# PCAP

`input.pcap` 复制自 `/home/work/pcaps_dataset/software_version_test/ftp_banner.pcap`。

# Run

```bash
../suricata-verify/run.py --testdir ../suricata-verify/tests-industrial \
  ftp-banner-vsftpd --exact --debug-failed
```
