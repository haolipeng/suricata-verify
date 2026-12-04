# Industrial protocol regression tests

本目录维护工业协议解析、EVE 输出与检测规则回归，当前覆盖 MMS、GOOSE、S7Comm、PROFINET DCP、
IEC104，以及 FTP/HTTP/MySQL/Redis/PostgreSQL/DNS/SSH 等软件版本与策略探测 case。
`tests-industrial` 表示协议领域；各 case 名继续使用协议前缀，不按具体行业命名。

2026-11-03 从 `tests-power` 更名，当时 69 个 case、固定输入和预期均保留。
2026-11-06 新增 ObtainFile 源路径、control_action、setting_change 共 12 个固定 SID case。
随后补齐 `mms-write-domain-{positive,negative}`，并把 `mms-write-domain-multivariable`
的 SID 从错误的 `9000002` 改为仓库规则 `9000003`。当时记为 83 个 case。
其后陆续补齐数据库/SSH/DNS 策略与字段 case；2026-11-26 新增
`ftp-banner-{proftpd,vsftpd}`、`http-banner-{apache,nginx}`、`iec104-basic`。
旧日志中的 `tests-power` 是当时的实际执行路径。当前命令使用 `tests-industrial`。

当前共 12 个协议、170 个用例。第一层为协议目录，用例以末级目录名标识。

| 协议目录 | 用例数 |
| --- | ---: |
| `dns/` | 4 |
| `ftp/` | 2 |
| `goose/` | 1 |
| `http/` | 2 |
| `iec104/` | 1 |
| `mms/` | 125 |
| `mysql/` | 7 |
| `pgsql/` | 8 |
| `profinet/` | 3 |
| `redis/` | 10 |
| `s7comm/` | 4 |
| `ssh/` | 3 |

MMS 用例在 `mms/<验证目标>/<用例名>/` 下。

| MMS 子目录 | 用例数 |
| --- | ---: |
| `alerts/` | 69 |
| `protocol-parsing/` | 48 |
| `control/` | 5 |
| `file-upload/` | 1 |
| `file-download/` | 1 |
| `asset-identification/` | 1 |
| `firmware-write/`（待建） | 0 |
| `firmware-download/`（待建） | 0 |

如需重新生成 18 份合成服务 PCAP，在 suricata-verify 根目录安装 Scapy 后运行：

```bash
python3 util/generate_mms_service_pcaps.py
```

生成器默认写入 `tests-industrial/mms/protocol-parsing/`，可用 `--output-dir` 指定其他输出父目录。

从包含本项目协议扩展的 Suricata 构建目录运行：

```bash
bash tests/run_e2e_verify.sh -j 4
# 或直接调用框架：
../suricata-verify/run.py --testdir ../suricata-verify/tests-industrial mms-name-list- -j 4
```

默认执行 `etc/schema.json` 校验。case 的 YAML 和 shell 字段检查仍执行。
每个 case 的输入、预期和依赖见各自 README。默认输出保存在各用例的 `output/`。指定 `--outdir` 时，写入 `<outdir>/<用例名>/output/`。

更名前基线为 67 通过、2 失败、0 跳过：GOOSE 统计检查与 S7Comm 字段断言存在失败。
这些失败应单独定位；不能将仅目录更名报告为全部协议验收通过。
