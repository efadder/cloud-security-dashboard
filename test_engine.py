import unittest
from test_contract import example
from engine import evaluate


class Decisions(unittest.TestCase):

    def test_baseline(self):
        best = evaluate(example())[0]["metrics"]
        self.assertEqual(best["net_reduction"], 33000)
        self.assertEqual(best["total"], 179000)
        self.assertAlmostEqual(best["probability_over_limit"], 1-(1-.063)*.9)

    def test_zero_budget(self):
        d = example()
        d["budget"] = 0
        self.assertEqual(evaluate(d)[0]["subject"], "Baseline")

    def test_monotone_best(self):
        d = example()
        costs = []
        for budget in range(0, 120000, 10000):
            d["budget"] = budget
            costs.append(evaluate(d)[0]["metrics"]["total"])
        self.assertEqual(costs, sorted(costs, reverse=True))

    def test_reject_invalid(self):
        d = example()
        d["controls"][0]["reductions"] = [1.5]
        with self.assertRaises(ValueError):
            evaluate(d)
