# Cybersecurity Executive Simulator

**Which combination of controls reduces modeled annual cost within a fixed budget?**

![Sample outcomes](preview.svg)

Compare all eight portfolios across three fictional business events. The Python model enumerates joint outcomes exactly under its assumptions. The interactive simulator lets a reviewer change the budget, loss threshold and estimated control effectiveness. The default case lowers expected total cost from USD 212,000 to USD 179,000 including investment.

[Guia em português](GUIA.md) · [Before](examples/input.json) · [Retest](examples/retest.json) · [Measurement code](impact.py)

## Impact and retest

Reducing the budget cap from USD 90,000 to USD 65,000 changes the lowest-cost feasible choice. Modeled spend falls by USD 40,000 while expected annual total increases by USD 12,800. These are hypothetical outcomes.

| Measure | Before | Retest |
|---|---|---|
| First feasible option by objective | Access reviews + Recovery drills | Access reviews |
| Annual control spend (USD) | 90000 | 50000 |
| Expected annual total (USD) | 179000.0 | 191800.0 |
| Probability above loss limit | 15.67% | 29.73% |

**Decision rule.** Compare spending, expected annual cost and the chance of exceeding the same loss limit. Revisit the event assumptions before choosing a portfolio.

Run the following from the repository root with Python 3.11 or later. The core demo uses the standard library and synthetic inputs. No sign-in or package installation is needed.

```sh
python run.py --check
python retest.py
python -m unittest discover -v
```

Open `local/retest/index.html` to inspect the differences, owners and next actions. The accompanying `comparison.json` contains both input hashes, the measures, the changed records and the complete second evaluation. Hold and review outcomes can be expected in a successful test.

### Repeat with your own scenario

Use the same time horizon and currency. Each control needs one reduction in [0, 1] for every scenario in order. Distinct control names identify portfolios. Keep the objective fixed when isolating a budget change.

Copy both samples to a private working directory. Retain the same identifiers and scope, change one assumption and run the command below from this repository. The paths are examples for files in the ignored `local/` directory.

```sh
python retest.py --before local/before.json --after local/after.json --out local/review
```

The retest requires identical loss scenarios, controls and loss limit. Rows match by exact decision subject. A renamed or missing subject requires reconciliation. A changed status alone cannot establish remediation. The command exits 0 after generating a comparison or 2 on an input or execution error. Only consume output from a successful run. Files are replaced individually, so an interrupted run may leave different generations in the folder.

## Decision experiment

**Which investment changes when the objective changes?** With a USD 65,000 budget, the lowest expected cost and the lowest chance of losses above USD 300,000 lead to different choices. The second option costs USD 4,800 more in expectation. At half the assumed effectiveness, the baseline wins on cost.

| Objective | Effectiveness | Best option | Expected total (USD) | Above limit |
|---|---|---|---|---|
| total | 100% | Access reviews | 191,800 | 29.73% |
| tail | 100% | Recovery drills + Quality checks | 196,600 | 23.74% |
| total | 50% | Baseline | 212,000 | 38.50% |
| total | 0% | Baseline | 212,000 | 38.50% |

Run [experiment.py](experiment.py) to reproduce the table using only the included sample. The [contract tests](test_contract.py) compare its output with this page.

## Inspect a single run

```sh
python experiment.py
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

The input limit is 16 MiB per JSON file. Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input, a reference mismatch or an I/O error returns 2. A clear decision applies only to the named check. This repository ships no scheduled jobs.

Run `node test.cjs` and `node parity.cjs` for the optional dashboard and simulator checks.

## Reproduction notes

`python run.py --check` compares the input digest, ordered decisions, owners, evidence, actions and metrics with [the saved report](examples/result.json) and checks [expected statuses](examples/expected.json). It writes no report. A match means the example was reproduced, including any holds. The loader rejects duplicate JSON keys and non-finite numbers.

Use `python run.py --benchmark` to time 51 local evaluations. The timing excludes file access and rendering.

[Interactive model](simulator.html) · [Original cloud findings dashboard](index.html)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
