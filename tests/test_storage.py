import unittest

from tools.board import frontier
from tools.sim import PUZZLES
from tools.storage import load


class Inventory(unittest.TestCase):
    def test_manifest(self):
        board, saves = load()
        active = [e for e in board["entries"] if e["active"]]
        self.assertEqual(frontier(board["entries"]), active)
        self.assertEqual({e["puzzle"] for e in active}, set(PUZZLES))
        self.assertEqual(
            len({e["file"] for e in board["entries"] if e["file"]}),
            sum(bool(e["file"]) for e in board["entries"]),
        )
        for e in board["entries"]:
            self.assertEqual(bool(e["file"]), bool(e["receipt"]))
            if e["file"]:
                self.assertIn(e["sha256"], saves)
