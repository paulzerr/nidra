# Preview builds and releases

## Verify a build before releasing

Use **Actions → NIDRA Preview → Run workflow** to build review artifacts without
publishing to TestPyPI or production PyPI. The optional `base_version` input
selects a development version without changing repository metadata.

Branch pushes and manual previews run the full seven-platform matrix immediately,
using the commit-pinned public `paulzerr/nidra-qa` reusable workflow and the wheel
and installer built by this same run. No TestPyPI upload is performed. View the
[report and screenshots](https://github.com/paulzerr/nidra/tree/qa-results) without
downloading artifacts. The initial copy is the historical successful run; a new
run publishes its own exact source SHA and results.

The report includes installed wheel/Windows extractor results, normalized console
logs, GUI/console/figure presence, displayed console text and direct stage and
probability CSV comparisons across OS peers. Missing evidence or a mismatch fails
QA, while the diagnostic report is still published. Logs, CSVs and screenshots
are public. A source push does not bump the version or publish a release.

Version tags run the same QA on the final-version artifacts. GitHub release and
production PyPI publication wait for QA to pass. Update the QA commit pins in both
`preview.yml` and `build.yml` when adopting a new QA infrastructure revision.
There is no hourly watcher or stored cross-repository credential.

## Maintain the manual

Edit the manual and website only in
[`paulzerr/nidra-website`](https://github.com/paulzerr/nidra-website). This repository
contains no separately maintained copy of those pages.

`manual_source.json` records the website repository, full commit SHA and SHA-256
of its codeload archive:

```text
https://codeload.github.com/paulzerr/nidra-website/tar.gz/COMMIT_SHA
```

To include a newer manual, update both the commit and archive checksum, then
run `python build_support.py`. The generated `NIDRA/manual/` directory is ignored
by Git. Do not edit it: builds verify its contents against the pinned source.

`python -m build` fetches the pinned copy when needed and includes it in both the
source distribution and wheel. A wheel built from that source distribution can
reuse the included manual without network access. The Windows workflow prepares
the same copy before PyInstaller. Help serves these local files; it never fetches
the website at runtime. Developers running directly from a Git checkout should
run `python build_support.py` once before opening Help.

## Bundle the desktop runtime

The same build helper bundles Neutralino from `neutralino_source.json`, verifying
the release archive and each binary against pinned SHA-256 checksums. The source
distribution and wheel include Linux x64/ARM64/ARMv7, macOS Intel/Apple Silicon
and Windows x64 binaries, the config, client library and third-party license.
Building a wheel from the source distribution reuses these files offline.
PyInstaller includes the same runtime directory in the Windows installer.

To update Neutralino, update the version and checksums in `neutralino_source.json`
and `cli.binaryVersion` in `neutralino.config.json`, refresh its `LICENSE.txt`,
then run `python build_support.py`. Verify a real desktop launch, native file and
folder dialogs, Help, page reload and window-close shutdown on each supported OS.
The runtime is never downloaded at application startup.

## Publish an official version

After the preview is verified, set `pyproject.toml` to the final version, update
the README and changelog, and commit. Push the branch, then create and push the
matching `vX.Y.Z` tag. The official workflow refuses a tag that does not match
the package version.

Only the tag workflow creates the GitHub release and publishes to production
PyPI. It uses the same builds as the preview, with the final version. After a
successful release, update the download label in the separate website repository.
Publishing or pushing the application repository does not update that label.

## Resume an upload after PyPI maintenance

If the release's only failed job is the PyPI publisher, run **Resume PyPI
publication after maintenance**, entering that release's run ID. It waits up to
5.5 hours for PyPI's official status to reopen uploads, saves the original run/job
state and exact retry request, and retries only the publisher using its original
QA-verified artifacts. It does not rebuild, rerun QA, recreate the GitHub release
or change the version/tag. A longer outage leaves the helper failed for explicit
review; it has no recurring schedule.
