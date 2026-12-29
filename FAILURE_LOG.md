# Known limitations

- Android 13 emulator testing exposed a temporary input freeze. The [verification record](VERIFICATION.md) lists what was tested and what still needs a real device. Check whether text reached the Mac before repeating input.
- An existing copy with a different signing key can block installation. Preserve user data and identify the original distribution before making changes.
- The upstream Mac host may be accessible from the local network. A device restriction must be verified on the host. The Android installer cannot enforce it.
- A Korean host self-test compared two translated messages against Chinese text. A separate color check failed. The host binary is outside this release.
