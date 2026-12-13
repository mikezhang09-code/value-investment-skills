# S1 trial log / S1 试行规则逐笔记录

> **Rule (trial, adopted 2026-12-13 by Mike).** A name not owned may take a starter position of 1–2% below the
> required margin of safety when validator D12 is ELIGIBLE and the implied return at the price is ≥ r − 4 points.
> Size 2% if the moat's files-only total is also ≥ 24, otherwise 1%. The verdict word, fair value and entry zone do not
> change. Full text: SKILL.md Step 7; moat readings: `moat-analysis.md`, "Two readings".
>
> **Why a trial.** The backtest (36 cases, scored 2026-12-13) has 3 counted eligible winners and 1 eligible trap. S1 at
> k = 4 caught 2 of the 3 winners (Moutai-2014, Moody's-2014; Costco-2013 missed) and correctly passed the one trap
> (Colgate-2013: implied return 6.07% vs the 6.5% bar). That is too thin to adopt the rule at full size. Mike chose not to
> enlarge the sample and to test the rule in live work instead, at a small size, amending it on the first wrong call.

**Difference from the backtest.** The backtest's full moat scores (e.g. CL-2013 24, Moutai-2014 26) included
knowledge points without a dated source; the live rule requires one. Live full scores will therefore tend to be lower
and S1 to fire less often. Record both moat totals in each row so the first live cases show what the requirement costs.

## How to log

Add a row the same day whenever S1 **fires**, or **misses by under 1 point** (implied return within 1 point below
r − 4, or moat 23 on the full reading). Fill the outcome columns at each thesis refresh and at exit. Never edit a row's
entry columns after the day it was written; correct by adding a dated line under "Corrections".

A call counts as **wrong** when either:
- a fired starter's total return since entry falls below r − 4 a year over 3 or more years, or the thesis breaks
  (moat trend falls below 3, or the data status falls below VERIFIED in a refresh); or
- a near-miss compounds above r + 3 a year over 3 or more years.

On the first wrong call, Mike reviews k, the size and the moat reading before S1 fires again.

## Entries

| Date | Ticker | Fired? (size) | Price | r | Implied return | r − 4 | Moat full / files-only, trend | EQ | Data status | Verdict word | Report | Return since entry (date) | Wrong call? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-13 | 600519.SH Kweichow Moutai | **Yes (1%)** — first live firing; files-only moat 21 < 24 | ¥1,542.00 (11-Dec close) | 8.0% | 6.34% | 4.0% | 25 / 21, trend 3 | 35/40 | VERIFIED | PASS (FV ¥1,155.17, MoS −33.5%) | report_600519_2026-12-13.md | — | — |

## Corrections

(none)
