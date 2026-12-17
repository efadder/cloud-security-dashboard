# Cybersecurity Executive Simulator

**Which combination of controls reduces modeled annual cost within a fixed budget?**

![Sample outcomes](preview.svg)

Compare all eight portfolios across three fictional business events. The Python model enumerates joint outcomes exactly under its assumptions. The interactive simulator lets a reviewer change the budget, loss threshold and estimated control effectiveness. The default case lowers expected total cost from USD 212,000 to USD 179,000 including investment.

## Decision experiment

**Which investment changes when the objective changes?** With a USD 65,000 budget, the lowest expected cost and the lowest chance of losses above USD 300,000 lead to different choices. The second option costs USD 4,800 more in expectation. At half the assumed effectiveness, the baseline wins on cost.

| Objective | Effectiveness | Best option | Expected total (USD) | Above limit |
|---|---|---|---|---|
| total | 100% | Access reviews | 191,800 | 29.73% |
| tail | 100% | Recovery drills + Quality checks | 196,600 | 23.74% |
| total | 50% | Baseline | 212,000 | 38.50% |
| total | 0% | Baseline | 212,000 | 38.50% |

Run [experiment.py](experiment.py) to reproduce the table using only the included sample. The [contract tests](test_contract.py) compare its output with this page.

## Try it offline

Download or clone this repository. From the repository root, run the following with Python 3.11+ using only the standard library. The sample is fictional. No credentials or cloud account are needed.

```sh
python run.py --check
python experiment.py
python -m unittest discover -v
python run.py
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

Set objective to total or tail and effectiveness_pct to a number from 0 through 100. Defaults are total and 100. Feasible options rank first. Equal tail probabilities favor lower total cost.

Hypothetical USD inputs only. Each event can occur once per year and events are independent. Controls multiply the remaining probabilities. Tail risk excludes investment and uses a strict greater-than threshold. Hold means over budget, review means more expensive than baseline. Clear means feasible under this cost rule, not approved. This is a teaching model, not a forecast or financial recommendation. The CLI limits both lists to eight entries.

Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input, a reference mismatch or an I/O error returns 2. A clear decision applies only to the named check. This repository ships no scheduled jobs.

Run `node test.cjs` and `node parity.cjs` for the optional dashboard and simulator checks.

## Reproduction notes

`python run.py --check` compares the input digest, ordered decisions, owners, evidence, actions and metrics with [the saved report](examples/result.json) and checks [expected statuses](examples/expected.json). It writes no report. A match means the example was reproduced, including any holds. The loader rejects duplicate JSON keys and non-finite numbers.

Use `python run.py --benchmark` to time 51 local evaluations. The timing excludes file access and rendering.

[Interactive model](simulator.html) · [Original cloud findings dashboard](index.html)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
