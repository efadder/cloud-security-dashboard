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

    def test_no_effect_has_no_savings(self):
        rows = evaluate(example() | {"effectiveness_pct": 0})
        self.assertEqual(rows[0]["subject"], "Baseline")
        self.assertTrue(all(r["metrics"]["expected_loss"] == 212000 for r in rows))

    def test_tail_objective(self):
        rows = evaluate(example() | {"objective": "tail", "budget": 65000})
        self.assertEqual(rows[0]["subject"], "Recovery drills + Quality checks")
        self.assertEqual(rows[0]["metrics"]["probability_over_limit"], 0.23742)

    def test_invalid_sensitivity_inputs(self):
        for change in ({"objective": "unknown"}, {"effectiveness_pct": True},
                       {"effectiveness_pct": 101}, {"effectiveness_pct": -1}):
            with self.assertRaises(ValueError):
                evaluate(example() | change)

    def test_no_ambiguous_option_names(self):
        for name in ("Baseline", "access reviews", "A + B", ""):
            d = example()
            d["controls"][1]["name"] = name
            with self.assertRaises(ValueError):
                evaluate(d)

    def test_tail_limit_is_strict(self):
        d = example()
        d["scenarios"] = [{"name": "outage", "probability": 1, "loss": 300000}]
        d["controls"] = []
        self.assertEqual(evaluate(d)[0]["metrics"]["probability_over_limit"], 0)
