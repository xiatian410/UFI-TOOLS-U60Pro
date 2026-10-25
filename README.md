# UFI-TOOLS U60Pro

> **许可说明：** 本项目新增原创内容采用[非商业使用与用途限制许可证 1.0](LICENSE)，允许非商业使用、修改与免费分享，禁止商业用途（含企业内部业务使用）及恶意滥用。属于源码可见许可，不是 OSI 定义的开源许可。上游及既有 MIT 授权继续有效，见[第三方声明](THIRD_PARTY_NOTICES.md)。

面向**中兴 U60Pro(内部型号 MU5250)5G 随身 WiFi** 的功能管理工具。

以 root 守护进程运行在设备的 OpenWrt(zwrt)系统上,对外提供网页控制台(默认 `http://<设备IP>:2333`),用来管理网络、WiFi、短信、流量、插件、终端等。后端 Go,前端原生 JS,前端经 `go:embed` 与后端打包成**同一个二进制**——部署只需推送一个可执行文件,支持交叉编译 `linux/arm64`(纯 Go,`CGO_ENABLED=0`)。

> 本项目衍生自开源项目 [UFI-TOOLS](https://github.com/kanoqwq/UFI-TOOLS)(MIT License),针对 U60Pro 一款机型做了适配与增强。与厂商无任何隶属或授权关系。

---

## 功能特性

**设备状态**
- 型号 / 固件 / 版本、CPU / 内存 / 温度、存储、电量等总览
- 蜂窝信号、制式(5G SA/NSA/4G)、小区信息、载波聚合
- 流量统计:实时速率、日 / 月流量,内置采样器保留 24 小时明细 + 180 天按日历史,支持跨日查询

**网络管理**
- 数据连接拨号 / 断开、网络模式偏好、漫游开关
- WiFi:2.4G / 5G SSID 与密码、频段开关,扫码连机(二维码 PNG)
- NFC 碰一碰配网
- APN 管理:自动 / 手动模式,增删改、启用
- 锁网:4G LTE 频段锁、5G SA / NSA 频段锁、锁小区(PCI / 频点)
- LAN / DHCP / DNS 设置,客户端 MAC 黑白名单

**短信**
- 收发、删除、已读 / 未读(UCS2 编解码)
- 短信转发:SMTP 邮件 / 钉钉 / 自定义 HTTP(占位符模板),支持号码与关键词黑名单
- 开关机状态通知

**系统与扩展**
- **插件商店**:本地代理远程商店,安装 / 更新 / 卸载,按设备注册下发
- **OTA 自更新**:程序自身在线检查、下载、原子替换升级,支持后台静默自升级
- **Web 终端**:内置 ttyd(ARM64 二进制随程序嵌入),浏览器开 shell,默认端口 1146
- **文件管理器**:浏览 / 编辑 / 上传(可查看真实根目录)
- 测速(内置下行灌包)、计划任务(定时重启等)、hosts 编辑
- USB 调试开关、开机自定义脚本(`/sdcard/ufi_tools_boot.sh`)、恢复出厂自动配合
- 主题自定义、界面国际化(简体中文 / English / 日本語 / Tiếng Việt)、PWA(可添加到主屏、离线缓存)

---

## 快速开始

1. 将编译好的 `ufi-tools-u60pro` 与仓库根目录的 `service.sh` 一起推送到设备 `/data/ufi-tools/` 并加执行权限(ADB / SSH 均可,需 root shell):

   ```bash
   adb push ufi-tools-u60pro /data/ufi-tools/
   adb push service.sh /data/ufi-tools/
   adb shell chmod +x /data/ufi-tools/ufi-tools-u60pro
   ```

2. 首次启动:在设备 shell 里直接运行二进制(程序会初始化数据目录,并自动校准更新同目录的 `service.sh` 为内嵌最新版):

   ```bash
   /data/ufi-tools/ufi-tools-u60pro &
   ```

   之后用 `sh /data/ufi-tools/service.sh {start|stop|restart|status}` 管理守护进程即可(脚本按 PID + 可执行路径精确判定,重复执行不会重复拉起)。

3. 设置开机自启:在 `/etc/rc.local` 的 `exit 0` 之前加入一行:

   ```bash
   sh /data/ufi-tools/service.sh start
   ```

4. 浏览器访问 `http://<设备IP>:2333`。
5. **默认登录密码为 `admin`,首次登录后请立即在"更改口令"中修改**(要求 ≥8 位且同时含字母和数字)。

> 程序数据存放在设备 `/data/ufi-tools/`(SQLite 单文件库),运行日志为同目录下的 `ufi-tools-u60pro.log`。

---

## 工作原理

```
┌─────────────────────────────────────────────────┐
│ ufi-tools-u60pro(单二进制,root 运行)          │
│  Go HTTP 服务(:2333) ← go:embed 前端 + ttyd   │
│  ↓ 独立 mount namespace(/sdcard 持久化绑定)  │
│  ubus / uci / sysfs ↔ OpenWrt(zwrt)系统      │
│  SQLite(/data/ufi-tools/data/)本地存储        │
└─────────────────────────────────────────────────┘
```

- **进程隔离**:启动时进入私有 mount namespace(`pivot_root`),`/sdcard` 实际绑定到 `/data/ufi-tools/sdcard` 做持久化;文件管理器可经 `/proc/1/root` 查看真实根目录。
- **设备对接**:通过 `ubus` / `uci` / sysfs 与系统交互,并把中兴私有接口归一化为与原版 UFI-TOOLS 前端兼容的 goform 字段,因此前端与第三方工具可无缝对接。
- **鉴权**:默认开启令牌模式,除白名单外每个 `/api/*` 请求需带 4 个请求头(`kano-t` 时间戳、`kano-sign` 请求签名、`X-Device-Token` 设备令牌、`Authorization` 密码哈希)。签名算法与第三方接入流程详见 [API文档.md](API文档.md)。
- **云端通信**:首次启动以 modem MSN 派生的匿名 UUID 向插件服务器(默认 `https://ufitools.ikuns.top`,可配置)注册,用于插件商店、OTA 检查更新与通知。
- **首次运行**会修改 `/etc/hosts` 屏蔽 ZTE 官方固件更新(开发者菜单中可恢复)。

---

## 构建

环境:任意平台 + Go 1.25+ 工具链,交叉编译 `linux/arm64`(纯 Go,`CGO_ENABLED=0`)。

```bash
# 0. 如修改过许可文本，先重新生成网页许可副本（需要 Python 3）
python scripts/sync_licenses.py

# 1. 先把前端同步到 go:embed 目录:web-page-main/ → internal/webembed/web-page-main/
# 2. 交叉编译(构建号注入 AppVersionCode,可用当前日期)
CGO_ENABLED=0 GOOS=linux GOARCH=arm64 go build -trimpath \
  -ldflags="-s -w -X github.com/local/ufi-tools-u60pro/internal/api.AppVersionCode=20260903" \
  -o build/ufi-tools-u60pro ./cmd/ufi-tools-u60pro
```

产物为单个 `linux/arm64` 可执行文件,按上文方式部署到设备即可。

> `internal/ttyd/ttyd.aarch64`、`internal/service/service.sh`、`internal/webembed/web-page-main/`(前端副本)为构建所需文件(经 `go:embed` 嵌入),已随仓库提供。

### 源码结构

```
cmd/ufi-tools-u60pro/   程序入口、mount namespace、恢复出厂配合
internal/
  api/                  HTTP 路由 + 全部 handlers(goform 协议合成在这里)
  auth/                 请求签名校验、四头鉴权、会话
  device/ cellular/     设备/蜂窝信息采集(锁频、NFC、USB 调试、限额等)
  sms/ smsforward/      短信收发(ubus)与转发(SMTP/钉钉/CURL)
  plugin/ ota/          插件商店客户端、自更新与静默自升级
  timesync/             NTP 校时 + 时钟守护(guardClock)
  ttyd/ webembed/       内嵌终端与前端(go:embed,构建时生成副本)
  service/              内嵌 service.sh 启停脚本(启动时自动落盘到二进制旁)
  store/ scheduler/ …   SQLite 存储、计划任务、shell、代理等
web-page-main/          前端源码(只改这里;构建时复制到 internal/webembed)
service.sh              启停脚本(start/stop/restart/status,与程序内嵌版本一致,程序每次启动会自动校准更新)
API文档.md              本地 REST/goform API 文档(第三方 App/脚本接入用)
插件开发文档.md          插件开发说明
```

> **前端只改 `web-page-main/`**;`internal/webembed/web-page-main/` 是构建时从它复制的副本,每次构建会被覆盖。

---

## U60Pro 专项说明

### 时间校准(默认关闭,opt-in)

本机固件授时进程 `zte_topsw_ntp` 把"北京本地时间当 UTC"写进系统钟,导致底层 UTC 比真实 UTC 快 8 小时——**屏幕显示的北京时间看着是对的**,但 passwall / HTTPS / TLS 等依赖真实 UTC 的功能会时间错乱。

工具默认**完全不改变设备时间行为**;需要修复的用户可在面板中手动开启"时间校准",开启后:

- 禁用 `zte_topsw_ntp`(确认其不是恢复出厂握手参与者,安全),改由本工具 NTP 校时(强制 IPv4、自带 DNS 与 IP 兜底,开机即校、断网恢复后也能重校);
- 时区设为 Asia/Shanghai(+8),**北京时间显示不变**,底层 UTC 恢复正确,校准后写回 RTC;
- `guardClock` 守护监测到 +8h 阶跃即拨回,只动时钟、不动任何进程。

关闭开关会完整还原设备默认授时(重新启用 `zte_topsw_ntp` + 时区还原 UTC)。

### 关于"软设置"

U60Pro 固件未开放部分设置通道,以下功能为工具层面的实现:

- **定时重启**:由后台任务到点执行(每分钟轮询);
- **流量限额 / 流量校准**:仅记录与展示,**不会真正断网**。

### 恢复出厂

工具会自动配合官方多模块复位握手,避免卡死;确认复位后自动清空应用数据与插件(保留程序本体与 service.sh),下次启动重建默认配置。

---

## 安全须知

- 请务必修改默认密码 `admin`;面板内置弱口令检测。
- Web 服务监听 `0.0.0.0:2333`,内置于同一局域网内可访问;`/api/run_shell` 提供已登录会话的 root 任意命令执行(供高级功能与浏览器插件使用),请勿将端口暴露到不可信网络。
- ttyd 终端默认端口 1146,口令与登录口令联动。

## 已知限制

- 仅适配中兴 U60Pro(MU5250),需要 root;目标平台 `linux/arm64`。
- ttyd 端口被占用时不会自动换端口,需在开发者菜单中修改。
- 程序版本号 `0.3.0` 固定,仅构建号(`AppVersionCode`)随构建变化。

---

## 许可证 / 致谢

自首次引入[《UFI-TOOLS-U60Pro 非商业使用与用途限制许可证 1.0》](LICENSE)的提交起，
本项目由版权持有人提供的新增原创内容与后续原创修改按该协议授权。
切换前基线为 [`ce07465aba0aa00df79484a6c4c21d983c48c32d`](https://github.com/xiatian410/UFI-TOOLS-U60Pro/tree/ce07465aba0aa00df79484a6c4c21d983c48c32d)。
该基线及此前按 MIT 发布的内容保留其 MIT 授权，新协议不追溯撤销原有权利。

| 范围 | 规则（以 LICENSE 全文为准） |
| --- | --- |
| 允许用途 | 个人非商业使用、学习、教学、研究，以及经授权的非商业设备管理和安全测试 |
| 商业用途 | 禁止软件销售、收费刷机或维修、随设备预装销售、付费远程管理、广告或会员变相收费，以及企业内部业务使用 |
| 恶意用途 | 禁止未经授权控制设备、窃取短信或凭据、破坏数据、恶意干扰网络、部署恶意程序等行为 |
| 修改与分享 | 允许免费分发修改版，须保留版权、许可证、第三方声明和修改说明；本协议不强制公开源码 |
| 第三方内容 | 继续遵循各自许可证，新限制不改变第三方或旧版 MIT 授权 |

本项目衍生自 [kanoqwq/UFI-TOOLS](https://github.com/kanoqwq/UFI-TOOLS)，感谢原作者与社区贡献。
上游 MIT 许可和 `Copyright (c) [2025] [Minikano]` 声明全文保存在
[LICENSES/UFI-TOOLS-MIT.txt](LICENSES/UFI-TOOLS-MIT.txt)。Go 依赖、前端库及 ttyd 的
适用范围和许可记录见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

项目的新许可包含用途限制，属于源码可见许可，不属于 OSI 定义的开源许可。
请在分发包中附带 `LICENSE`、`THIRD_PARTY_NOTICES.md` 和 `LICENSES/`；程序也会通过
现有 `go:embed` 内嵌完整许可页面，可从页面底部“许可证 / Licenses”查看。
更新许可文本后运行 `python scripts/sync_licenses.py`，并同步前端构建副本。

新贡献应遵守贡献内容适用的许可，并注明引入的第三方内容及其来源；
不要移除旧代码或第三方代码中的原有版权和许可声明。
本次切换的生效边界和发布说明见 [LICENSE_CHANGE.md](LICENSE_CHANGE.md)。
使用涉及刷写、插件、网络等操作，请确认授权、评估风险并备份数据。
