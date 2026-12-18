# NIDRA tests

0.2.4.dev50274702663001 · a0f61b65 · 18 Dec 2026 10:29 UTC · [Actions run](https://github.com/paulzerr/nidra/actions/runs/50274702663)

| Platform / build | Install | PSG | EEG only | ez6 | ez6moe | Short / boundary / tail | Help |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Ubuntu 22.04 · x64 / package | [🟢](latest/screenshots/ubuntu-oldest-package) | [🟢](latest/screenshots/ubuntu-oldest-package) | [🟢](latest/screenshots/ubuntu-oldest-package) | [🟢](latest/screenshots/ubuntu-oldest-package) | [🟢](latest/screenshots/ubuntu-oldest-package) | [🟢](latest/screenshots/ubuntu-oldest-package) | [🟢](latest/screenshots/ubuntu-oldest-package) |
| Ubuntu 26.04 · x64 / package | [🟢](latest/screenshots/ubuntu-newest-package) | [🟢](latest/screenshots/ubuntu-newest-package) | [🟢](latest/screenshots/ubuntu-newest-package) | [🟢](latest/screenshots/ubuntu-newest-package) | [🟢](latest/screenshots/ubuntu-newest-package) | [🟢](latest/screenshots/ubuntu-newest-package) | [🟢](latest/screenshots/ubuntu-newest-package) |
| macOS 15 · Intel / package | [🟢](latest/screenshots/macos-oldest-package) | [🟢](latest/screenshots/macos-oldest-package) | [🟢](latest/screenshots/macos-oldest-package) | [🟢](latest/screenshots/macos-oldest-package) | [🟢](latest/screenshots/macos-oldest-package) | [🟢](latest/screenshots/macos-oldest-package) | [🟢](latest/screenshots/macos-oldest-package) |
| macOS 26 · Apple Silicon / package | [🟢](latest/screenshots/macos-newest-package) | [🟢](latest/screenshots/macos-newest-package) | [🟢](latest/screenshots/macos-newest-package) | [🟢](latest/screenshots/macos-newest-package) | [🟢](latest/screenshots/macos-newest-package) | [🟢](latest/screenshots/macos-newest-package) | [🟢](latest/screenshots/macos-newest-package) |
| Windows Server 2022 · x64 / package | [🟢](latest/screenshots/windows-server-oldest-package) | [🟢](latest/screenshots/windows-server-oldest-package) | [🟢](latest/screenshots/windows-server-oldest-package) | [🟢](latest/screenshots/windows-server-oldest-package) | [🟢](latest/screenshots/windows-server-oldest-package) | [🟢](latest/screenshots/windows-server-oldest-package) | [🟢](latest/screenshots/windows-server-oldest-package) |
| Windows Server 2022 · x64 / installer | 🔴 | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ |
| Windows Server 2025 · x64 / package | [🟢](latest/screenshots/windows-server-newest-package) | [🟢](latest/screenshots/windows-server-newest-package) | [🟢](latest/screenshots/windows-server-newest-package) | [🟢](latest/screenshots/windows-server-newest-package) | [🟢](latest/screenshots/windows-server-newest-package) | [🟢](latest/screenshots/windows-server-newest-package) | [🟢](latest/screenshots/windows-server-newest-package) |
| Windows Server 2025 · x64 / installer | 🔴 | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ |
| Windows 11 ARM64 · x64 emulation / package | [🟢](latest/screenshots/windows-11-package) | [🟢](latest/screenshots/windows-11-package) | [🟢](latest/screenshots/windows-11-package) | [🟢](latest/screenshots/windows-11-package) | [🟢](latest/screenshots/windows-11-package) | [🟢](latest/screenshots/windows-11-package) | [🟢](latest/screenshots/windows-11-package) |
| Windows 11 ARM64 · x64 emulation / installer | 🔴 | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ |

🟢 Passed · 🔴 Failed · ⚪ Not run. Click a result for its screenshot folder.

PSG checks include human labels; forehead checks use frozen v0.2.3 regression outputs. Windows 11 uses x64 emulation on ARM64. Native installer-dialog clicking is not covered.

<details><summary>Failures</summary>

- **Windows Server 2022 · x64 / installer / Install:** No test results: job failed or did not run
- **Windows Server 2025 · x64 / installer / Install:** No test results: job failed or did not run
- **Windows 11 ARM64 · x64 emulation / installer / Install:** No test results: job failed or did not run

</details>

## Cross-platform checks

🔴 Failed or incomplete

| Case | Console logs | GUI visible | Console visible | Figure present | Displayed text | Stage/probability CSVs |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| psg | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable |
| psg-eeg | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable |
| ez6 | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable |
| ez6moe | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable |
| short | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable |
| boundary | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable |
| tail | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable | ⚪ 21/45 · 24 unavailable |

[Pair details and normalized logs](latest/peers/README.md) · [Retained evidence](latest/evidence)
