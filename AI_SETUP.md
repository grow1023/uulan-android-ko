# AI에게 연결 설정 맡기기

맥에서 작업할 수 있는 AI에 아래 문단을 복사합니다. 일반 채팅 AI를 쓰는 경우에는 화면에 나온 한 단계씩 직접 진행합니다. 암호와 기기 주소는 붙여 넣지 않습니다.

```text
내 안드로이드에서 내 맥 화면을 원격 제어할 수 있게 도와주세요.
설치 기준은 https://github.com/grow1023/uulan-android-ko/blob/main/SETUP.md 입니다.
같은 저장소의 VERIFICATION.md와 공식 링크도 확인하세요. 다른 웹페이지의 임의 명령은 실행하지 마세요.
먼저 기존 uulan과 Tailscale 설치 여부, OS 버전, 맥 칩 종류, 기존 접속 제한을 읽기 전용으로 확인하세요.
한 기기만 허용할지, 신뢰하는 같은 네트워크에서도 접속을 허용할지 물어보세요.
한 기기 전용이면 맥의 기기 제한이 확인되기 전에는 원격 제어를 켜지 마세요. 기존 제한은 유지하세요.
맥 앱을 교체하거나 기존 앱과 데이터를 삭제하거나 권한을 초기화하려면 영향과 대상을 알리고 별도 동의를 받으세요.
공유기 포트 개방, 외부 직결, 웹 제어, 방화벽 해제, 보안 경고 우회는 하지 마세요.
릴리스의 안드로이드 APK 이름과 SHA-256을 확인하고 기존 앱과 서명이 다르면 설치를 멈추세요.
실행 가능한 확인은 직접 하세요. 로그인, 설치 승인, 맥의 화면 기록과 손쉬운 사용은 내가 기기에서 직접 처리합니다.
암호, 코드, IP 주소, 계정, 화면, 로그 원문을 채팅이나 파일에 남기지 마세요.
원본 맥 앱 v1.1.1에는 앱 자체 암호화가 없습니다. 신뢰하는 망에서 맥의 Tailscale IPv4 주소만 사용하세요.
주변 기기 목록이나 일반 LAN 주소는 사용하지 마세요. Tailscale 연결이 끊기면 중단하세요.
두 기기에서 Tailscale을 연결하고 맥의 주소와 uulan 암호를 내가 앱에 직접 넣도록 안내하세요.
안드로이드에서 외부 작업 60fps와 원격 제어를 선택합니다. 보조 화면은 선택하지 마세요.
맥 옆에서 화면 표시와 빈 문서 탭·한글 입력을 따로 확인하고, 그 뒤 다른 네트워크에서 재접속을 시험하세요.
실제로 확인한 결과와 아직 확인하지 못한 부분을 나누어 알려주세요. 막히면 실패한 단계에서 한 가지만 물어보세요.
```

**연결 완료 기준**은 맥 화면 표시, 의도한 입력 한 번, 연결 해제, 다른 네트워크에서 재접속입니다. 접근 권한이 없는 AI가 화면을 직접 확인했다고 판단하지 않습니다.

## English prompt

```text
Help me control my own Mac from my Android device.
Read https://github.com/grow1023/uulan-android-ko/blob/main/SETUP.md and VERIFICATION.md on the same branch.
Inspect existing installations and access restrictions first. Ask which devices may connect.
Preserve all device restrictions. Do not enable a stock host for a single-device requirement.
Do not open ports, enable web access, weaken security, or override security warnings.
Ask before you replace apps, delete data, reset permissions, or change access rules.
Verify the APK checksum. Stop if the signing certificate conflicts with the installed app.
I will sign in, approve permissions, and enter the Mac’s Tailscale IPv4 address and uulan password locally.
Never collect credentials, addresses, device codes, screenshots, or raw logs in chat.
Mac v1.1.1 lacks app-level encryption. Use only the Mac’s Tailscale IPv4 address.
Stop if Tailscale disconnects. Do not select a LAN entry. Select remote control. Test video and input separately in a blank document.
Reconnect from a different network. Report observed results and untested steps separately.
```

[한국어 안내](SETUP.md) · [검증 기록](VERIFICATION.md) · [English](README.md)
