# UFI-TOOLS U60Pro

**简体中文** | [English](README.en.md)

面向 **中兴 U60Pro（内部型号 MU5250）5G 随身 WiFi** 的设备管理工具。

> **上游来源：** 本项目独立适配自 **[kanoqwq/UFI-TOOLS](https://github.com/kanoqwq/UFI-TOOLS)**，
> 感谢 **Minikano 及上游社区贡献者**。本项目沿用并适配 UFI-TOOLS 网页前端及兼容约定，
> 为 U60Pro/OpenWrt 提供 Go 后端。继承内容、下游修改、已核实的文件对应关系及来源记录的局限，
> 详见[上游来源与署名说明](UPSTREAM.md)。本项目不是上游官方发行版，与中兴无隶属或背书关系。

> **许可证：** 适用的新增原创内容采用
> [非商业使用与用途限制许可证 1.1](LICENSE)，**以英文全文为准**。
> 允许非商业使用、修改和免费分享；禁止商业用途（包括企业内部业务使用）及条款列明的恶意、未经授权用途。
> 该许可证属于源码可见许可，不属于 OSI 定义的开源许可。上游、第三方及此前已授予的 MIT 权利不受影响，
> 详见[第三方声明](THIRD_PARTY_NOTICES.md)。

工具以 root 守护进程运行在设备的 **OpenWrt/zwrt** 系统上，通过 `http://<device-IP>:2333`
提供网页控制台，管理网络、WiFi、短信、流量、插件和终端。
Go 后端与原生 JavaScript 前端通过 `go:embed` 打包为单个二进制，目标平台为
`linux/arm64`，使用 `CGO_ENABLED=0` 构建。

## 功能特性

### 设备状态

- 型号、固件、软件版本、CPU、内存、存储、电池与温度。
- 蜂窝信号、5G SA/NSA/4G 模式、服务小区信息及载波聚合。
- 实时及日/月流量统计，保留 24 小时明细采样与 180 天按日历史。

### 网络管理

- 移动数据连接/断开、网络模式偏好及漫游控制。
- 2.4/5 GHz WiFi 名称、密码、频段开关与二维码配网。
- NFC 碰一碰配网及 APN 管理。
- LTE、5G SA/NSA 频段锁定，以及基于 PCI/频点的小区锁定。
- LAN、DHCP、DNS 及客户端 MAC 白名单/黑名单。

### 短信

- 发送、接收、删除及已读/未读标记，支持 UCS2 编解码。
- 通过 SMTP、钉钉或自定义 HTTP 模板转发，支持号码/关键词黑名单。
- 开机与关机通知。

### 系统与扩展

- 插件商店：代理访问远程商店，支持安装、更新、卸载及设备注册。
- OTA 自更新：在线检查、下载、原子替换及可选的后台更新。
- Web 终端：内嵌 ARM64 ttyd 二进制，默认端口为 `1146`。
- 文件浏览、编辑和上传，包括访问真实根文件系统。
- 下载测速、计划任务及 hosts 文件编辑。
- USB 调试控制、`/sdcard/ufi_tools_boot.sh` 开机脚本及恢复出厂协调。
- 主题、中/英/日/越四种界面语言，以及 PWA 安装与离线缓存。

## 快速开始

1. 使用具有 root 权限的 ADB 或 SSH，将编译后的二进制和仓库根目录的 `service.sh`
   复制到 `/data/ufi-tools/`，并为二进制添加执行权限：

   ```sh
   adb push ufi-tools-u60pro /data/ufi-tools/
   adb push service.sh /data/ufi-tools/
   adb shell chmod +x /data/ufi-tools/ufi-tools-u60pro
   ```

2. 在设备 shell 中启动程序：

   ```sh
   /data/ufi-tools/ufi-tools-u60pro &
   ```

   程序会初始化数据目录，并将同目录的 `service.sh` 同步为内嵌版本。
   后续可通过 `sh /data/ufi-tools/service.sh {start|stop|restart|status}` 管理守护进程。
   脚本会核对 PID 和可执行文件路径，避免重复启动。

3. 如需开机自启，在 `/etc/rc.local` 的 `exit 0` 前加入：

   ```sh
   sh /data/ufi-tools/service.sh start
   ```

4. 打开 `http://<device-IP>:2333`，将 `<device-IP>` 替换为设备 IP 地址。
5. **立即修改默认密码 `admin`。** 新密码至少八位，并同时包含字母和数字。

数据以 SQLite 数据库形式存放在 `/data/ufi-tools/data/`，运行日志为
`/data/ufi-tools/ufi-tools-u60pro.log`。

## 工作原理

```text
ufi-tools-u60pro（单二进制，以 root 运行）
  HTTP 服务 :2333 + 内嵌前端 + 内嵌 ttyd
  独立挂载命名空间；/sdcard 映射到持久化存储
  ubus / uci / sysfs <-> OpenWrt/zwrt 设备接口
  SQLite 位于 /data/ufi-tools/data/
```

- **进程隔离：** 在独立挂载命名空间中使用 `pivot_root`，将 `/sdcard` 映射至
  `/data/ufi-tools/sdcard`。文件管理器可通过 `/proc/1/root` 访问真实根目录。
- **设备对接：** 将 OpenWrt 接口及中兴专有操作映射为兼容 UFI-TOOLS 的 goform 字段，
  供网页前端及兼容的第三方工具使用。
- **鉴权：** 默认启用令牌模式。白名单之外的 `/api/*` 请求需要携带 `kano-t`、
  `kano-sign`、`X-Device-Token` 和 `Authorization` 请求头。
  签名及接入方式详见 [API 文档](API文档.md)。
- **云端通信：** 首次启动时，使用由 modem MSN 派生的 UUID 向可配置的插件服务器注册。
  默认服务器为 `https://ufitools.ikuns.top`，用于插件商店、OTA 及通知功能。
- **固件更新：** 首次启动会修改 `/etc/hosts`，屏蔽中兴官方固件更新，可在开发者菜单中恢复。

## 构建

需要 Go 1.25 或更高版本，目标平台为 `linux/arm64`，不依赖 CGO。
仅在重新生成许可证页面时需要 Python 3。

在 POSIX shell 中执行：

```sh
# 修改许可证源文档后，重新生成内嵌声明并检查一致性。
python scripts/sync_licenses.py
python scripts/sync_licenses.py --check

# 同步完整前端，包括 licenses.html 和各语言摘要。
cp -R web-page-main/. internal/webembed/web-page-main/

CGO_ENABLED=0 GOOS=linux GOARCH=arm64 go build -trimpath \
  -ldflags="-s -w -X github.com/local/ufi-tools-u60pro/internal/api.AppVersionCode=20261026" \
  -o build/ufi-tools-u60pro ./cmd/ufi-tools-u60pro
```

请根据实际发布版本选择构建号。产物为单个 ARM64 Linux 可执行文件；
发布包还应包含下方“许可证与分发”中列出的许可文档。

仓库已包含构建必需的内嵌资源：`internal/ttyd/ttyd.aarch64`、
`internal/service/service.sh` 和 `internal/webembed/web-page-main/`。
其中 ttyd 二进制的确切构建来源尚未记录，相关限制见[第三方声明](THIRD_PARTY_NOTICES.md)。

### 源码结构

| 路径 | 用途 |
| --- | --- |
| `cmd/ufi-tools-u60pro/` | 程序入口、挂载命名空间及恢复出厂协调 |
| `internal/api/` | HTTP 处理器及 goform 兼容映射 |
| `internal/auth/` | 请求签名、请求头校验及会话 |
| `internal/device/`, `internal/cellular/` | 设备与蜂窝状态、锁频、NFC、USB 及限额 |
| `internal/sms/`, `internal/smsforward/` | 短信操作及 SMTP/钉钉/HTTP 转发 |
| `internal/plugin/`, `internal/ota/` | 插件商店客户端及更新 |
| `internal/timesync/` | NTP 校准及系统时钟监测 |
| `internal/ttyd/`, `internal/webembed/` | 内嵌终端与前端 |
| `internal/service/` | 内嵌服务脚本及安装逻辑 |
| `internal/store/`, `internal/scheduler/` | 持久化存储及计划任务 |
| `web-page-main/` | 可编辑的前端源码 |
| `scripts/sync_licenses.py` | 生成并校验两份内嵌许可证页面 |
| `service.sh` | 守护进程启动、停止、重启及状态查询脚本 |
| [API 文档](API文档.md) | REST/goform 接入参考，中文 |
| [插件开发文档](插件开发文档.md) | 插件接入参考，中文 |

**前端请修改 `web-page-main/` 中的文件。** `internal/webembed/` 下的对应目录为构建副本，
同步前端时会被覆盖。

## U60Pro 专项说明

### 可选的时间校准

时间校准默认关闭。固件中的 `zte_topsw_ntp` 进程将北京时间作为 UTC 写入，
导致系统时钟偏移八小时。界面显示的本地时间可能看起来正常，但 TLS 等依赖准确时间的软件可能失败。

启用校准后，工具会停用 `zte_topsw_ntp`，将时区设为 `Asia/Shanghai`，
通过 NTP 校准 UTC（使用 IPv4，并提供 DNS/IP 回退），再将结果写入 RTC。
启动时和网络恢复后会重新同步；`guardClock` 会校正八小时跳变，不终止其他进程。
界面显示的北京时间保持一致。关闭校准后，会恢复设备默认时区 `UTC` 及授时进程。

### 工具层设置

固件并未为所有设置开放原生接口：

- 定时重启由守护进程的计划任务实现，每分钟检查一次。
- 流量限额及流量校准仅用于记录和显示，**不会断开数据连接**。

### 恢复出厂

工具会配合固件的多模块复位握手。确认恢复出厂后，会删除应用数据及插件，
保留程序和服务脚本，并在下次启动时重建配置。

## 安全须知

- 请修改默认密码 `admin`；界面内置弱口令检查。
- Web 服务监听 `0.0.0.0:2333`，请勿将其暴露到不可信网络。
- `/api/run_shell` 允许已通过鉴权的会话以 root 执行任意命令，供高级功能和浏览器插件使用。
- ttyd 默认使用端口 `1146`，其密码与登录密码联动。

## 已知限制

- 本适配版本仅面向 U60Pro/MU5250，需要 root，构建目标为 `linux/arm64`。
- ttyd 端口被占用时不会自动切换，请在开发者菜单中修改。
- 应用显示版本保持为 `0.3.0`，不同构建通过 `AppVersionCode` 区分。

## 许可证与分发

首次引入非商业许可证的提交为 `1c9c53df2649a805facbb0e1276f681e7189db3e`，
此前的 MIT 基线为 `ce07465aba0aa00df79484a6c4c21d983c48c32d`。
1.1 版适用于随该版本许可证发布的相应原创内容，不撤销此前已授予的 MIT、上游、第三方或 1.0 版许可权利。

| 范围 | 对新许可证覆盖内容的要求 |
| --- | --- |
| 允许用途 | 个人非商业使用、学习、教学、研究，以及经授权的非商业管理和测试 |
| 商业用途 | 禁止销售、收费维修/刷机、预装销售、付费管理、间接变现及企业内部业务使用 |
| 恶意用途 | 禁止未经授权控制设备、窃取数据或凭据、恶意干扰/破坏、部署恶意软件及条款列明的其他违法用途 |
| 修改与分享 | 允许免费分发，但须保留版权、许可证、第三方及修改说明；本许可证不要求公开源码 |
| 既有及第三方内容 | 继续遵循各自原有许可证，新限制不改变上游 MIT 权利 |

以上仅为摘要，**以 [LICENSE](LICENSE) 的完整英文条款为准**。
该许可证是带用途限制的源码可见许可，不属于 OSI 定义的开源许可。

请保留上游的原始署名 `Copyright (c) [2025] [Minikano]` 及
[LICENSES/UFI-TOOLS-MIT.txt](LICENSES/UFI-TOOLS-MIT.txt) 中的完整 MIT 文本。
上游署名与来源详见 [UPSTREAM.md](UPSTREAM.md)，依赖许可详见
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。归档的中文 1.0 版许可证用于记录历史条款，
当前以英文 1.1 版为准。

发布包应包含 `LICENSE`、`THIRD_PARTY_NOTICES.md`、`UPSTREAM.md` 及 `LICENSES/`。
这些文件的完整文本也会内嵌至设备端 **Licenses** 页面，可从控制台页脚进入。
修改许可证源文档后，请重新生成该页面。
许可切换历史及发布说明文本见 [LICENSE_CHANGE.md](LICENSE_CHANGE.md)。

贡献内容须遵循其适用许可证，并说明引入的第三方内容及来源；请保留上游与第三方版权及许可声明。
操作设备前，请确认授权、评估风险并备份数据。
