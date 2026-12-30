# ZWRT 固件构建

按 [ZWRT 编译教程](https://github.com/fxfall/ZWRT/issues/269) 从 `fxfall/ZWRT@next` 构建中兴路由器固件。

## 支持的机型

四个机型共用 `zte/zx279133` 构建目标。下载固件时，以表中的设备 ID 匹配文件名。

| 机型 | 设备 ID | 镜像文件名中的平台 |
| --- | --- | --- |
| F7005MV3 | `zte_f7005mv3` | `zx279133` |
| F7615MV30 | `zte_f7615mv30` | `zx279133` |
| G7615AV5 | `zte_g7615av5` | `zx279133` |
| G7615A | `zte_g7615a` | `zx279132` |

G7615A 的持久化刷写需要 Syzygy U-Boot，刷机前请查阅 [ZWRT 刷机说明](https://github.com/fxfall/ZWRT/blob/next/docs/flashing/README.md)。

## 构建和下载

将本项目提交并推送到 GitHub 仓库的默认分支。在 **Actions → Build ZWRT Firmware → Run workflow** 手动触发，一次构建四个型号。

- `enable_ccache` 默认开启，复用编译缓存和下载的源码包。
- `all_kmods` 默认关闭。开启后，当次构建的内核模块和索引会随固件一起发布。
- 构建成功后，在 **Releases** 下载对应设备 ID 的 `*-squashfs-sysupgrade.bin`、`*-initramfs.itb` 和 `sha256sums`。

## 固件预装的插件和组件

四个机型共用以下软件包配置，可在 [机型配置](configs/zte-zx279133.config) 中调整。

| 软件包 | 用途 |
| --- | --- |
| `firewall4` | 基础防火墙组件，使用 nftables 处理防火墙规则。 |
| `luci-app-zte-sqm` | 在 LuCI 中管理中兴 NPU 的智能队列和限速。 |
| `fwupdate` | 固件升级后端，从 GitHub Releases 检查并安装与当前机型匹配的固件。 |
| `luci-app-fwupdate` | 在 LuCI 中在线升级固件。 |
| `luci-app-prism` | 在 LuCI 中配置 Prism 策略分流。 |
| `zmeshd` | ZMesh 主控服务，负责 Mesh 组网和节点管理。 |
| `luci-app-zmesh` | 在 LuCI 中查看和管理 ZMesh 节点。 |
| `zte-audit` | 借助中兴 NPU 审计 DNS、HTTP、TLS 等应用层网络活动。 |
| `luci-app-zte-audit` | 在 LuCI 中查看和管理中兴 NPU 的网络审计。 |
| `honk` | 基于 eBPF 的透明代理，内嵌 doona Web 管理界面。 |
| `luci-app-honk` | 在 LuCI 中配置 honk 和管理服务。 |
| `vmlinux-btf-builtin` | 让 honk 使用固件内核自带的 BTF。 |
| `luci-theme-maofan` | 四个机型的默认 LuCI 主题。 |
| `luci-app-maofan` | 在 LuCI 中查看 MaoFan 家庭网络仪表盘。 |
| `maofan-data` | 为 MaoFan 仪表盘采集数据。 |
| `maofan-stun` | 为 MaoFan 提供 NAT 类型探测。 |
| `nlbwmon` | 统计局域网设备流量。 |

honk 默认关闭。编辑 `/etc/honk/config.dae`，按实际网络设置 LAN 接口，再从 LuCI 的 **服务 → honk** 启动。如果设备已有运行中的 dae，先停用 dae。doona 默认通过路由器的 LAN IP 和端口 `9527` 访问。 [honk OpenWrt 使用说明](https://daeuniverse.org/openwrt/)

刷入本固件后的首次启动会将 LuCI 主题设为 MaoFan，保留配置升级也会应用这个设置。启动后可在 LuCI 的 **系统 → 系统 → 语言和界面** 切换主题。
