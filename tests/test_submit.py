import subprocess
import unittest
from pathlib import Path

from tools.submit import prepare


class Batch(unittest.TestCase):
    def test_single_save_diff(self):
        file = Path("tests/fixtures/10981.84-5-9.txt")
        commit = prepare(file, "HEAD")
        self.assertEqual(
            subprocess.check_output(
                ["git", "diff", "--name-only", "HEAD", commit], text=True
            ),
            "submissions/solution.txt\n",
        )
        self.assertEqual(
            subprocess.check_output(
                ["git", "show", commit + ":submissions/solution.txt"]
            ),
            file.read_bytes(),
        )
