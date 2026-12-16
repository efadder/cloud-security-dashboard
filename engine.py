"""Exact enumeration for small, independent one-year loss scenarios."""
from math import prod, isfinite
from report import decision


def valid(x, maximum):
    return type(x) in (float, int) and isfinite(x) and 0 <= x <= maximum


def evaluate(data):
    scenarios, controls = data["scenarios"], data["controls"]
    budget, limit = data["budget"], data["loss_limit"]
    if not (1 <= len(scenarios) <= 8 and len(controls) <= 8 and valid(budget, 1e12) and valid(limit, 1e12)):
        raise ValueError("Use 1–8 scenarios and up to 8 controls with nonnegative amounts")
    for row in scenarios:
        if not valid(row["probability"], 1) or not valid(row["loss"], 1e12):
            raise ValueError("Invalid scenario")
    for c in controls:
        if (not valid(c["cost"], 1e12) or len(c["reductions"]) != len(scenarios)
                or not all(valid(x, 1) for x in c["reductions"])):
            raise ValueError("One fractional reduction per scenario is required")
    results = []
    baseline = sum(s["probability"] * s["loss"] for s in scenarios)
    for mask in range(1 << len(controls)):
        selected = [c for j, c in enumerate(controls) if mask & (1 << j)]
        cost = sum(c["cost"] for c in selected)
        distribution = [(0, 1)]
        for j, event in enumerate(scenarios):
            p = event["probability"] * prod(1 - c["reductions"][j] for c in selected)
            distribution = [(amount + event["loss"] * hit, weight * (p if hit else 1-p))
                            for amount, weight in distribution for hit in (0, 1)]
        expected = sum(x*w for x, w in distribution)
        tail = sum(w for x, w in distribution if x > limit)
        total = expected + cost
        state = "hold" if cost > budget else "review" if total > baseline else "clear"
        label = " + ".join(c["name"] for c in selected) or "Baseline"
        results.append(decision(state, label, f"Expected total USD {total:,.0f}",
                                "Stress-test the probabilities and dependency assumptions.",
                                "Risk committee", investment=cost, expected_loss=round(expected,2),
                                total=round(total,2), net_reduction=round(baseline-total,2),
                                probability_over_limit=round(tail,6)))
    return sorted(results, key=lambda r: (r["status"] == "hold", r["metrics"]["total"]))
