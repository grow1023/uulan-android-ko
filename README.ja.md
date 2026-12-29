# uulan Android KO

[English](README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh.md)

**[Android APK 0.2.1 を入手](https://github.com/grow1023/uulan-android-ko/releases/download/v0.2.1/uulan-android-ko-0.2.1.apk)** · [接続ガイド（韓国語）](SETUP.md) · [AI に依頼](AI_SETUP.md)

[QR コード](assets/download-qr.png) · [検証記録](VERIFICATION.md) · [SHA256SUMS](https://github.com/grow1023/uulan-android-ko/releases/download/v0.2.1/SHA256SUMS) · [ソースとビルド](SOURCE.md)

**接続前の注意** · [Mac 版 v1.1.1](https://github.com/jizizr/uulan/blob/2bf8c51ed6aa507869c8d8aebbfbebdcc1753780/README.md#L85) はパスワード、画面、入力をアプリ内で暗号化しません。Mac は信頼できるネットワークで使用し、[Tailscale の暗号化通信](https://tailscale.com/security)を利用します。近くの端末を選ばず、Mac の Tailscale IPv4 アドレスを直接入力します。切断時は接続を中止します。

Android スマホやタブレットから Mac を操作する非公式の韓国語版です。

## 接続手順

1. 64 ビットの Android 8 以降で APK を開きます。公式版とは署名が違います。インストールできない場合は既存のアプリを削除せず、保存データを確認します。
2. macOS 14 以降の [Mac 版](https://github.com/jizizr/uulan/releases/tag/v1.1.1)を使います。既存の端末制限は維持します。両方の端末を同じ [Tailscale ネットワーク](https://tailscale.com/docs/how-to/quickstart)に接続します。
3. 接続を許可する範囲を確認します。標準の Mac 版には同じ LAN からも接続を試せます。特定の端末だけに絞る場合は Mac 側で制限を確認します。ポート転送は不要です。
4. Mac の **本机 → 允许被控** を有効にし、画面収録とアクセシビリティを許可します。
5. Android の **기기 → 외부 작업 60fps → 직접 연결 → 입력 → 원격 제어** で Mac の Tailscale アドレスと uulan のパスワードを入力し、**연결** を押します。パスワードは AI に送信しません。

[jizizr/uulan](https://github.com/jizizr/uulan) を基にした非公式版です。アプリ内の更新通知は配布元を参照します。韓国語版は[このリリース一覧](https://github.com/grow1023/uulan-android-ko/releases)で確認します。

![仕組み: 説明用の図であり、実際のアプリ画面ではありません](assets/ja/architecture.png)

## 初回接続の確認

空の書類に文字を入力します。切断後、別の回線から再接続します。 AI に設定を依頼する場合も、パスワードは端末で直接入力します。

## 検証した範囲

Android の単体テスト 47 件が成功しました。APK 署名とアライメントも確認しました。 エミュレーターで入力中に一度フリーズしました。実機と外部回線での遅延は未確認です。

<details>
<summary>接続手順の図解</summary>

![uulan Android KO: 説明用の図であり、実際のアプリ画面ではありません](assets/ja/hero.png)

![韓国語のメニュー: 説明用の図であり、実際のアプリ画面ではありません](assets/ja/gallery-1.png)

![Mac の接続先: 説明用の図であり、実際のアプリ画面ではありません](assets/ja/gallery-2.png)

![60 fps 設定: 説明用の図であり、実際のアプリ画面ではありません](assets/ja/gallery-3.png)

</details>

[MIT](LICENSE) · [Changes](CHANGELOG.md) · [Patch](patches/android-ko.patch) · [Release v0.2.1](https://github.com/grow1023/uulan-android-ko/releases/tag/v0.2.1)
