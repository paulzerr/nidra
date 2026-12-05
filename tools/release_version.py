"""Set CI-only preview versions or validate the official release tag."""

import argparse
import os
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
VERSION_LINE = re.compile(r'^(version\s*=\s*")([^"]+)("\s*)$', re.MULTILINE)
RELEASE_VERSION = re.compile(r"\d+\.\d+\.\d+")


def project_version(root=ROOT):
    content = (root / "pyproject.toml").read_text(encoding="utf-8")
    matches = list(VERSION_LINE.finditer(content))
    if len(matches) != 1:
        raise ValueError("Expected exactly one project version")
    return matches[0].group(2)


def preview_version(base, run_id, attempt):
    if not RELEASE_VERSION.fullmatch(base):
        raise ValueError("The preview base version must look like 0.2.4")
    if not str(run_id).isdigit() or int(run_id) < 1:
        raise ValueError("A positive GitHub run ID is required")
    if not str(attempt).isdigit() or not 1 <= int(attempt) < 1000:
        raise ValueError("The run attempt must be between 1 and 999")
    return "{}.dev{}".format(base, int(run_id) * 1000 + int(attempt))


def set_version(version, root=ROOT):
    if not re.fullmatch(r"\d+\.\d+\.\d+(?:\.dev\d+)?", version):
        raise ValueError("Expected a release or development version")
    project_version(root)  # Reject ambiguous metadata before changing anything.
    path = root / "pyproject.toml"
    content = path.read_text(encoding="utf-8")
    path.write_text(VERSION_LINE.sub(lambda m: m.group(1) + version + m.group(3), content),
                    encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("preview", "set", "check-tag"))
    parser.add_argument("value", nargs="?")
    args = parser.parse_args()
    if args.command == "preview":
        base = os.environ.get("PREVIEW_BASE_VERSION") or project_version()
        print(preview_version(base, os.environ["GITHUB_RUN_ID"],
                              os.environ["GITHUB_RUN_ATTEMPT"]))
    elif args.command == "set":
        set_version(args.value or "")
        print("Build version:", project_version())
    elif args.value != "v" + project_version():
        raise SystemExit("Release tag must match v" + project_version())


if __name__ == "__main__":
    main()
