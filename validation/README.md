# Validation

Bench tests and their results. One folder per test: `Tnnn-short-name/`.

## How a test is laid out

Copy [TEMPLATE/](TEMPLATE/) to start a new one.

| File | Contents |
|---|---|
| `plan.md` | What is being tested and why, set-up (with photo), method, pass criteria |
| `data/` | Raw captures (CSV etc.). Never edit these; fix problems in the analysis. |
| `analyze.py` | Turns `data/` into the plots and numbers in the report |
| `report.md` | Results, plots, conclusion, and what it changes (ADRs, power budget, code constants) |

Every report records the **board + revision** and **firmware tag/commit** it ran on.
For very large captures, consider Git LFS.

## Index

| Test | What | Board / rev | Firmware | Result | Feeds |
|---|---|---|---|---|---|
| [T001](T001-light-detection/plan.md) | Telling strong light from the solar cell's voltage | eval-rigid, first build | not written | Planned | Light threshold, [ble-protocol.md](../docs/ble-protocol.md) |
