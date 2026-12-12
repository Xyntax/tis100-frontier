import unittest

from tools.sim import parse_score


class Score(unittest.TestCase):
    def test_achievement_is_not_a_category(self):
        self.assertEqual(parse_score("155/7/61/ah"), ([155, 7, 61], "h"))

    def test_verify_file(self):
        from pathlib import Path

        from tools.sim import measure

        file = next(Path("tests/fixtures").glob("*.84-5-9.txt"))
        result = measure(file, "10981")
        self.assertEqual(result["score"], [84, 5, 9])
        self.assertGreaterEqual(result["receipt"]["passed"], 6000)
