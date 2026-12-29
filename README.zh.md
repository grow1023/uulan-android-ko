# uulan Android KO

[English](README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文**

**[下载 Android APK 0.2.1](https://github.com/grow1023/uulan-android-ko/releases/download/v0.2.1/uulan-android-ko-0.2.1.apk)** · [韩语连接指南](SETUP.md) · [交给 AI 协助设置](AI_SETUP.md)

[手机扫码](assets/download-qr.png) · [验证记录](VERIFICATION.md) · [SHA256SUMS](https://github.com/grow1023/uulan-android-ko/releases/download/v0.2.1/SHA256SUMS) · [源码与构建](SOURCE.md)

**连接前请注意** · [Mac 版 v1.1.1](https://github.com/jizizr/uulan/blob/2bf8c51ed6aa507869c8d8aebbfbebdcc1753780/README.md#L85) 不会在应用内加密密码、画面和输入。请把 Mac 放在可信的网络中，并使用 [Tailscale 加密连接](https://tailscale.com/security)。请手动输入 Mac 的 Tailscale IPv4 地址，不要选择附近的局域网设备。Tailscale 断开后请停止连接。

在 Android 手机或平板上操作 Mac 的非官方韩语版。

## 连接步骤

1. 在 64 位 Android 8 或更高版本上打开 APK。签名与上游版本不同。安装失败时，请保留现有应用和数据。
2. 在 macOS 14 或更高版本上使用可信的 [Mac 客户端](https://github.com/jizizr/uulan/releases/tag/v1.1.1)。保留已有的设备限制。让两台设备加入同一个 [Tailscale 网络](https://tailscale.com/docs/how-to/quickstart)。
3. 先确认允许哪些设备连接。使用上游 Mac 版时，局域网中的其他设备也能尝试连接。若只允许一台设备，请先在 Mac 上核实限制。无需配置端口转发。
4. 在 Mac 上开启 **本机 → 允许被控**，并授予屏幕录制和辅助功能权限。
5. 在 Android 上选择 **기기 → 외부 작업 60fps → 직접 연결 → 입력 → 원격 제어**，输入 Mac 的 Tailscale 地址和 uulan 密码，点击 **연결**。请勿把密码发送给 AI。

本项目基于 [jizizr/uulan](https://github.com/jizizr/uulan)，属于非官方发行版。应用内的更新提示查询上游项目。请从[本仓库的发布页](https://github.com/grow1023/uulan-android-ko/releases)获取韩语版更新。

![工作原理: 说明示意图，并非实际应用截图](assets/zh/architecture.png)

## 首次连接检查

在空白文档中输入一个字，断开后换个网络重新连接。 即使让 AI 协助设置，也请在设备上自行输入密码。

## 测试范围

47 项 Android 单元测试通过，已核对 APK 签名和对齐方式。 模拟器输入时出现过一次无响应。尚未验证真机表现和外网延迟。

<details>
<summary>分步图解</summary>

![uulan Android KO: 说明示意图，并非实际应用截图](assets/zh/hero.png)

![韩语菜单: 说明示意图，并非实际应用截图](assets/zh/gallery-1.png)

![Mac 的地址: 说明示意图，并非实际应用截图](assets/zh/gallery-2.png)

![60 fps 预设: 说明示意图，并非实际应用截图](assets/zh/gallery-3.png)

</details>

[MIT](LICENSE) · [Changes](CHANGELOG.md) · [Patch](patches/android-ko.patch) · [Release v0.2.1](https://github.com/grow1023/uulan-android-ko/releases/tag/v0.2.1)
