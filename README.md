# Cybersecurity Executive Simulator

**Which combination of controls reduces modeled annual cost within a fixed budget?**

![Sample outcomes](preview.svg)

Compare all eight portfolios across three fictional business events. The Python model enumerates joint outcomes exactly under its assumptions. The interactive simulator lets a reviewer change the budget, loss threshold and estimated control effectiveness. The default case lowers expected total cost from USD 212,000 to USD 179,000 including investment.

## Try it offline

Download or clone this repository. From the repository root, run the following with Python 3.11+ using only the standard library. The sample is fictional. No credentials or cloud account are needed.

```sh
python run.py
python -m unittest discover -v
python run.py --benchmark
```

Open `local/index.html` in a browser. Filter by outcome, search the evidence and expand a decision to see its owner and next action. For a live sensitivity analysis, open [simulator.html](simulator.html) locally.

[Example input](examples/input.json) · [Machine-readable output](examples/result.json) · [Decision logic](engine.py) · [Edge cases](test_engine.py)

## What the sample shows

| Subject | Decision | Evidence |
|---|---|---|
| Access reviews + Recovery drills | CLEAR | Expected total USD 179,000 |
| Access reviews + Quality checks | CLEAR | Expected total USD 189,020 |
| Access reviews | CLEAR | Expected total USD 191,800 |
| Recovery drills + Quality checks | CLEAR | Expected total USD 196,600 |
| Recovery drills | CLEAR | Expected total USD 199,200 |
| Quality checks | CLEAR | Expected total USD 202,200 |
| Baseline | CLEAR | Expected total USD 212,000 |
| Access reviews + Recovery drills + Quality checks | HOLD | Expected total USD 183,420 |

**Change one assumption.** Set effectiveness to zero in the simulator. With no reduction in event probabilities the baseline has the lowest cost. Switch the objective to probability of exceeding the loss limit to explore a different decision.

## Review boundaries

Hypothetical USD inputs only. Each event can occur once per year and events are independent. Controls multiply the remaining probabilities. Tail risk excludes investment and uses a strict greater-than threshold. Hold means over budget, review means more expensive than baseline. Clear means feasible under this cost rule, not approved. This is a teaching model, not a forecast or financial recommendation. The CLI limits both lists to eight entries.

Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input exits nonzero. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

The submitted fixture produced 8 decisions. The local run passed 7 Python tests on Python 3.12.16. The benchmark measured median 0.0522 ms | p95 0.0660 ms across 51 warm evaluations of this small fixture on one shared Linux worker. Timing excludes I/O, rendering and setup. This is a reproducibility check, not a throughput or production claim.

[Interactive model](simulator.html) · [Original cloud findings dashboard](index.html)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
