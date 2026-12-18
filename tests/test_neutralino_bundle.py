import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile

import build_support


class NeutralinoBundleTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.destination = self.root / 'NIDRA/nidra_gui/neutralino/bin'
        self.binary = 'neutralino-linux_x64'
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, 'w') as archive:
            archive.writestr(self.binary, b'runtime')
        self.archive = buffer.getvalue()
        self.source = {
            'version': '6.4.0', 'archive_sha256': build_support.sha256(self.archive),
            'files': {self.binary: build_support.sha256(b'runtime')},
        }
        self.write_source()

    def write_source(self) -> None:
        (self.root / 'neutralino_source.json').write_text(json.dumps(self.source))

    def bundle(self, archive: bytes) -> Path:
        with patch.object(build_support, 'urlopen', return_value=io.BytesIO(archive)):
            return build_support.ensure_neutralino(self.root)

    def test_verified_bundle_is_reusable_offline(self) -> None:
        self.bundle(self.archive)
        with patch.object(build_support, 'urlopen', side_effect=AssertionError('offline')):
            self.assertEqual(build_support.ensure_neutralino(self.root), self.destination)
        self.assertEqual((self.destination / self.binary).read_bytes(), b'runtime')
        self.assertTrue((self.destination / self.binary).stat().st_mode & 0o111)

    def test_modified_binary_is_replaced(self) -> None:
        self.bundle(self.archive)
        (self.destination / self.binary).write_bytes(b'changed')
        self.bundle(self.archive)
        self.assertEqual((self.destination / self.binary).read_bytes(), b'runtime')

    def test_checksum_failures_preserve_previous_runtime(self) -> None:
        self.bundle(self.archive)
        self.source['files'][self.binary] = 'a' * 64
        self.write_source()
        for archive in (b'wrong archive', self.archive):
            with self.subTest(archive=archive), self.assertRaisesRegex(ValueError, 'checksum'):
                self.bundle(archive)
            self.assertEqual((self.destination / self.binary).read_bytes(), b'runtime')

    def test_unsafe_binary_path_is_rejected(self) -> None:
        self.source['files'] = {'../outside': 'a' * 64}
        self.write_source()
        with patch.object(build_support, 'urlopen') as fetch:
            with self.assertRaisesRegex(ValueError, 'pin'):
                build_support.ensure_neutralino(self.root)
            fetch.assert_not_called()


if __name__ == '__main__':
    unittest.main()
