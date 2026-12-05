import io
import json
from pathlib import Path
import tarfile
import tempfile
import unittest
from unittest.mock import patch

import build_support


class ManualBundleTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.destination = self.root / "NIDRA" / "manual"

    def archive(self, files=None):
        files = files or {"manual.html": b"<h1>Website manual</h1>",
                          "style.css": b"body {}", "logo.ico": b"icon",
                          "download-stats.json": b"{}"}
        buffer = io.BytesIO()
        with tarfile.open(fileobj=buffer, mode="w:gz") as tar:
            for name, data in files.items():
                info = tarfile.TarInfo("website/docs/" + name)
                info.size = len(data)
                tar.addfile(info, io.BytesIO(data))
        data = buffer.getvalue()
        source = {"repository": "paulzerr/nidra-website", "commit": "a" * 40,
                  "archive_sha256": build_support.sha256(data)}
        (self.root / "manual_source.json").write_text(json.dumps(source))
        return data

    def bundle(self, data):
        with patch.object(build_support, "urlopen", return_value=io.BytesIO(data)):
            return build_support.ensure_manual(self.root)

    def test_pinned_copy_is_reusable_without_network(self):
        self.bundle(self.archive())
        with patch.object(build_support, "urlopen", side_effect=AssertionError("offline")):
            self.assertEqual(build_support.ensure_manual(self.root), self.destination)
        self.assertEqual((self.destination / "manual.html").read_bytes(),
                         b"<h1>Website manual</h1>")
        self.assertTrue((self.destination / "download-stats.json").is_file())

    def test_changed_files_are_replaced_with_the_verified_source(self):
        data = self.archive()
        self.bundle(data)
        (self.destination / "manual.html").write_text("modified locally")
        (self.destination / "stale.txt").write_text("obsolete")
        self.bundle(data)
        self.assertFalse((self.destination / "stale.txt").exists())
        self.assertEqual((self.destination / "manual.html").read_bytes(),
                         b"<h1>Website manual</h1>")

    def test_checksum_failure_preserves_the_previous_copy(self):
        self.bundle(self.archive())
        before = (self.destination / "manual.html").read_bytes()
        source_path = self.root / "manual_source.json"
        source = json.loads(source_path.read_text())
        source["commit"] = "b" * 40
        source_path.write_text(json.dumps(source))
        with self.assertRaisesRegex(ValueError, "checksum"):
            self.bundle(b"unexpected archive")
        self.assertEqual((self.destination / "manual.html").read_bytes(), before)

    def test_incomplete_or_unsafe_archive_is_not_installed(self):
        for files in ({"manual.html": b"incomplete"}, {"../outside.txt": b"unsafe"}):
            with self.subTest(files=files), self.assertRaises(ValueError):
                self.bundle(self.archive(files))
            self.assertFalse(self.destination.exists())


if __name__ == "__main__":
    unittest.main()
