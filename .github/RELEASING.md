# Preview builds and releases

## Verify a build before releasing

Use **Actions → NIDRA Preview → Run workflow** to build review artifacts without
publishing to TestPyPI or production PyPI. The optional `base_version` input
selects a development version without changing repository metadata.

Full installed-artifact checks and cross-OS comparisons run in the private
[`paulzerr/nidra-qa`](https://github.com/paulzerr/nidra-qa) repository. Its hourly
watcher notices public branch-head changes, version tags and manual preview
requests, then builds/tests that exact commit. For immediate testing, use the
private repository's **NIDRA Private QA → Run workflow**, with `source_ref` set to
a branch, tag or exact SHA. No private-repository credential is stored here.

The [private report](https://github.com/paulzerr/nidra-qa/tree/results) includes
installed wheel/Windows extractor results, screenshots, normalized console-log
comparisons, GUI/console/figure visibility, displayed console text and direct
stage/probability CSV comparisons across OS peers. Missing evidence or a mismatch
fails QA; the diagnostic report is still published. Raw CSVs and logs stay in the
private report repository, so no artifact download is needed for review.

The watcher normally responds within an hour; GitHub can delay schedules. Multiple
pushes in an interval test the latest head per branch. It does not synchronously
block the public production tag workflow: verify the private report passed for
your candidate SHA before publishing its tag. No version bump or tag is needed
to test a candidate.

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

## Publish an official version

After the preview is verified, set `pyproject.toml` to the final version, update
the README and changelog, and commit. Push the branch, then create and push the
matching `vX.Y.Z` tag. The official workflow refuses a tag that does not match
the package version.

Only the tag workflow creates the GitHub release and publishes to production
PyPI. It uses the same builds as the preview, with the final version. After a
successful release, update the download label in the separate website repository.
Publishing or pushing the application repository does not update that label.
