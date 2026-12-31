# ZWRT 固件构建

按 [ZWRT 编译教程](https://github.com/fxfall/ZWRT/issues/269) 从 `fxfall/ZWRT@master` 构建中兴路由器固件。

## 支持的机型

工作流从同一个 ZWRT 提交构建 `zte/zx279133` 和 `zte/zx279132`，并将产物发布到同一个 Release。下载固件时，以表中的设备 ID 匹配文件名。

| 机型 | 设备 ID | 镜像文件名中的平台 |
| --- | --- | --- |
| F7005MV3 | `zte_f7005mv3` | `zx279133` |
| F7615MV30 | `zte_f7615mv30` | `zx279133` |
| G7615AV5 | `zte_g7615av5` | `zx279133` |
| G7615A | `zte_g7615a` | `zx279132` |

G7615A 的持久化刷写需要 Syzygy U-Boot，刷机前请查阅 [ZWRT 刷机说明](https://github.com/fxfall/ZWRT/blob/master/docs/flashing/README.md)。

## 构建和下载

将本项目提交并推送到 GitHub 仓库的默认分支。在 **Actions → Build ZWRT Firmware → Run workflow** 手动触发，一次构建四个型号。

工作流也会每天北京时间 11:07 定时运行，启用编译和下载缓存。

- `enable_ccache` 默认开启，复用编译缓存和下载的源码包。
- `all_kmods` 默认关闭。开启后，两个目标的内核模块和索引会随固件发布，ZX279133 对应 `zwrt-kmods-packages.tar.zst`，ZX279132 对应 `zx279132-zwrt-kmods-packages.tar.zst`。

构建成功后，在 **Releases** 下载与设备 ID 匹配的 `*-squashfs-sysupgrade.bin` 或 `*-initramfs.itb`。ZX279133 使用 `sha256sums` 校验，ZX279132 使用 `zx279132-sha256sums`。发布前，工作流会检查四个机型的两种镜像是否齐全，并逐机型核对 `honk`、`luci-app-honk`、硬件状态插件及其简中语言包。

## 构建配置选定的软件包

两个目标分别使用 [ZX279133 配置](configs/zte-zx279133.config) 和 [ZX279132 配置](configs/zte-zx279132.config)。下表列出它们共同启用的软件包。实际预装清单可查看 Release 中与镜像设备 ID 对应的 `*-<设备 ID>.manifest`。

| 软件包 | 用途 |
| --- | --- |
| `firewall4` | 基础防火墙组件，使用 nftables 处理防火墙规则。 |
| `luci-app-zte-sqm` | 在 LuCI 中管理中兴 NPU 的智能队列和限速。 |
| `luci-app-prism` | 在 LuCI 中配置 Prism 策略分流。 |
| `zmeshd` | ZMesh 主控服务，负责 Mesh 组网和节点管理。 |
| `luci-app-zmesh` | 在 LuCI 中查看和管理 ZMesh 节点。 |
| `zte-audit` | 借助中兴 NPU 审计 DNS、HTTP、TLS 等应用层网络活动。 |
| `luci-app-zte-audit` | 在 LuCI 中查看和管理中兴 NPU 的网络审计。 |
| `honk` | 基于 eBPF 的透明代理，内嵌 doona Web 管理界面。 |
| `luci-app-honk` | 在 LuCI 中配置 honk 和管理服务。 |
| `vmlinux-btf-builtin` | 让 honk 使用固件内核自带的 BTF。 |

## 查看硬件状态

登录 LuCI 后，打开 **状态 → 硬件状态** 查看 CPU 负载、温度、网口流量和 PON 光功率。PON 数据通过 ZWRT 的 `zte-ponctl status-json` 读取。

| 机型 | LuCI 插件 | 简体中文语言包 |
| --- | --- | --- |
| F7005MV3、F7615MV30、G7615AV5 | `luci-app-zx279133-hw` | `luci-i18n-zx279133-hw-zh-cn` |
| G7615A | `luci-app-zx279132-hw` | `luci-i18n-zx279132-hw-zh-cn` |

PON 光口、ZTE SQM 和 CPU 调频的简中包由上游默认配置提供。honk 的 LuCI 翻译由 `luci-i18n-daeuniverse-zh-cn` 提供。

## 启用 honk

honk 默认关闭。编辑 `/etc/honk/config.dae`，按实际网络设置 LAN 接口，再从 LuCI 的 **服务 → honk** 启动。如果设备已有运行中的 dae，先停用 dae。doona 默认通过路由器的 LAN IP 和端口 `9527` 访问。 [honk OpenWrt 使用说明](https://daeuniverse.org/openwrt/)
