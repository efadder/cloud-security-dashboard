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
    names = set()
    for control in controls:
        name = control["name"]
        if (not isinstance(name, str) or not name.strip() or name != name.strip()
                or " + " in name or name.casefold() in names or name.casefold() == "baseline"):
            raise ValueError("Control names must produce distinct portfolio labels")
        names.add(name.casefold())
    for row in scenarios:
        if not valid(row["probability"], 1) or not valid(row["loss"], 1e12):
            raise ValueError("Invalid scenario")
    for c in controls:
        if (not valid(c["cost"], 1e12) or len(c["reductions"]) != len(scenarios)
                or not all(valid(x, 1) for x in c["reductions"])):
            raise ValueError("One fractional reduction per scenario is required")
    effect = data.get("effectiveness_pct", 100)
    objective = data.get("objective", "total")
    if not valid(effect, 100) or objective not in ("total", "tail"):
        raise ValueError("Use effectiveness_pct in [0, 100] and objective total or tail")
    results = []
    baseline = sum(s["probability"] * s["loss"] for s in scenarios)
    for mask in range(1 << len(controls)):
        selected = [c for j, c in enumerate(controls) if mask & (1 << j)]
        cost = sum(c["cost"] for c in selected)
        distribution = [(0, 1)]
        for j, event in enumerate(scenarios):
            p = event["probability"] * prod(1 - effect * c["reductions"][j] / 100 for c in selected)
            distribution = [(amount + event["loss"] * hit, weight * (p if hit else 1-p))
                            for amount, weight in distribution for hit in (0, 1)]
        expected = sum(x*w for x, w in distribution)
        tail = sum(w for x, w in distribution if x > limit)
        total = expected + cost
        state = "hold" if cost > budget else "review" if round(total, 2) > round(baseline, 2) else "clear"
        label = " + ".join(c["name"] for c in selected) or "Baseline"
        # Rank on unrounded values. Budget takes precedence over either objective.
        rank = (cost > budget, tail if objective == "tail" else total, total)
        options = {}
        if "effectiveness_pct" in data or "objective" in data:
            options.update(effectiveness_pct=effect, objective=objective)
        row = decision(state, label, f"Expected total USD {total:,.0f}",
                       "Stress-test the probabilities and dependency assumptions.",
                       "Risk committee", investment=cost, expected_loss=round(expected, 2),
                       total=round(total, 2), net_reduction=round(baseline - total, 2),
                       probability_over_limit=round(tail, 6), **options)
        results.append((rank, row))
    return [row for _, row in sorted(results, key=lambda item: item[0])]
