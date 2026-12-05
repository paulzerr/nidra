from pathlib import Path
import tempfile
import unittest

from tools.release_version import preview_version, project_version, set_version


class ReleaseVersionTests(unittest.TestCase):
    def test_preview_versions_are_distinct_and_ordered_on_retries(self):
        self.assertEqual(preview_version("0.2.4", "123", "1"), "0.2.4.dev123001")
        self.assertEqual(preview_version("0.2.4", "123", "2"), "0.2.4.dev123002")
        self.assertEqual(preview_version("0.2.5", "124", "1"), "0.2.5.dev124001")

    def test_invalid_version_or_run_is_rejected(self):
        for args in (("0.2.4.dev1", "1", "1"), ("0.2.4", "", "1"),
                     ("0.2.4", "1", "0"), ("0.2.4", "1", "1000")):
            with self.subTest(args=args), self.assertRaises(ValueError):
                preview_version(*args)

    def test_only_project_version_changes_in_the_ci_checkout(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            original = '[project]\nname = "NIDRA"\nversion = "0.2.4"\n'
            path = root / "pyproject.toml"
            path.write_text(original)
            set_version("0.2.4.dev123001", root)
            self.assertEqual(project_version(root), "0.2.4.dev123001")
            self.assertEqual(path.read_text(), original.replace("0.2.4", "0.2.4.dev123001"))


if __name__ == "__main__":
    unittest.main()
