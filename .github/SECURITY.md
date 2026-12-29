# Security and privacy

**Check the connection first.** [Mac v1.1.1](https://github.com/jizizr/uulan/blob/2bf8c51ed6aa507869c8d8aebbfbebdcc1753780/README.md#L85) sends passwords, screen content and input without app-level encryption. Use the [encrypted Tailscale connection](https://tailscale.com/security) on a trusted host network. Enter the Mac’s Tailscale IPv4 address manually. Do not select a nearby LAN entry. Stop if Tailscale is offline.

Install only a build you trust. Stop if the [checksum or certificate](../VERIFICATION.md) differs. Keep existing device restrictions in place. Avoid opening router ports.

Do not post addresses, passwords, device codes, logs or screenshots in a public issue. For a suspected vulnerability, use GitHub's private vulnerability reporting option if the repository offers it. If it does not, ask for a private reporting channel without disclosing technical details. For upstream code, consult [the upstream security policy](https://github.com/jizizr/uulan/security).
