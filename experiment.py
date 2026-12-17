"""Which investment changes when the objective changes?"""
from engine import evaluate
from run import ROOT, parse_input


def compare():
    data = parse_input((ROOT / "examples/input.json").read_bytes())
    for objective, effect in [("total", 100), ("tail", 100), ("total", 50), ("total", 0)]:
        row = evaluate(data | {"budget": 65000, "objective": objective,
                               "effectiveness_pct": effect})[0]
        metrics = row["metrics"]
        yield (objective, f"{effect}%", row["subject"], f'{metrics["total"]:,.0f}',
               f'{metrics["probability_over_limit"]:.2%}')


def table():
    lines = ["| Objective | Effectiveness | Best option | Expected total (USD) | Above limit |", "|---|---|---|---|---|"]
    for row in compare():
        lines.append("| " + " | ".join(map(str, row)) + " |")
    return "\n".join(lines)


if __name__ == "__main__":
    print(table())
