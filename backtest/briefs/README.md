# Briefs for the second agent — S1 + G confirmation (Tranches A and B)

Registered in the S1 addendum (`intrinsic-value-ADDENDUM_2026-12-11_S1.md`, amendments 2026-12-13) and in
`cases.json` (`s1g_tranche_b`). Three jobs go to a second agent, because the protocol wants them done independently of
the valuing agent:

| Brief | Job | When |
|---|---|---|
| `evidence-pack.md` | Point-in-time evidence file per case | first |
| `blind-scoring.md` | Moat /30 and EQ /40 from the evidence file alone | after the evidence file is committed |
| `outcome-entry.md` | Realized return to date | only after the valuing agent has committed `results_<ID>.json` |

## Handoff path

- One branch per tranche: `backtest/tranche-a`, then `backtest/tranche-b`. Both start from `main`.
- One folder per case: `backtest/cases/<ID>/`. File names follow the earlier cases (see `cases/COST-2013/`):
  - `backtest_<ID>_data.json` — evidence pack (second agent)
  - `backtest_<ID>_scores.json` — blind scores (a separate scoring thread of the second agent)
  - `inputs_<ID>.json`, `validation_<ID>.json`, `dcf_<ID>.json`, `results_<ID>.json` — valuing agent
  - `outcome_<ID>.json` — outcome (second agent, after the freeze)
- One commit per file, with the case ID in the message, so the order of evidence → scores → freeze → outcome can be
  read from the branch history.
- Mike merges the tranche branch when every case in it is scored, frozen and has an outcome (or is reported as a data
  limit). The Stock Deep Analysis project then copies the case files from `main`.

## Order of work

1. Tranche A: MSFT-2013, GOOGL-2013, 600519-2014, IBM-2011, V-2013, KHC-2017 (registered as-of dates stand).
2. Tranche B: CL-2013, PG-2013, MMM-2018, MDT-2015, 0322-2013 (as-of = filing + 7 days, confirmed from the filing first).
3. Reserve 0151-2013 only if fewer than three eligible traps are counted after both tranches; the valuing agent says so.

## Prices

Mike supplies the actual traded close for each as-of date (never an adjusted series). Until he does, the evidence
file's `price.close` stays `null` with `"source": "awaiting Mike"`.
