"""Check that broken inputs fail. Do not edit any real files."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import unittest
from check_release import check_apk, check_guide, check_setup, check_sums, DIGEST, URL

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()


class RejectionTests(unittest.TestCase):
    def test_truncated_apk(self):
        with TemporaryDirectory() as folder:
            fake = Path(folder) / "truncated.apk"
            fake.write_bytes(b"PK")
            with self.assertRaisesRegex(ValueError, "byte count"):
                check_apk(fake)

    def test_digest(self):
        text = (ROOT / "SHA256SUMS").read_text()
        check_sums(text)
        with self.assertRaisesRegex(ValueError, "checksum"):
            check_sums(text.replace(DIGEST, "0" * 64))

    def test_download(self):
        text = (ROOT / "README.ko.md").read_text()
        check_guide("README.ko.md", text)
        with self.assertRaisesRegex(ValueError, "release information"):
            check_guide("README.ko.md", text.replace(URL, URL.replace("0.2.1", "0.0.0")))

    def test_setup(self):
        text = (ROOT / "SETUP.md").read_text()
        check_setup(text)
        with self.assertRaisesRegex(ValueError, "setup step"):
            check_setup(text.replace("손쉬운 사용", ""))


if __name__ == "__main__":
    unittest.main(argv=[sys.argv[0]])
