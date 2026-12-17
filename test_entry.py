# SPDX-License-Identifier: MIT
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from main import LINE


class EntryTest(unittest.TestCase):
    def test_word_limit(self):
        self.assertLessEqual(len(LINE.split()), 25)
        self.assertGreaterEqual(len(LINE.split()), 1)

    def test_one_sentence(self):
        self.assertTrue(LINE.endswith("."))
        self.assertEqual(LINE.count("."), 1)
        self.assertNotIn("!", LINE)
        self.assertNotIn("?", LINE)

    def test_gate_character_range(self):
        self.assertGreaterEqual(len(LINE), 1)
        self.assertLessEqual(len(LINE), 200)
        LINE.encode("utf-8")

    def test_program_writes_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "entry.txt"
            env = {**os.environ, "ENTRY_OUTPUT": str(output)}
            subprocess.run(
                [sys.executable, "-P", "-s", "main.py"],
                check=True,
                cwd=Path(__file__).parent,
                env=env,
            )
            self.assertEqual(output.read_text(encoding="utf-8"), LINE + "\n")


if __name__ == "__main__":
    unittest.main()
