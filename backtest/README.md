# Backtest harness: compounder track and S1 starter signal

Research only. Nothing in this folder changes a verdict, fair value or entry zone. The skill itself lives in
`SKILL.md`, `references/` and `scripts/`; this folder tests proposed rule changes on historical cases before Mike
adopts or rejects them.

## Where the study stands (2026-12-12)

- 21 cases scored. 14 traps, 6 non-US.
- **Compounder track** (intrinsic-value ADDENDUM 2026-12-10): DO NOT ADOPT. A1–A3 pass, A4 fails (0 of 6 misses
  recovered).
- **R1 growth rule**: NOT YET SHOWN (B3 fails).
- **S1 starter signal** (`intrinsic-value-ADDENDUM_2026-12-11_S1.md`): **PROVISIONAL at k = 4** (2026-12-12). Two of
  the four registered winners passed eligibility (COST-2013, MCO-2014); MCO signalled at k = 4 only (TP), COST did not
  (FN); k = 2 and 3 fail. No trap reached the price test, so the false-positive side is untested, and the pass must hold
  on at least two further cases not yet valued.
- Four method notes in the S1 addendum await review. The main one: stock-option cost is not deducted from owner
  earnings for years before 2006.

## Layout

| Path | What it is |
|---|---|
| `cases.json` | Case manifest: rules, reserves, every case with as-of date and price |
| `outcomes.json` | Outcomes entered after each freeze (price to date, dividends, split factor) |
| `cases/<ID>/results_<ID>.json` | Frozen valuation for each case (never edited after the freeze) |
| `cases/ULVR-2019/`, `cases/CSCO-2003/` | Full case files: evidence data, blind scores, inputs, validation, DCF, outcome |
| `cases/MCD-1999/`, `cases/JNJ-2004/` | Separate outcome files restored for these two reserves |
| `intrinsic-value-ADDENDUM_2026-12-11_S1.md` | S1 rule, tally, known limits, change log |
| `run_backtest.py` | `value` freezes results; `score` prints the scorecard. `--refreeze=<ID>[,ID]` only, refused once an outcome exists |
| `compounder_track.py`, `growth_rules.py` | Track eligibility (E1–E8) and the R0/R1 growth rules |
| `validate_inputs.py`, `scenario_dcf.py` | Copies used by the harness. `scenario_dcf.py` is identical to `scripts/`. `validate_inputs.py` adds D12 (compounder-track eligibility, shadow only) and `struck_at_price` for a market cap published on another day |
| `test_*.py`, `inputs-template.json` | 64 tests |
| `backtest-handoff_2026-12-12.md` | Handoff note for the Stock Deep Analysis project |
| `UPLOAD_LIST_2026-12-12.md` | Which branch files go into that project's Project Knowledge, under which names, in what order |

The evidence, blind scores, inputs, DCF and validation files for the 19 cases before ULVR-2019 were added on 2026-12-22 from
the Stock Deep Analysis project. Every inputs and DCF file matches the checksum in its results file, except
`dcf_AAPL-2019.json`: it also carries `scenarios_R1` and `growth_R1`, added after the freeze as a diagnostic; without
those two keys it matches.

## Run

```
cd backtest
python3 -m pytest -q
python3 run_backtest.py score cases.json
```
