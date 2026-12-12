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
- S1 starter signal: **no counted case yet**, so not decided. All six registered traps and all four reserves were kept
  out by the eligibility gate, so no trap reached the price test. The reserve list for traps is used up.
- **Still pending (correction, 2026-12-12):** the four winners registered with the traps on 2026-12-11 — COST-2013,
  MCO-2014, ASML-2016 and RMS-2015 — have not been run yet (status PENDING_DATA in `claude/backtest_cases.json`). They
  are part of the registered test, not cases picked after seeing results. They are being run in the
  value-investment-skill channel now. The earlier wording here ("NOT SHOWN at k = 2, 3 and 4") left them out.
- Even if those winners signal, the trap side of S1 stays untested, because no trap got past the eligibility gate to the
  price test. Any pass would therefore be provisional, and under the registered rule it must still hold on at least two
  further cases not yet valued.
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
- Wait for the four winner cases before deciding anything about S1. Whether to register new trap cases (the reserve
  list is used up) can be decided after that.
- Evidence, inputs and validation files for the 17 earlier cases live only in this project; the repo has their frozen
  results only.
