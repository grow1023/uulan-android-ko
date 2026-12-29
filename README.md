# uulan Android KO

**English** | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh.md)

**[한국어 APK 받기 · Download APK 0.2.1](https://github.com/grow1023/uulan-android-ko/releases/download/v0.2.1/uulan-android-ko-0.2.1.apk)** · [한국어 연결 안내](SETUP.md) · [AI에 맡기기](AI_SETUP.md)

[Check the file](VERIFICATION.md) · [SHA256SUMS](https://github.com/grow1023/uulan-android-ko/releases/download/v0.2.1/SHA256SUMS) · [Scan from a phone](assets/download-qr.png) · [Source and build](SOURCE.md)

**Check the connection first.** [Mac v1.1.1](https://github.com/jizizr/uulan/blob/2bf8c51ed6aa507869c8d8aebbfbebdcc1753780/README.md#L85) sends passwords, screen content and input without app-level encryption. Use the [encrypted Tailscale connection](https://tailscale.com/security) on a trusted host network. Enter the Mac’s Tailscale IPv4 address manually. Do not select a nearby LAN entry. Stop if Tailscale is offline.

Control your Mac from an Android phone or tablet with this unofficial Korean client.

## Connect from your phone

1. Install the Korean APK on 64-bit Android 8+. It shares the upstream package ID but uses a different signing key. Preserve your existing app and data if installation fails.
2. Use a trusted [Mac host](https://github.com/jizizr/uulan/releases/tag/v1.1.1) on macOS 14+. Choose arm64 for Apple silicon or x64 for Intel. Keep any existing device restrictions. Join the same [Tailscale network](https://tailscale.com/docs/how-to/quickstart) on both devices.
3. Check who may connect **before** enabling **本机 → 允许被控** on the Mac. A stock host can accept connection attempts over the local network. A single-device policy needs enforcement on the Mac. Leave port forwarding and web access off.
4. Grant screen recording and accessibility to uulan on the Mac. On Android select **기기 → 외부 작업 60fps → 직접 연결 → 입력 → 원격 제어**. Enter the Mac’s Tailscale IPv4 address and its uulan password locally. Tap **연결**.
5. Check typing in a blank document before trying another network. The [AI guide](AI_SETUP.md) includes an English prompt. Never put credentials in a chat.

This is an independent distribution based on [jizizr/uulan](https://github.com/jizizr/uulan). Get Korean updates here. The in-app checker reads upstream releases.

![How it works: Explanatory diagram, not an application screenshot](assets/architecture.png)

## First connection

Type in a blank document. Disconnect and try again from a different network. Use the AI guide for setup. Enter the password only on your device.

## Tests and limits

47 Android unit tests passed. The APK signature and package alignment were checked. One emulator input freeze was observed. Physical devices and off-site latency remain untested.

<details>
<summary>Korean UI guide cards</summary>

![uulan Android KO: Explanatory diagram, not an application screenshot](assets/hero.png)

![Korean controls: Explanatory diagram, not an application screenshot](assets/gallery-1.png)

![Your Mac address: Explanatory diagram, not an application screenshot](assets/gallery-2.png)

![60 fps preset: Explanatory diagram, not an application screenshot](assets/gallery-3.png)

</details>

[MIT](LICENSE) · [Changes](CHANGELOG.md) · [Patch](patches/android-ko.patch) · [Release v0.2.1](https://github.com/grow1023/uulan-android-ko/releases/tag/v0.2.1)
