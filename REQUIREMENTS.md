# Release checks

| id | requirement | gate |
|---|---|---|
| R1 | All four guides link to the same APK, setup, AI instructions, source and checksum. | release_gate.sh |
| R2 | Reject truncated downloads, changed digests, missing setup steps and broken download URLs. | error_path_gate.sh |
| R3 | Check required files and localized diagrams. | count_gate.sh |
| R4 | Scan tracked and non-ignored files for credential patterns. | secrets_gate.sh |
| R5 | Match each requirement to an executable check. | req_coverage_gate.sh |
| R6 | Limit the source patch to the four Android dependency paths and check the upstream attribution. | release_gate.sh |
