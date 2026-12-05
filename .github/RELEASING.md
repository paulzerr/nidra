# Preview builds and releases

## Verify a build before releasing

Once these workflows are on the default branch, open **Actions → NIDRA Preview →
Run workflow**. Select the branch to test. Leave `base_version` empty to use the
version in `pyproject.toml`, or enter the intended next version (for example,
`0.2.5`) without editing that file. Leave **Publish the development package to
TestPyPI** enabled to test package installation too.

The workflow assigns a unique version such as `0.2.4.dev123001` using the run ID
and retry number. It changes the version only inside the CI checkout; it does
not commit, tag, change the public website, create a GitHub release, or publish
to production PyPI.

Use **Run workflow** again or **Re-run all jobs** for a new preview version.
Re-running only failed jobs reuses the successful jobs' version and artifacts;
TestPyPI uploads skip files already published by a partially successful upload.

The preview and release workflows share the same installer and package build
workflows, including the pinned offline manual. After completion, download:

- `nidra-windows-installer`: the Windows self-extracting installer, with models
  and example data, available for 30 days.
- `nidra-python-distributions`: the wheel and source distribution, also retained
  for 30 days.

TestPyPI publication uses the existing `TEST_PYPI_API_TOKEN` repository secret.
It runs only after both builds succeed. The token must have permission to publish
the `NIDRA` project on **TestPyPI**. If it expires, replace that secret with a
TestPyPI token; never use a production PyPI token. You can turn publication off
and still download both artifacts.

To test the package, create a fresh virtual environment. Download the exact
preview wheel from TestPyPI, then install it with dependencies from normal PyPI:

```bash
python -m venv nidra-preview
# Activate nidra-preview using the command appropriate for your platform.
python -m pip download --no-deps --only-binary=:all: --index-url https://test.pypi.org/simple/ "NIDRA==0.2.4.dev123001" --dest preview-wheel
python -m pip install preview-wheel/nidra-0.2.4.dev123001-py3-none-any.whl
nidra
```

Replace the example version with the one shown in the workflow summary. Check
the GUI, a short forehead recording, an ordinary full night and **Open help &
manual** with the network disconnected. Python installations still download
model weights on first use; the manual is already bundled. Windows is the
existing standalone installer target; macOS and Linux use the Python package.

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
