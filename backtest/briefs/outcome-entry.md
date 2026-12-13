# Brief 3 — Outcome entry (one per case, after the freeze)

**Start only when** `backtest/cases/<ID>/results_<ID>.json` is on the tranche branch and carries `frozen_at`. Do not
open the results file beyond reading `frozen_at` and `as_of`; the valuation must not shape the outcome, and the
outcome must not be seen by anyone valuing.

## Measure to date

- `start_date`: the as-of price date (last trading day before as-of). `price_start`: Mike's actual close for that date
  (from the evidence file's `price`).
- `end_date`: the latest completed trading session when you enter it. `price_end`: the **actual** close on that date
  from **two** independent sources, each quoted with its timestamp. Never an adjusted series.
- `dividends_per_share`: every cash dividend paid from start to end date, per share **as held at start**, specials
  included; give `dividend_count` and list the specials.
- `split_factor` and `splits`: every split or consolidation in the period.
- `spin_offs` and `price_end_equivalent`: a spin-off or class distribution to holders adds the distributed shares'
  value at end date. Show the inputs in `spin_offs` (ratio, record and distribution dates, end-date close of the
  distributed shares, any dividends they paid, and the formula). Put the result in `price_end_equivalent` = `price_end`
  + the end-date value of the distributed shares per **current** share, on the same per-share basis as `price_end`, so
  `split_factor` still applies; the scorer uses it in place of `price_end`. `price_end` stays the plain unadjusted close.
  Do not also count the same value in `dividends_per_share`. With no distribution, leave `price_end_equivalent` out
  (or null). An exchange offer that holders could decline adds nothing. Say which.
- `currency` of the prices. If the shares trade in a different currency from the case's rate (`r`), record both and
  the central-bank rates on the start and end dates; scoring uses the case's rule.

## Output

`backtest/cases/<ID>/outcome_<ID>.json`, same fields as `cases/COST-2013/outcome_COST-2013.json`:

```json
{"start_date": "", "end_date": "", "price_start": 0, "price_end": 0, "currency": "",
 "dividends_per_share": 0, "dividend_count": 0, "split_factor": 1.0, "splits": [], "spin_offs": [],
 "price_end_equivalent": null,
 "price_end_sources": ["<url> (<timestamp>, <close>)", "<url> (...)"],
 "components": {"price_end_total": 0, "dividends_total": 0}, "notes": "",
 "entered_at": "<UTC ISO time when entered; must be later than frozen_at>", "entered_by": "outcome agent"}
```

Commit with the case ID in the message. The valuing agent copies it into `backtest/outcomes.json`; `run_backtest.py score` rejects an outcome whose `entered_at` is not after the
freeze.
