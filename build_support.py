"""Bundle the pinned website manual at build time; never fetch at app startup."""

import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import tarfile
import tempfile
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parent
REQUIRED = {"manual.html", "style.css", "logo.ico"}
EXTENSIONS = {".html", ".css", ".js", ".json", ".png", ".jpg", ".jpeg",
              ".svg", ".ico", ".gif", ".webp", ".woff", ".woff2", ".ttf", ".txt"}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def cached_manual_matches(destination, source):
    try:
        stamp = json.loads((destination / "_source.json").read_text(encoding="utf-8"))
        if not isinstance(stamp, dict) or not isinstance(stamp.get("files"), dict):
            return False
        if stamp["source"] != source or not REQUIRED <= stamp["files"].keys():
            return False
        actual = {p.relative_to(destination).as_posix() for p in destination.rglob("*")
                  if p.is_file() and p.name != "_source.json"}
        return actual == stamp["files"].keys() and all(
            sha256((destination / name).read_bytes()) == digest
            for name, digest in stamp["files"].items()
        )
    except (OSError, ValueError, KeyError, TypeError):
        return False


def ensure_manual(root=ROOT):
    """Use a verified bundled copy, or fetch the exact archive in manual_source.json.

    Source distributions include this copy, so rebuilding their wheels needs no
    website access. A Git checkout needs network access once per manual pin.
    """
    root = Path(root)
    source = json.loads((root / "manual_source.json").read_text(encoding="utf-8"))
    if (not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", source["repository"])
            or not re.fullmatch(r"[0-9a-f]{40}", source["commit"])
            or not re.fullmatch(r"[0-9a-f]{64}", source["archive_sha256"])):
        raise ValueError("The manual source must pin a repository, commit and SHA-256")
    destination = root / "NIDRA" / "manual"
    if cached_manual_matches(destination, source):
        return destination

    url = "https://codeload.github.com/{}/tar.gz/{}".format(
        source["repository"], source["commit"]
    )
    print("Bundling website manual at {}".format(source["commit"]))
    with urlopen(url, timeout=60) as response:
        archive = response.read()
    if sha256(archive) != source["archive_sha256"]:
        raise ValueError("Website archive checksum mismatch; the manual was not changed")

    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".manual-", dir=destination.parent) as temp:
        staged = Path(temp) / "manual"
        staged.mkdir()
        files = {}
        with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as tar:
            for member in tar.getmembers():
                path = PurePosixPath(member.name)
                if path.is_absolute() or ".." in path.parts:
                    raise ValueError("Unsafe path in website archive")
                if len(path.parts) < 3 or path.parts[1] != "docs":
                    continue
                if not member.isfile() or path.suffix.lower() not in EXTENSIONS:
                    continue
                relative = Path(*path.parts[2:])
                if relative.as_posix() == "_source.json":
                    raise ValueError("The website must not supply the build provenance file")
                data = tar.extractfile(member).read()
                target = staged / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
                files[relative.as_posix()] = sha256(data)
        if not REQUIRED <= files.keys():
            raise ValueError("Website archive is missing required manual files")
        stamp = {"source": source, "files": files}
        (staged / "_source.json").write_text(
            json.dumps(stamp, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        if destination.exists():
            shutil.rmtree(destination)
        shutil.move(str(staged), str(destination))
    return destination


if __name__ == "__main__":
    print(ensure_manual())
