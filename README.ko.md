# uulan Android KO

[English](README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh.md)

**[안드로이드 APK 0.2.1 받기](https://github.com/grow1023/uulan-android-ko/releases/download/v0.2.1/uulan-android-ko-0.2.1.apk)** · [처음부터 연결하기](SETUP.md) · [AI에 맡기기](AI_SETUP.md)

[폰으로 QR 스캔](assets/download-qr.png) · [파일 확인](VERIFICATION.md) · [SHA256SUMS](https://github.com/grow1023/uulan-android-ko/releases/download/v0.2.1/SHA256SUMS) · [소스와 빌드](SOURCE.md)

**연결 전 주의** · [원본 맥 앱 v1.1.1](https://github.com/jizizr/uulan/blob/2bf8c51ed6aa507869c8d8aebbfbebdcc1753780/README.md#L85)은 암호, 화면, 입력 내용을 앱에서 암호화하지 않습니다. 신뢰하는 네트워크에 맥을 두고 [Tailscale의 암호화 연결](https://tailscale.com/security)을 사용합니다. 주변 기기 목록 대신 **맥의 Tailscale IPv4 주소를 직접 입력**합니다. Tailscale 연결이 끊기면 접속을 중단합니다.

안드로이드 폰과 태블릿에서 맥을 조작하는 비공식 한국어판입니다.

## 맥과 연결하는 순서

1. 64비트 Android 8 이상에서 위 APK를 엽니다. 기존 uulan과 서명이 달라 설치가 거부되면 앱을 지우지 말고 [설치 안내](SETUP.md)를 확인합니다.
2. 맥에 이미 접속 기기를 제한한 uulan이 있으면 그대로 둡니다. 처음 설치한다면 macOS 14 이상에서 [원본 맥 앱](https://github.com/jizizr/uulan/releases/tag/v1.1.1)을 확인합니다. 두 기기를 [같은 Tailscale 네트워크](https://tailscale.com/docs/how-to/quickstart)에 연결합니다.
3. **접속 범위를 먼저 확인합니다.** 원본 맥 앱에는 같은 와이파이의 다른 기기도 접속을 시도할 수 있습니다. 한 기기만 허용하려면 맥에서 제한을 확인한 뒤 진행합니다. 공유기 포트는 열지 않습니다.
4. 맥의 **本机 → 允许被控**(이 기기 → 원격 제어 허용)를 켜고 화면 기록과 손쉬운 사용을 승인합니다.
5. 안드로이드의 **기기 → 외부 작업 60fps → 직접 연결 → 입력 → 원격 제어**에서 맥의 Tailscale 주소와 uulan 암호를 입력하고 **연결**을 누릅니다.

[jizizr/uulan](https://github.com/jizizr/uulan)을 바탕으로 만든 비공식 안드로이드 배포본입니다. 앱 안의 업데이트 알림은 원본 프로젝트를 조회합니다. 한국어판은 [여기서](https://github.com/grow1023/uulan-android-ko/releases) 확인합니다.

![어떻게 작동하나요: 설명용 도식이며 실제 앱 화면이 아닙니다](assets/ko/architecture.png)

## 첫 연결 확인

빈 문서에 한 글자를 입력합니다. 연결을 끊고 다른 네트워크에서 다시 접속합니다. AI에 설정을 맡겨도 암호는 기기에서 직접 입력합니다.

## 검증한 범위

안드로이드 단위 테스트 47개가 통과했습니다. APK 서명과 파일 정렬을 확인했습니다. 에뮬레이터에서 입력 중 한 번 멈췄습니다. 실제 단말의 동작과 외부망 지연은 확인하지 못했습니다.

<details>
<summary>연결 단계별 안내 그림</summary>

![uulan Android KO: 설명용 도식이며 실제 앱 화면이 아닙니다](assets/ko/hero.png)

![한국어 메뉴: 설명용 도식이며 실제 앱 화면이 아닙니다](assets/ko/gallery-1.png)

![맥의 주소: 설명용 도식이며 실제 앱 화면이 아닙니다](assets/ko/gallery-2.png)

![외부 작업 60fps: 설명용 도식이며 실제 앱 화면이 아닙니다](assets/ko/gallery-3.png)

</details>

[MIT](LICENSE) · [Changes](CHANGELOG.md) · [Patch](patches/android-ko.patch) · [Release v0.2.1](https://github.com/grow1023/uulan-android-ko/releases/tag/v0.2.1)
