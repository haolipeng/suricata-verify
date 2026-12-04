# Description

nginx Server 头解析为 `software.name=nginx`、`software.version=1.18.0`，
且 `hostname=127.0.0.1`。需开启 `http.extended`。不加载规则。

# PCAP

`input.pcap` 复制自 `/home/work/pcaps_dataset/software_version_test/http_nginx.pcap`。

# Run

```bash
../suricata-verify/run.py --testdir ../suricata-verify/tests-industrial \
  http-banner-nginx --exact --debug-failed
```
