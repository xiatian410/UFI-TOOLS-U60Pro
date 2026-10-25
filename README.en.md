# UFI-TOOLS U60Pro

[简体中文](README.md) | **English**

A device-management tool for the **ZTE U60Pro (internal model MU5250) 5G mobile hotspot**.

> **Upstream:** This is an independent adaptation of **[kanoqwq/UFI-TOOLS](https://github.com/kanoqwq/UFI-TOOLS)**,
> credited to **Minikano and the upstream community**. It adapts the UFI-TOOLS web frontend and
> compatibility conventions to a Go backend for U60Pro/OpenWrt. See [Upstream origin and attribution](UPSTREAM.md)
> for inherited material, downstream changes, verified file matches, and provenance limits.
> This project is not an official upstream release and is not affiliated with or endorsed by ZTE.

> **License:** Applicable new original contributions use the
> [Noncommercial Use and Use Restrictions License 1.1](LICENSE), whose English text is authoritative.
> Noncommercial use, modification, and free sharing are permitted; commercial use, including internal
> enterprise business use, and specified malicious or unauthorized uses are prohibited.
> This is a source-available license, not an OSI open-source license. Upstream, third-party, and
> previously granted MIT rights remain unchanged. See [Third-party notices](THIRD_PARTY_NOTICES.md).

The tool runs as a root daemon on the device's **OpenWrt/zwrt** system and provides a web
console at `http://<device-IP>:2333`. It manages networking, WiFi, SMS, traffic, plugins,
and a terminal. The Go backend and vanilla JavaScript frontend are packaged into a
single binary using `go:embed`, targeting `linux/arm64` with `CGO_ENABLED=0`.

## Features

### Device status

- Model, firmware, software version, CPU, memory, storage, battery, and temperature.
- Cellular signal, 5G SA/NSA/4G mode, serving-cell information, and carrier aggregation.
- Live and daily/monthly traffic statistics, with 24-hour detailed samples and 180 days of daily history.

### Network management

- Connect/disconnect mobile data; network-mode preferences and roaming controls.
- 2.4/5 GHz WiFi SSIDs, passwords, band switches, and QR-code provisioning.
- NFC tap-to-connect provisioning and APN management.
- LTE and 5G SA/NSA band locks, plus cell locks using PCI/frequency.
- LAN, DHCP, DNS, and client MAC allow/deny lists.

### SMS

- Send, receive, delete, and mark messages read/unread, including UCS2 encoding/decoding.
- Forward messages through SMTP, DingTalk, or custom HTTP templates, with number/keyword blocklists.
- Startup and shutdown notifications.

### System and extensions

- Plugin store: proxy access to the remote store, with installation, updates, removal, and device registration.
- OTA self-updates: online checks, downloads, atomic replacement, and optional background updates.
- Web terminal: embedded ARM64 ttyd binary, using port `1146` by default.
- File browser/editor/uploader, including access to the real root filesystem.
- Download-based speed test, scheduled tasks, and hosts-file editing.
- USB debugging control, `/sdcard/ufi_tools_boot.sh` startup script, and factory-reset coordination.
- Themes, Chinese/English/Japanese/Vietnamese UI, and PWA installation/offline caching.

## Quick start

1. Copy the compiled binary and root-level `service.sh` to `/data/ufi-tools/` using ADB
   or SSH with root access, and make the binary executable:

   ```sh
   adb push ufi-tools-u60pro /data/ufi-tools/
   adb push service.sh /data/ufi-tools/
   adb shell chmod +x /data/ufi-tools/ufi-tools-u60pro
   ```

2. Start the program from the device shell:

   ```sh
   /data/ufi-tools/ufi-tools-u60pro &
   ```

   It initializes its data directory and synchronizes the adjacent `service.sh` with
   its embedded version. Subsequently use
   `sh /data/ufi-tools/service.sh {start|stop|restart|status}` to manage the daemon.
   The script checks the PID and executable path to avoid duplicate starts.

3. To start at boot, insert this before `exit 0` in `/etc/rc.local`:

   ```sh
   sh /data/ufi-tools/service.sh start
   ```

4. Open `http://<device-IP>:2333`.
5. **Change the default password `admin` immediately.** A new password must contain
   at least eight characters, including both letters and numbers.

Data is stored under `/data/ufi-tools/data/` in a SQLite database. The runtime log is
`/data/ufi-tools/ufi-tools-u60pro.log`.

## Architecture

```text
ufi-tools-u60pro (single binary, running as root)
  HTTP service :2333 + embedded frontend + embedded ttyd
  isolated mount namespace; /sdcard backed by persistent storage
  ubus / uci / sysfs <-> OpenWrt/zwrt device interfaces
  SQLite under /data/ufi-tools/data/
```

- **Process isolation:** a private mount namespace uses `pivot_root`; `/sdcard` is
  backed by `/data/ufi-tools/sdcard`. The file manager can access the real root through `/proc/1/root`.
- **Device integration:** OpenWrt interfaces and ZTE-specific operations are mapped
  to UFI-TOOLS-compatible goform fields for the frontend and compatible third-party tools.
- **Authentication:** token mode is enabled by default. Non-allowlisted `/api/*`
  requests require `kano-t`, `kano-sign`, `X-Device-Token`, and `Authorization` headers.
  See the [API documentation](API文档.md) for signing and integration details.
- **Cloud communication:** initial startup registers a UUID derived from the modem
  MSN with the configurable plugin server, defaulting to `https://ufitools.ikuns.top`,
  for plugin-store, OTA, and notification features.
- **Firmware updates:** initial startup modifies `/etc/hosts` to block ZTE's official
  firmware updates. This can be reversed from the developer menu.

## Build

Requirements: Go 1.25 or later. The target is `linux/arm64`, with no CGO dependency.
Python 3 is needed only when regenerating the license page.

From a POSIX shell:

```sh
# Regenerate the embedded notices after changing canonical license documents.
python scripts/sync_licenses.py
python scripts/sync_licenses.py --check

# Synchronize the entire frontend, including licenses.html and localized summaries.
cp -R web-page-main/. internal/webembed/web-page-main/

CGO_ENABLED=0 GOOS=linux GOARCH=arm64 go build -trimpath \
  -ldflags="-s -w -X github.com/local/ufi-tools-u60pro/internal/api.AppVersionCode=20261026" \
  -o build/ufi-tools-u60pro ./cmd/ufi-tools-u60pro
```

Choose the build code for the release being built. The output is a single ARM64
Linux executable. Include the license documents listed under **License and distribution**
in the release package as well.

Required embedded resources already included in the repository are
`internal/ttyd/ttyd.aarch64`, `internal/service/service.sh`, and
`internal/webembed/web-page-main/`. The ttyd binary's exact build provenance is not
recorded; consult the limitations in [Third-party notices](THIRD_PARTY_NOTICES.md).

### Source layout

| Path | Purpose |
| --- | --- |
| `cmd/ufi-tools-u60pro/` | Entrypoint, mount namespace, and factory-reset coordination |
| `internal/api/` | HTTP handlers and goform compatibility mapping |
| `internal/auth/` | Request signatures, headers, and sessions |
| `internal/device/`, `internal/cellular/` | Device and cellular status, band locks, NFC, USB, and limits |
| `internal/sms/`, `internal/smsforward/` | SMS operations and SMTP/DingTalk/HTTP forwarding |
| `internal/plugin/`, `internal/ota/` | Plugin-store client and updates |
| `internal/timesync/` | NTP adjustment and clock monitoring |
| `internal/ttyd/`, `internal/webembed/` | Embedded terminal and frontend |
| `internal/service/` | Embedded service script and installation |
| `internal/store/`, `internal/scheduler/` | Persistent storage and scheduled tasks |
| `web-page-main/` | Editable frontend source |
| `scripts/sync_licenses.py` | Generate and verify both embedded license-page copies |
| `service.sh` | Daemon start/stop/restart/status script |
| [API documentation](API文档.md) | REST/goform integration reference, in Chinese |
| [Plugin development documentation](插件开发文档.md) | Plugin integration reference, in Chinese |

**Edit frontend files in `web-page-main/`.** The directory under `internal/webembed/`
is a build copy and will be overwritten when the frontend is synchronized.

## U60Pro-specific behavior

### Optional clock correction

Clock correction is disabled by default. The firmware's `zte_topsw_ntp` process writes
Beijing local time as UTC, shifting the system clock by eight hours. The displayed local
time can look correct while TLS and other time-sensitive software fail.

Enabling correction disables `zte_topsw_ntp`, sets the timezone to `Asia/Shanghai`,
synchronizes UTC using NTP with IPv4 and DNS/IP fallbacks, and writes the result to the RTC.
It resynchronizes on startup and network recovery. `guardClock` corrects eight-hour jumps
without terminating other processes. The visible Beijing time remains consistent.
Disabling correction restores the device's default timezone (`UTC`) and time-sync process.

### Software-level settings

The firmware does not expose every setting through a native interface:

- Scheduled reboot is implemented by the daemon's scheduler, checked once per minute.
- Traffic limits and traffic calibration are recorded/displayed but **do not disconnect data**.

### Factory reset

The tool coordinates with the firmware's multi-module reset handshake. Once a reset is
confirmed, it removes application data and plugins while keeping the program and service
script; configuration is rebuilt on the next startup.

## Security notes

- Change `admin`; the UI includes weak-password checks.
- The web service listens on `0.0.0.0:2333`. Do not expose it to untrusted networks.
- `/api/run_shell` allows authenticated sessions to execute arbitrary commands as root
  for advanced features and browser plugins.
- ttyd uses port `1146` by default, and its password follows the login password.

## Known limitations

- This port targets only U60Pro/MU5250, requires root, and builds for `linux/arm64`.
- If the ttyd port is already in use, change it in the developer menu; there is no automatic fallback.
- The displayed application version remains `0.3.0`; builds are distinguished by `AppVersionCode`.

## License and distribution

The first noncommercial-license commit is `1c9c53df2649a805facbb0e1276f681e7189db3e`.
The prior MIT baseline is `ce07465aba0aa00df79484a6c4c21d983c48c32d`.
Version 1.1 governs applicable original material released with it; it does not revoke
previously granted MIT, upstream, third-party, or version 1.0 permissions.

| Scope | Policy for material governed by the new license |
| --- | --- |
| Permitted use | Personal noncommercial use, learning, teaching, research, and authorized noncommercial management/testing |
| Commercial use | Prohibited, including sales, paid repair/flashing, preinstalled sales, paid management, indirect monetization, and internal enterprise business use |
| Misuse | Unauthorized device control, data or credential theft, malicious interference/destruction, malware, and other specified unlawful uses are prohibited |
| Modification and sharing | Free redistribution is allowed with copyright, license, third-party, and modification notices; this license does not require publication of source |
| Existing and third-party material | Remains under its applicable original license; new restrictions do not amend upstream MIT permissions |

The complete terms in [LICENSE](LICENSE) control over this summary. This is a
source-available license with use restrictions, not an OSI open-source license.

Preserve upstream's exact `Copyright (c) [2025] [Minikano]` notice and full MIT text in
[LICENSES/UFI-TOOLS-MIT.txt](LICENSES/UFI-TOOLS-MIT.txt). See [UPSTREAM.md](UPSTREAM.md)
for attribution and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for dependency licenses.
The archived Chinese license 1.0 records earlier terms; the current English 1.1 text is authoritative.

Release packages should include `LICENSE`, `THIRD_PARTY_NOTICES.md`, `UPSTREAM.md`, and
`LICENSES/`. Their complete texts are also embedded in the device's **Licenses** page,
accessible from the console footer. Regenerate that page after changing canonical notices.
See [LICENSE_CHANGE.md](LICENSE_CHANGE.md) for the transition history and release-note text.

Contributions must follow the applicable license and identify introduced third-party
material and its source. Retain upstream and third-party copyright and license notices.
Before operating devices, verify your authorization, assess the risks, and back up data.
