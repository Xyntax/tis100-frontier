import unittest

from tools.sim import ROOT
from tools.verify import evaluate, probe


class Pipeline(unittest.TestCase):
    def test_real_save_and_duplicate(self):
        board = dict(entries=[])
        result = probe(ROOT / "tests/fixtures/10981.84-5-9.txt")
        self.assertEqual([e["puzzle"] for e in result], ["10981"])
        self.assertTrue(evaluate(board, result)[0]["accepted"])
        duplicate = [dict(result[0])]
        self.assertEqual(evaluate(board, duplicate)[0]["dominated_by"], [1])

    def test_hardcoded(self):
        result = probe(ROOT / "tests/fixtures/42656.155-7-61-h.txt")
        self.assertEqual(result[0]["category"], "h")
        self.assertTrue(evaluate(dict(entries=[]), result)[0]["accepted"])

    def test_invalid(self):
        self.assertEqual(probe(ROOT / "LICENSE"), [])

    def test_dominating_solution_link(self):
        from tools.verify import report

        board = dict(entries=[])
        a = dict(
            puzzle="10981",
            score=[84, 5, 9],
            category="normal",
            sha256="abc",
            receipt={"ran": 0, "first_failure": None},
        )
        evaluate(board, [a])
        decisions = evaluate(board, [dict(a, score=[85, 5, 9])])
        self.assertIn("[84/5/9](solutions/10981/10981.84-5-9.txt)", report(decisions))
