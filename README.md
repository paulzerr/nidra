# NIDRA tests

0.2.4.dev47852722570001 · 7386b9a3 · 07 Dec 2026 15:35 UTC · [Actions run](https://github.com/paulzerr/nidra/actions/runs/47852722570)

| Platform / build | Install | PSG | EEG only | ez6 | ez6moe | Short / boundary / tail | Help |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Ubuntu 22.04 · x64 / package | [🟢](latest/screenshots/ubuntu-oldest-package) | [🟢](latest/screenshots/ubuntu-oldest-package) | [🟢](latest/screenshots/ubuntu-oldest-package) | [🟢](latest/screenshots/ubuntu-oldest-package) | [🟢](latest/screenshots/ubuntu-oldest-package) | [🟢](latest/screenshots/ubuntu-oldest-package) | [🟢](latest/screenshots/ubuntu-oldest-package) |
| Ubuntu 26.04 · x64 / package | [🟢](latest/screenshots/ubuntu-newest-package) | [🟢](latest/screenshots/ubuntu-newest-package) | [🟢](latest/screenshots/ubuntu-newest-package) | [🟢](latest/screenshots/ubuntu-newest-package) | [🟢](latest/screenshots/ubuntu-newest-package) | [🟢](latest/screenshots/ubuntu-newest-package) | [🟢](latest/screenshots/ubuntu-newest-package) |
| macOS 15 · Intel / package | [🟢](latest/screenshots/macos-oldest-package) | [🟢](latest/screenshots/macos-oldest-package) | [🟢](latest/screenshots/macos-oldest-package) | [🟢](latest/screenshots/macos-oldest-package) | [🟢](latest/screenshots/macos-oldest-package) | [🟢](latest/screenshots/macos-oldest-package) | [🟢](latest/screenshots/macos-oldest-package) |
| macOS 26 · Apple Silicon / package | [🟢](latest/screenshots/macos-newest-package) | [🟢](latest/screenshots/macos-newest-package) | [🟢](latest/screenshots/macos-newest-package) | [🟢](latest/screenshots/macos-newest-package) | [🟢](latest/screenshots/macos-newest-package) | [🟢](latest/screenshots/macos-newest-package) | [🟢](latest/screenshots/macos-newest-package) |
| Windows Server 2022 · x64 / package | [🟢](latest/screenshots/windows-server-oldest-package) | [🟢](latest/screenshots/windows-server-oldest-package) | [🟢](latest/screenshots/windows-server-oldest-package) | [🟢](latest/screenshots/windows-server-oldest-package) | [🟢](latest/screenshots/windows-server-oldest-package) | [🟢](latest/screenshots/windows-server-oldest-package) | [🟢](latest/screenshots/windows-server-oldest-package) |
| Windows Server 2022 · x64 / installer | [🟢](latest/screenshots/windows-server-oldest-installer) | [🟢](latest/screenshots/windows-server-oldest-installer) | [🟢](latest/screenshots/windows-server-oldest-installer) | [🟢](latest/screenshots/windows-server-oldest-installer) | [🟢](latest/screenshots/windows-server-oldest-installer) | [🟢](latest/screenshots/windows-server-oldest-installer) | [🟢](latest/screenshots/windows-server-oldest-installer) |
| Windows Server 2025 · x64 / package | [🟢](latest/screenshots/windows-server-newest-package) | [🟢](latest/screenshots/windows-server-newest-package) | [🟢](latest/screenshots/windows-server-newest-package) | [🟢](latest/screenshots/windows-server-newest-package) | [🟢](latest/screenshots/windows-server-newest-package) | [🟢](latest/screenshots/windows-server-newest-package) | [🟢](latest/screenshots/windows-server-newest-package) |
| Windows Server 2025 · x64 / installer | [🟢](latest/screenshots/windows-server-newest-installer) | [🟢](latest/screenshots/windows-server-newest-installer) | [🟢](latest/screenshots/windows-server-newest-installer) | [🟢](latest/screenshots/windows-server-newest-installer) | [🟢](latest/screenshots/windows-server-newest-installer) | [🟢](latest/screenshots/windows-server-newest-installer) | [🟢](latest/screenshots/windows-server-newest-installer) |
| Windows 11 ARM64 · x64 emulation / package | [🟢](latest/screenshots/windows-11-package) | [🟢](latest/screenshots/windows-11-package) | [🟢](latest/screenshots/windows-11-package) | [🟢](latest/screenshots/windows-11-package) | [🟢](latest/screenshots/windows-11-package) | [🟢](latest/screenshots/windows-11-package) | [🟢](latest/screenshots/windows-11-package) |
| Windows 11 ARM64 · x64 emulation / installer | [🟢](latest/screenshots/windows-11-installer) | [🟢](latest/screenshots/windows-11-installer) | [🟢](latest/screenshots/windows-11-installer) | [🟢](latest/screenshots/windows-11-installer) | [🟢](latest/screenshots/windows-11-installer) | [🟢](latest/screenshots/windows-11-installer) | [🟢](latest/screenshots/windows-11-installer) |

🟢 Passed · 🔴 Failed · ⚪ Not run. Click a result for its screenshot folder.

PSG checks include human labels; forehead checks use frozen v0.2.3 regression outputs. Windows 11 uses x64 emulation on ARM64. Native installer-dialog clicking is not covered.

## Cross-platform checks

🔴 Failed or incomplete

| Case | Console logs | GUI visible | Console visible | Figure present | Displayed text | Stage/probability CSVs |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| psg | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🔴 36/45 · 9 failed |
| psg-eeg | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🔴 36/45 · 9 failed |
| ez6 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 |
| ez6moe | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 |
| short | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 |
| boundary | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 |
| tail | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 |

[Pair details and normalized logs](latest/peers/README.md) · [Retained evidence](latest/evidence)
