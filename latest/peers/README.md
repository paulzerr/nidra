# Cross-platform comparison

10 OS/build combinations · 315 matching-case pairs · 294 across distinct OS images

Every matching case is compared across all OS/build pairs. No approved screenshot or majority reference is used. Logs preserve message order, channels, recording names, counts, warnings and errors; only paths, durations, separators and the explicitly listed NumExpr thread message are normalized. GUI/console visibility and figure output use broad region averages and content-presence checks, not trace matching. Missing captures remain unavailable, never green.

| Case | Console logs | GUI visible | Console visible | Figure present | Displayed text | Stage/probability CSVs |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| psg | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🔴 36/45 · 9 failed |
| psg-eeg | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🔴 36/45 · 9 failed |
| ez6 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 |
| ez6moe | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 |
| short | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 |
| boundary | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 |
| tail | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 | 🟢 45/45 |

Direct CSV checks require equal epoch counts, exactly equal stage labels, canonical columns, finite normalized probabilities and every probability within absolute tolerance 0.00002 (0.002 percentage points). Unavailable evidence remains grey and prevents the automatic check from passing.

Independent regression check: 70/70 scoring cases matched their frozen stage labels exactly.
