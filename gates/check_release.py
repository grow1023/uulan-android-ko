"""Offline checks for the Korean Android distribution and its documentation."""
import argparse
import hashlib
import re
import struct
from pathlib import Path
from zipfile import ZipFile

BASE = "f41f46617dfabf926418e0ddf2f4d95e7f095d9c"
REPO = "https://github.com/grow1023/uulan-android-ko"
APK = "uulan-android-ko-0.2.1.apk"
URL = f"{REPO}/releases/download/v0.2.1/{APK}"
DIGEST = "e54d5d9a28d2a401dfd33efa666b2926baa6e4d5b9290d50d4912b7710fef58f"
SOURCE_DIGEST = "e2591cf897b386760ed445d400513930d22d220b6e52aeea576f2bb0fed64cf6"
GUIDES = ("README.md", "README.ko.md", "README.ja.md", "README.zh.md")


def require(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def check_apk(path):
    require(path.stat().st_size == 34593419, "Wrong APK byte count")
    require(hashlib.sha256(path.read_bytes()).hexdigest() == DIGEST, "APK checksum mismatch")
    with ZipFile(path) as archive:
        require(archive.testzip() is None, "APK contains a damaged entry")
        members = set(archive.namelist())
        require({"AndroidManifest.xml", "classes.dex"} <= members, "Invalid application package")
        for abi in ("arm64-v8a", "x86_64"):
            require(f"lib/{abi}/libuulan_mobile.so" in members, f"Missing {abi}")


def check_guide(name, text):
    for item in (URL, "AI_SETUP.md", "SETUP.md", "VERIFICATION.md", "SOURCE.md",
                 "SHA256SUMS", "assets/download-qr.png", "Tailscale", "원격 제어", "60fps", "v1.1.1", "Tailscale IPv4", "https://tailscale.com/security"):
        require(item in text, f"Missing release information in {name} ({item})")
    require(URL in text[:500], f"APK link must appear first in {name}")
    line = next(line for line in text.splitlines() if URL in line)
    require(line.strip().endswith("](" + URL + ")**") and line.count("](") == 1,
            f"Keep the APK on a separate line in {name}")
    for peer in GUIDES:
        if name != peer:
            require(f"]({peer})" in text, f"Missing locale link in {name}")
    for link in re.findall(r"\]\(([^)]+)\)", text):
        if link.endswith(".apk"):
            require(link == URL, f"Unexpected APK destination in {name}")


def check_setup(text):
    for item in (URL, "손쉬운 사용", "화면 기록", "원격 제어", "비밀번호 저장", "다른 와이파이",
                 "기기만 허용", "권한", "Tailscale", "기존 앱", "비밀번호", "초기화", "AI_SETUP.md"):
        require(item in text, f"Missing setup step ({item})")


def check_sums(text):
    require(text == f"{DIGEST}  {APK}\n", "Unexpected checksum or filename")


def check(root):
    root = root.resolve()
    read = lambda name: (root / name).read_text(encoding="utf-8")
    require(read("VERSION").strip() == "0.2.1", "Unexpected version")
    require("Copyright (c) 2026 jizizr" in read("LICENSE"), "Missing upstream attribution")
    require(BASE in read("SOURCE.md"), "Missing upstream commit")
    check_sums(read("SHA256SUMS"))
    require(DIGEST in read("VERIFICATION.md"), "Verification and checksum disagree")
    check_setup(read("SETUP.md"))
    ai = read("AI_SETUP.md")
    for phrase in ("Tailscale IPv4", "일반 LAN", "v1.1.1", REPO + "/blob/main/SETUP.md", "서명", "허용", "기기에서", "하지 마세요", "암호", "확인"):
        require(phrase in ai, f"Missing setup instruction ({phrase})")
    for name in GUIDES:
        check_guide(name, read(name))
    for doc in list(root.glob("*.md")) + list((root / ".github").glob("*.md")):
        for target in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            link = target.split("#", 1)[0]
            if link.startswith("https://"):
                if link.endswith(".apk"):
                    require(link == URL, "Unrecognized download destination")
                continue
            if link:
                dest = (doc.parent / link).resolve()
                require(dest.is_relative_to(root) and dest.is_file(), f"Broken link in {doc.name}")
    patch = (root / "patches/android-ko.patch").read_bytes()
    require(hashlib.sha256(patch).hexdigest() == SOURCE_DIGEST, "Patch changed since review")
    paths = re.findall(r"^diff --git a/(\S+) b/(\S+)$", patch.decode(), re.M)
    require(len(paths) == 38, "Wrong number of source files")
    for src, dst in paths:
        require(src == dst and ".." not in Path(src).parts, "Unexpected file move")
        require(src.startswith(("crates/core/", "crates/p2p/", "crates/mobile-ffi/", "mobile/android/"))
                and src.endswith((".kt", ".rs", ".xml", "/version.properties")), "Outside Android scope")
    for locale in ("", "ko", "ja", "zh"):
        for name, dims in {"hero": (1600, 900), "architecture": (1600, 900), "og": (1200, 630),
                           **{f"gallery-{n}": (1200, 1200) for n in (1, 2, 3)}}.items():
            picture = root / "assets" / locale / f"{name}.png"
            data = picture.read_bytes()
            require(data[:8] == b"\x89PNG\r\n\x1a\n" and struct.unpack(">II", data[16:24]) == dims,
                    f"Unexpected diagram dimensions ({locale}/{name})")
    require(hashlib.sha256((root / "assets/download-qr.png").read_bytes()).hexdigest()
            == "a524f86430c7f9d0cccd60f1d14d7171494c98c6a8510ed501c3211abefda6cb", "The tested download QR image has changed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--apk", type=Path)
    args = parser.parse_args()
    check(args.root)
    if args.apk:
        check_apk(args.apk)
        print("PASS[apk] Verified release digest, file length, ZIP entries and both ABIs")
    print("PASS[release] Verified four guides, download links, patch, attribution and assets")
