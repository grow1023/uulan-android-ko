# Source and build

This is an unofficial Korean Android build of [jizizr/uulan](https://github.com/jizizr/uulan). The upstream [MIT license](https://github.com/jizizr/uulan/blob/f41f46617dfabf926418e0ddf2f4d95e7f095d9c/LICENSE) and copyright notice are included in [LICENSE](LICENSE). The upstream maintainers did not sign this APK. Other components retain their own licenses. See the pinned [Rust dependencies](https://github.com/jizizr/uulan/blob/f41f46617dfabf926418e0ddf2f4d95e7f095d9c/Cargo.lock) and [Android dependencies](https://github.com/jizizr/uulan/blob/f41f46617dfabf926418e0ddf2f4d95e7f095d9c/mobile/android/app/build.gradle.kts).

**Source base** · [f41f46617dfabf926418e0ddf2f4d95e7f095d9c](https://github.com/jizizr/uulan/commit/f41f46617dfabf926418e0ddf2f4d95e7f095d9c) · [Android changes](patches/android-ko.patch)

The patch contains 38 files in `mobile/android`, `crates/core`, `crates/mobile-ffi` and `crates/p2p`. It includes Korean text, the 60 fps preset, saved-host matching and tests. It does not include private signing files, a private host list or a macOS host build. The upstream [update check](https://github.com/jizizr/uulan/blob/f41f46617dfabf926418e0ddf2f4d95e7f095d9c/mobile/android/app/src/main/java/com/uulan/app/core/Updates.kt) still reads upstream release metadata. Use this repository's [Releases](https://github.com/grow1023/uulan-android-ko/releases) to find Korean builds.

## Recreate the source

Use Git, a JDK 21 installation, Rust stable, an Android SDK with the compile platform requested in the pinned build file (API 37.2), and a supported Android NDK. Set `ANDROID_HOME` to the SDK location. Follow the [pinned upstream CI](https://github.com/jizizr/uulan/blob/f41f46617dfabf926418e0ddf2f4d95e7f095d9c/.github/workflows/android.yml) and [NDK setup](https://github.com/jizizr/uulan/blob/f41f46617dfabf926418e0ddf2f4d95e7f095d9c/tools/build-android-ffi.sh) for the current tool requirements of that commit. Review the patch and build scripts before running them. Start in a new directory.

```sh
git clone --branch v0.2.1 --depth 1 https://github.com/grow1023/uulan-android-ko.git ko
git init upstream
git -C upstream remote add origin https://github.com/jizizr/uulan.git
git -C upstream fetch --depth 1 origin f41f46617dfabf926418e0ddf2f4d95e7f095d9c
git -C upstream checkout --detach FETCH_HEAD
git -C upstream apply --check ../ko/patches/android-ko.patch
git -C upstream apply ../ko/patches/android-ko.patch
git -C upstream diff --stat
```

Expect 38 changed files. Compare with the [verification record](VERIFICATION.md). The GitHub “Source code” archives here contain the patch and guides. Fetch the base commit as above to get the rest of uulan.

## Build a debug APK

```sh
cd upstream
rustup target add aarch64-linux-android x86_64-linux-android
./tools/build-android.sh
```

The upstream script builds the two Rust libraries, runs Android unit tests and writes `mobile/android/app/build/outputs/apk/debug/app-debug.apk`. Use a separate test device or emulator. A local debug signature differs from the release signature. Do not remove an installed app or its data to bypass a signature conflict. The private distribution key is not required for a debug build.

## Check this distribution repository

Use Bash, Git and Python 3.10+ in a Git checkout. Run `bash gates/verify_uulan-android-ko.sh .` from its root. To verify the downloaded APK separately, run `python3 gates/check_release.py . --apk /path/to/uulan-android-ko-0.2.1.apk` with the actual local path. These checks cover the release contents and guides. Test the connection on a device separately.
