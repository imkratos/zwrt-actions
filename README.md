# ZWRT 固件构建

按 [ZWRT 编译教程](https://github.com/fxfall/ZWRT/issues/269) 从 `fxfall/ZWRT@next` 构建三个机型。三个机型共用 `zte/zx279133` 构建目标，各自使用对应的设备软件包。

| 机型 | 设备 ID | 镜像文件名中的平台 |
| --- | --- | --- |
| F7005MV3 | `zte_f7005mv3` | `zx279133` |
| G7615AV5 | `zte_g7615av5` | `zx279133` |
| G7615A | `zte_g7615a` | `zx279132` |

将本项目提交并推送到 GitHub 仓库的默认分支。在 **Actions → Build ZWRT Firmware → Run workflow** 手动触发，一次构建三个型号。

- `enable_ccache` 默认开启，复用编译缓存和下载的源码包。
- `all_kmods` 默认关闭。开启后，当次构建的内核模块和索引会随固件一起发布。
- 构建成功后，在 **Releases** 下载对应设备 ID 的 `*-squashfs-sysupgrade.bin`、`*-initramfs.itb` 和 `sha256sums`。

在 [机型配置](configs/zte-zx279133.config) 中增减插件。配置默认启用 NPU SQM、固件在线升级、Prism 和 ZMesh 主控及其 LuCI 界面。G7615A 的持久化刷写需要 Syzygy U-Boot，刷机前请查阅 [ZWRT 刷机说明](https://github.com/fxfall/ZWRT/blob/next/docs/flashing/README.md)。
