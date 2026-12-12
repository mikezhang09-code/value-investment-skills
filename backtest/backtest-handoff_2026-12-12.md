# Backtest handoff, 2026-12-12 (from the value-investment-skill channel)

For the Claude working in Stock Deep Analysis. The S1 / compounder-track backtest moved to another workspace on
2026-12-12 because this project can't be written to from there. This note says what changed so you can carry on here.

## Read first

1. This note.
2. `claude/intrinsic-value-ADDENDUM_2026-12-11_S1.md` (replaced today): the S1 rule, the running tally, Known limits
   and the change log entries for ULVR-2019 and CSCO-2003.
3. `claude/backtest_cases.json` and `claude/backtest_outcomes.json` (both replaced today) when you need numbers.

## Nothing binding changed

No live rule moved. Fair value, discount rates, margins of safety, entry zones and verdict bands are as the skill
states them. S1 and the compounder track stay PROPOSED and NOT BINDING. The canonical skill is the GitHub repo
`mikezhang09-code/value-investment-skills`. Its open PR #2 (branch `rates/add-chf`) now also carries the whole
harness in `backtest/`, with the ULVR-2019 and CSCO-2003 case files.

## Where the study stands

- 21 cases scored, 14 traps, 6 non-US.
- Compounder track: **DO NOT ADOPT**. A1–A3 pass; A4 fails (0 of 6 current-method misses recovered).
- R1 growth rule: **NOT YET SHOWN** (B3 fails).
- S1 starter signal: **PROVISIONAL at k = 4** (update 2026-12-12, value-investment-skill channel). The four registered
  winners were run under the same protocol: COST-2013 and MCO-2014 passed eligibility; ASML-2016 failed E3/E4 (loss year,
  cyclical) and RMS-2015 failed E2 on history length (a data limit). MCO's track implied return 7.49% clears r − 4 = 6.5%
  (TP; realized 15.3% a year) but misses k = 3 by 0.01 pt; COST's 5.8% misses even k = 4 (FN; realized 19.0%). So k = 4
  passes with 1 of 2 eligible winners and zero false positives; k = 2 and 3 fail.
- The pass is fragile and provisional: it rests on one winner, and no trap has reached the price test, so the
  false-positive side is untested. Under the registered rule it must hold on at least two further cases not yet valued.
  Details, tally rows and method notes: the addendum's change log (2026-12-12, four winners).
- New today:
  - **ULVR-2019** (reserve 3): moat 21/30 narrow, EQ 26/40; not admitted (E1, E6). Fair value €18.40 vs €49.80.
    Realized 4.5% a year vs a 9.0% hurdle: true negative.
  - **CSCO-2003** (reserve 4): moat 22/30 narrow, EQ 25/40; not admitted (E1–E6). Fair value $6.57 vs $21.29.
    Realized 8.3% a year vs 12.0%: true negative.
- MCD-1999 and JNJ-2004 are back in the combined outcomes file (an earlier copy had dropped them).

## What changed in the method files

- `run_backtest.py`: `--refreeze` now needs named case IDs (`--refreeze=ID[,ID]`). A bare `--refreeze` is refused, an
  unknown ID is refused, and a case that already has an outcome can't be refrozen. `test_run_backtest.py` covers this;
  64 tests pass across the harness.
- `scenario_dcf.py`: backtest-only rate rows for CHF (8.0%, tg 1.0%), GBP (10.5%, tg 3.5%) and EUR (8.0%, tg 1.0%).
  Each case applies the house formula (10% + local 10-year − US 10-year, 8% floor) at its own as-of yields. Coverage
  stays US and HK.
- `validate_inputs.py`, `compounder_track.py`, `growth_rules.py`: unchanged since they were last uploaded here.
  `validate_inputs.py` carries D12 (shadow) and `struck_at_price`, which CSCO-2003 used for a year-end market cap.

## Method notes awaiting Mike's review (flagged, not changed mid-test)

CSCO-2003 (the four the channel calls "the four method notes"):
1. Without the FY2001 charges, operating profit is about 1,228. E3 would then pass, but E2 (8 years) and E4 (cyclical)
   still fail.
2. The 12% rate stacks a loss-year add-on and a cyclical add-on on the same downturn (capped at 2.0 here).
3. **Main one:** stock-option cost is not deducted from owner earnings for years before 2006 (see Known limits).
4. The evidence file's note on a second option series was corrected after blind scoring; the scorer had flagged it
   and not used it.

ULVR-2019 (also flagged):
1. The EUR rate ignores that 58% of turnover was in emerging markets.
2. Non-controlling interests are deducted at book (€720m), far below the market value of the Hindustan Unilever minority.
3. The outcome is a GBP return scored against a EUR hurdle; the rule should say which currency the outcome is in.
4. R1 counts a disposal as lost growth.

## Data conventions Mike keeps

- Mike supplies the actual traded close for each as-of date and checks for restatements himself. Never use an
  adjusted close (Cisco's Yahoo adjusted close was about 36% low; Yahoo rewrote Unilever closes after the 2025 Magnum
  demerger and 8:9 consolidation).
- Outcomes are entered after the freeze, by a separate agent, measured to date.

## Possible next steps (Mike decides)

- Review the method notes above, the option-cost one first.
- Decide whether to register new cases (traps that can pass the eligibility gate, and more winners) to confirm or
  reject the provisional S1 pass at k = 4.
- Evidence, inputs and validation files for the 17 earlier cases live only in this project; the repo has their frozen
  results only.
