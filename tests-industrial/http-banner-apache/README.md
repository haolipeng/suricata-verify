# Description

Apache Server 头解析为 `software.name=Apache`、`software.version=2.4.58`，
且 `hostname=example.com`。需开启 `http.extended`。不加载规则。

# PCAP

`input.pcap` 复制自 `/home/work/pcaps_dataset/software_version_test/http_apache.pcap`。

# Run

```bash
../suricata-verify/run.py --testdir ../suricata-verify/tests-industrial \
  http-banner-apache --exact --debug-failed
```
