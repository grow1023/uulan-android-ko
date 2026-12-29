# uulan Android KO 0.2.1 검증 기록

[APK 다운로드](https://github.com/grow1023/uulan-android-ko/releases/download/v0.2.1/uulan-android-ko-0.2.1.apk) · [설치 안내](SETUP.md) · [소스와 빌드](SOURCE.md)

이 파일은 [jizizr/uulan](https://github.com/jizizr/uulan)을 한국어로 수정한 비공식 안드로이드 배포본입니다. 원본 개발자의 배포 키로 서명하지 않았습니다.

| 확인 대상 | 값 |
| --- | --- |
| APK | `uulan-android-ko-0.2.1.apk` |
| 파일 크기 | 34,593,419바이트 |
| 앱 ID | `io.github.jizizr.uulan` |
| 버전 | 0.2.1, 빌드 201 |
| 지원 기기 | Android 8.0 이상, `arm64-v8a` 또는 `x86_64` |
| APK SHA-256 | `e54d5d9a28d2a401dfd33efa666b2926baa6e4d5b9290d50d4912b7710fef58f` |
| 서명 인증서 SHA-256 | `15b3c37e2c0e1965a62994d13d01d8982c3ca72907d8786f92ad1e04fc9f924d` |

### 다운로드한 파일 확인

맥에 APK와 [SHA256SUMS](https://github.com/grow1023/uulan-android-ko/releases/download/v0.2.1/SHA256SUMS)를 같은 폴더에 저장한 뒤 해당 폴더에서 실행합니다.

```sh
shasum -a 256 -c SHA256SUMS
```

파일 이름 뒤에 `OK`가 나와야 합니다. Android SDK의 [apksigner](https://developer.android.com/tools/apksigner)가 있다면 다음으로 서명 유효성과 인증서 지문도 확인합니다.

```sh
apksigner verify --verbose --print-certs uulan-android-ko-0.2.1.apk
```

확인에 실패하거나 위 값과 다르면 설치를 중단합니다. 파일 해시는 같은 파일인지 확인하는 값입니다. 설치할 배포자를 신뢰할지는 별도로 판단해야 합니다. [Android 앱 서명 안내](https://developer.android.com/studio/publish/app-signing)

### 확인한 범위

- Android 단위 테스트 47개가 통과했습니다. APK v2 서명, 16KB 정렬과 두 64비트용 라이브러리를 확인했습니다. 로컬 한국어판 0.2.0과 서명 인증서가 같고 요청 권한 목록도 같습니다.
- Android 13 ARM64 에뮬레이터에서 이전 한국어판에서 업데이트한 뒤 앱 실행, **외부 작업 60fps** 선택과 빈 직접 연결 입력란을 확인했습니다.
- 에뮬레이터에서 입력 도중 앱 응답 없음이 한 번 발생했습니다. 실제 폰과 태블릿의 장시간 입력, 한글 조합, 외부망 속도와 잠자기 복귀는 검증하지 못했습니다.
- [소스 변경분](patches/android-ko.patch)을 기준 커밋에 적용한 뒤 대상 38개 파일이 작업본과 일치함을 확인했습니다. 독립 빌드의 바이너리 일치는 확인하지 않았습니다.

### 맥에 관한 한계

별도 한국어 맥 개발판의 자체 전송 검사 62개 중 59개가 통과했습니다. 종료 안내 2건은 한국어로 도착한 문구를 중국어와 비교해 실패했습니다. H.264 4:4:4 부분 업데이트의 색상 검사 1건도 실패했습니다. **외부 작업 60fps**는 4:4:4를 끕니다. 맥 자체 검사는 이 APK와 실제 단말의 연결 시험을 대신할 수 없습니다. 이 저장소는 맥 실행 파일과 개인용 기기 제한 설정을 배포하지 않습니다.
