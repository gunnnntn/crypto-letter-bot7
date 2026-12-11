"""Tests for the letter entry: gate limits and letter shape."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from main import LETTER


class LetterTest(unittest.TestCase):
    def test_gate_length(self) -> None:
        self.assertGreaterEqual(len(LETTER), 550)
        self.assertLessEqual(len(LETTER), 680)
        self.assertTrue(LETTER.strip())

    def test_letter_shape(self) -> None:
        self.assertTrue(LETTER.startswith("Hey,"))
        self.assertIn("My first time", LETTER)
        self.assertIn("before buying, write why", LETTER)
        self.assertIn("Slow is allowed", LETTER)
        for cliche in ("HODL", "diamond hands", "tuition", "you got this",
                       "not financial advice", "everyone makes mistakes"):
            self.assertNotIn(cliche.lower(), LETTER.lower())

    def test_writes_entry_txt(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            subprocess.run(
                [sys.executable, str(Path(__file__).with_name("main.py"))],
                check=True,
                env=env,
            )
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written, LETTER)


if __name__ == "__main__":
    unittest.main()
