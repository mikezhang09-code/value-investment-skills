# intrinsic-value.md — ADDENDUM 2026-12-11: S1 starter signal for admitted compounders / 复利企业试探仓信号

> **Status (2026-12-13, Mike): S1 ADOPTED AS A TRIAL RULE at k = 4, starter 1–2% only, logged case by case in live
> work (`references/s1-trial-log.md`); amended on the first wrong call.** The sample is not enlarged further to reach the
> three-trap bar. G (growth-premium cap) is not adopted; its multiple is printed only. The compounder track's valuation
> and R1 stay not adopted. Written down on 2026-12-11 at 10:59 UTC, before any of the cases below was read; builds on the
> compounder track (ADDENDUM 2026-12-10) and uses its gate unchanged.

## Why

The 11-case backtest (scorecard 2026-12-10) found the method buys wide-moat compounders only at panic prices. The two
names the track admitted, Visa 2017 and Moutai 2017, offered implied returns of 7.5% and 7.2% at the as-of price against
hurdles of 10.5% and 11.0%, and returned 16.9% and 17.0% a year. None of the four traps was admitted, so the backtest
never showed what a looser rule does with a wide-moat business that then disappoints. S1 tests one narrow change on
exactly those cases.

## The rule

**S1.** A name with D12 **ELIGIBLE** (E1–E8, so VERIFIED data, wide moat with trend ≥3, EQ gate not fired) whose
implied return at the price (Base case, CAP path) is **≥ r − k** qualifies for a **starter position of 1–2%**.
- BUY still needs the full 25% margin of safety; ACCUMULATE via C3 (implied return ≥ r + 2) is unchanged.
- Nothing else changes: fair value, discount rate, margin of safety, entry zones and position caps stay as they are.

**k is chosen by a rule fixed now.** k = 2, 3 and 4 points are evaluated at the same freeze. The chosen k is the
**largest k with zero false positives among counted cases and at least half of the counted eligible winners
signalling**. If no k meets both, S1 is rejected. A chosen k is **provisional until it holds on at least two further
cases not yet valued**.

**Scoring.** Signal and realized return ≥ r → TP; signal and realized return < r → FP. No signal → FN if realized
≥ r + 3, else TN (as in §5). **Realized return is measured to date** (see Horizon below).

**Counting.** Only cases frozen after the registration time (2026-12-11T10:59:01Z) count. V-2017 and 600519-2017 print
as post-registration diagnostics: at k = 2 both are misses; at k = 3 Visa signals; at k = 4 both signal.

Code: `run_backtest.py` `decide_s1` (S1_REGISTERED, S1_KS); `score` prints the three k rows and the decision.

## G — growth-premium cap (registered 2026-12-12 17:28:49 UTC, before any counted case)

> **Status: PROPOSED · BACKTEST REGISTERED · NOT BINDING**, like the rest of S1. Mike agreed the three levels on
> 2026-12-12 at 17:25 UTC ("可以，三档都登记"), before any case was valued against them.

**Why.** Greenwald splits value into assets, earnings power at zero growth, and growth; only growth inside a moat at
returns above the cost of capital is worth paying for, and growth traps are the norm. Widening k lowers the return S1
asks for; G limits how much of the price may rest on growth. At MCO-2014 the zero-growth value was $37.32 against a
price of $82.01, so more than half the price was paid for growth.

**Rule.** S1 + G signals only when S1 signals (D12 ELIGIBLE, track implied return ≥ r − k) **and**
price ≤ **m** × zero-growth value per share, where
- zero-growth value per share = (owner earnings ÷ **full r** − net debt + bridge items) ÷ diluted shares, never at r − k:
  `scenario_dcf.py` `zero_growth_oe_value`, on the same owner earnings, rate, treasury lines, bridge items (stakes +,
  minorities −) and share count the case's valuation uses; price per ordinary share as in the valuation (`price_per_share`).
  This is not the `epv` block of intrinsic-value.md. Equivalently, price / zero-growth value ≈ r ÷ owner-earnings yield
  on enterprise value, adjusted for net cash and bridge items.
- A zero-growth value at or below zero gives no signal.
- **m ∈ {2.0, 2.5, 3.0}**, evaluated at the same freeze as k.

**Choosing k and m (fixed now).** On cases frozen after this registration, a pair (k, m) passes when it has **zero
false positives among counted cases and at least half of the counted eligible winners signalling** (TP), scored as in
§The rule. Choose the **largest k that passes with some m, then the largest m that passes at that k** (looser hurdle
first, then the loosest cap). If no pair passes, S1 + G is rejected. A chosen pair is provisional until it holds on at
least two further cases not yet valued. S1 alone (no cap) is printed on the same cases, so the cap's own effect shows:
G earns its place only if, on counted cases, it removes a false positive that S1 alone has at the chosen k or lets a
larger k pass. S1's own registered decision (k chosen on cases after 2026-12-11T10:59:01Z) is unchanged.

**Counting.** Only cases frozen after 2026-12-12T17:28:49Z count for G; the multiple is written into the results file
at the freeze (`results.zero_growth`). Every case valued before this time is reference only.

**Reference only — not counted** (eligible cases already scored; multiples computed after the fact from each frozen
dcf file, sha256 checked against the results file):

| Case | Price | Zero-growth value | Price / ZGV | Track implied | r | Would pass m = 2.0 / 2.5 / 3.0 | Realized |
|---|---|---|---|---|---|---|---|
| COST-2013 | $117.81 | $42.80 | 2.75× | 5.8% | 10.0% | no / no / yes | 19.0% |
| MCO-2014 | $82.01 | $37.32 | 2.20× | 7.49% | 10.5% | no / yes / yes | 15.3% |
| V-2017 (pre-S1 diagnostic) | $110.82 | $29.89 | 3.71× | 7.5% | 10.5% | no / no / no | 16.9% |
| 600519-2017 (pre-S1 diagnostic) | RMB 400.53 | RMB 163.45 | 2.45× | 7.2% | 11.0% | no / yes / yes | 17.0% |

Read with care: all four are winners, so on these cases the cap can only cost signals (Visa at every level; at
m = 2.0 all four), never prevent a false positive. No trap has reached the price test yet. MCO without bridge items
(net cash only) is $37.56, 2.18×.

Code: `run_backtest.py` `decide_s1g` (G_REGISTERED, G_MS, `s1g_signal`); `value_case` records `zero_growth`; `score`
prints S1 alone and S1 + G for each pair and the decision.

## Amendments 2026-12-13 (registered 02:55:44 UTC, before any further case)

Mike decided these after reviewing the option-cost method note (`option-cost-method-note_2026-12-12.md`). They apply to
every case registered from now on; frozen cases, results files and tally rows are unchanged.

1. **Option cost (OC-1 to OC-6, check D13).** For a fiscal year that began before stock options were expensed (US:
   15 Jun 2005; IFRS: 1 Jan 2005), owner earnings deduct the after-tax option cost from the SFAS 123 / 148 footnote
   (`option_cost_after_tax`, basis "footnote"), an OC-3 fill at the footnote years' average ratio (▲▲), or record
   "no_plan" with a note. The compounder gate's NOPAT (E2, E3, E5, E7) is struck after the same cost. The R0 and R1 growth
   inputs for such years use operating profit after the pre-tax option cost.
2. **A listed subsidiary's minority interest at market.** In the bridge to equity, the non-controlling interest in a
   listed subsidiary is deducted at **minority share × that subsidiary's market capitalisation at the as-of date**
   (dated quote; dated FX fixing where the currencies differ), mirroring D11's market-value treatment of listed stakes
   held. Book value stays the fallback for unlisted minorities, stated as such. Derivation: ULVR-2019 deducted
   Hindustan Unilever's minority at book (€720m), far below its market value.
3. **Adoption bar for S1 and S1 + G.** The selection rules above are unchanged. A k (or k, m) they choose stays
   PROVISIONAL until the counted eligible cases include **at least three winners and at least three traps**, so one
   case cannot decide k; the requirement of two further unvalued cases still applies. `run_backtest.py`
   (`BAR_REGISTERED`, `adoption_bar`) prints the bar with each decision. On the cases counted so far (COST-2013,
   MCO-2014; no eligible trap) the bar is not met: winners 2/3, traps 0/3.

4. **Cases to reach the bar (registered 2026-12-13T03:23:23+00:00, before any of their data was read).**
   - *Tranche A, run first:* the six cases registered on 2026-12-10 and never valued — MSFT-2013, GOOGL-2013,
     600519-2014 (winners), IBM-2011 (trap), V-2013 (winner) and KHC-2017 (trap), at their registered as-of dates.
     Frozen after G and the bar, they count for S1, S1 + G and the bar. V-2013 and KHC-2017 are expected to fail E2 on
     history length (a data limit, reported and not counted).
   - *Tranche B, new traps:* CL-2013 (10-K FY2012), PG-2013 (10-K FY2013), MMM-2018 (10-K FY2017), MDT-2015 (10-K
     FY2015) and 0322-2013 (Tingyi, Annual Report FY2012); as-of = filing + 7 days, the filing date confirmed before any
     figure is read. Reserve: 0151-2013 (Want Want China, Annual Report FY2012), added and reported only if fewer than
     three eligible traps are counted after both tranches.
   - Chosen with knowledge of roughly how each stock did (as before); admission is decided blind.
   - *Division of work:* a separate agent may prepare the evidence pack, the blind scores and the outcome for a case, and
     commit them under `backtest/cases/<ID>/` on a tranche branch, following `backtest/briefs/`. Inputs files,
     validation, valuation, freezing and the tally stay with the valuing agent. A blind scorer opens only that case's
     evidence file and the two rubrics; an outcome is entered only after `results_<ID>.json` with its `frozen_at` is on
     the branch.

Not adopted (stay method notes): measuring the realized return in the hurdle's currency (ULVR 3), like-for-like R1
growth (ULVR 4), incremental ROIC before one-off charges (MCD). Not decided: the Step 3b max-not-sum wording (CSCO 2)
and the evidence-erratum protocol (CSCO 4).

## Decision 2026-12-13 — trial rule (Mike, after Tranche B was scored)

Mike's words: "不再为凑满三个陷阱扩大样本。把 S1 定为 k = 4 的试行规则，只用于 1–2% 的小仓位，以后在实际分析里逐笔记录，有错再改。护城河读法照样要定，因为它决定技能以后怎么打分。"

1. **No further cases** are registered to reach the three-trap bar (reserve 0151-2013 not added). The bar stays printed by
   `run_backtest.py` as a record; it is not met (eligible winners 3/3, eligible traps 1/3).
2. **S1 at k = 4 becomes a live trial rule** (SKILL.md Step 7): ELIGIBLE and implied return ≥ r − 4 → a starter of
   1–2% below the required margin; verdict word, fair value and entry zone unchanged; every firing and near-miss logged
   in `references/s1-trial-log.md`; amended on the first wrong call.
3. **Moat reading** (Mike chose the recommended option): every dimension is scored twice, files-only and full (files +
   general knowledge dated on or before the analysis date). A knowledge point counts only with a dated source; the full
   total sets the class, r, terminal RONIC and E1; the files-only total sets the S1 size (2% if also ≥ 24, else 1%).
   `moat-analysis.md`, "Two readings". Evidence: knowledge lifted winners about 5 points and traps about 2; the files
   alone took no case to 24.
4. G is not adopted (S1 + G stays PROVISIONAL at m = 3.0, winners 1/3): its multiple is printed only.

## Horizon (settled 2026-12-11, before any trap was admitted)

Outcomes are measured **to date**: the latest completed session when the outcome agent enters it, with the holding
period printed beside every result. Reasons: the implied return is a long-horizon return (terminal value included), so
the longest available record is the fair test of it; a fixed 5-year end date would land the 2003 cases in 2008 and score
the crisis, not the business; and all 13 outcomes entered so far were measured this way, so the scorecard stays
comparable. `backtest_cases.json` rule 5 ("5 years where available") was never applied and is amended to match.
Consequences: holding periods are unequal (about 4 to 23 years), so a long-dated case carries more evidence than a
short one; role labels describe why a case was chosen and do not score it — a "trap" that compounded above r + 3 scores
as a miss (FN), and the reserve trigger ("fewer than four traps admitted") counts admitted cases whose to-date return
is below r.

## Cases (added to `backtest_cases.json`)

As-of = annual report + 7 days, the filing date confirmed from the filing before any figure is read. Price = Mike's
actual close on the last trading day before as-of.

| Case | Role | Anchor filing | Why |
|---|---|---|---|
| KO-2003 | wide-moat trap | FY2002 10-K (filed 2003-03-26) | Brand moat; returns below hurdle for a decade |
| MSFT-2003 | wide-moat trap | FY2003 10-K (filed 2003-09-05; as-of 2003-09-12) | Dominant franchise, then a flat decade |
| WMT-2003 | wide-moat trap | FY Jan-2003 10-K (filed 2003-04-15; as-of 2003-04-22) | Scale moat, high ROIC; flat stock |
| PFE-2003 | wide-moat trap | FY2002 10-K (filed 2003-03-27; as-of 2003-04-03) | Pharma moat into a patent cliff |
| NESN-2017 | wide-moat trap, non-US | Annual Report 2016 (published 2017-03-07; as-of 2017-03-14) | Staples moat; CHF |
| DGE-2021 | wide-moat trap, non-US | Annual Report / 20-F 2021 (published 2021-08-05; as-of 2021-08-12) | Spirits moat; GBP |
| COST-2013 | winner | FY Aug-2013 10-K (~Oct 2013) | Wide moat at an ordinary price |
| MCO-2014 | winner | FY2013 10-K (~Feb 2014) | Ratings duopoly |
| ASML-2016 | winner, non-US | FY2015 20-F (~Feb 2016) | Lithography monopoly; EUR |
| RMS-2015 | winner, non-US | FY2014 annual report (~Mar 2015) | Luxury moat; EUR |
| MCD-1999 | reserve trap (added 2026-12-12) | FY1998 10-K (filed 1999-03-31; as-of 1999-04-07) | First reserve |

**Reserves** (added in this order, and reported, if fewer than four traps are admitted by blind scoring): MCD-1999,
JNJ-2004, ULVR-2019, CSCO-2003. **Triggered 2026-12-12**: all six registered traps were screened out.

**Protocol** as in ADDENDUM 2026-12-10 §5: point-in-time sources; blind moat and EQ scoring (EQ gate per SKILL.md
2026-12-11: material = ≤2, composite <24 fires, missing evidence = 3 "unverified"); R0, R1, the track and S1 frozen
together; outcomes entered afterwards by a separate agent.

**Known limits.** The list was chosen knowing roughly how each stock did. Admission is blind, but the role labels are
not. The 2003 cases sit at the start of EDGAR coverage, so a ten-year record may be short for some; a gate failure on
history length is reported as a data limit (PFE-2003 is the first: pooled history after the 2000 Warner-Lambert merger
gives four comparable years). A price series adjusted for a later spin-off is not an actual close (PFE: Yahoo's "raw"
close is divided by 1.054 for the 2020 Viatris spin-off); check every as-of price against a price printed by the issuer.
With a local 10-year yield near or below zero the terminal-growth cap goes to about zero (NESN −0.1%, DGE 0.57%), so the
method cannot value a low-growth business in such a currency above a low single-digit implied return; this is
mechanical, not a finding. A special-charge year at the end of the window sets the incremental organic ROIC, and through the lower-of rule the
RONIC (MCD: 3.7% FY1995→98 on operating income after the $322m 1998 charges; 14.1% average), so the model treats all
growth as value-destroying; flagged for method review, not changed mid-test. Mike's coverage is US and HK; non-US cases are run for the test only (CHF, GBP and EUR added to the
rate table 2026-12-12, backtest use, PR #2; each case applies the formula to its own as-of yields). A market cap computed from the issuer's share count is not a published
figure and does not clear D3 (DGE stays QUALIFIED). Pre-2001 10-K filings on EDGAR are single text files the fetch tool cuts off at
about 53k characters, so balance sheets before 2000 are often out of reach; E2 then fails on history (MCD, JNJ), reported as a
data limit, not a finding. Stock-option cost is not an expense in pre-2006 US earnings (APB 25); owner earnings are not reduced for it, so for a
heavy option user (CSCO-2003: after-tax pro forma cost 37% of nine-month FY2003 profit) the value is overstated and only the EQ
score carries it; flagged for method review. Where the annual report's statement volume is out of the fetch tool's reach (Hermès
2015: document de référence tome 2 from p.157; pre-2008 half-year reports not online), E2 fails on history as a data
limit, as for MCD and JNJ.

## Running tally

| Case | Years | Data | Admitted | Implied (R1) | r | Realized (to date) | Result |
|---|---|---|---|---|---|---|---|
| KO-2003 | 23.7 | VERIFIED | No (E1 trend 2; E6 EQ gate) | 6.5% | 10.5% | 8.0% | not counted (TN under current method) |
| MSFT-2003 | 23.2 | VERIFIED | No (E6 EQ 24 < 28; gate not fired) | 9.1% | 10.0% | 13.0% | not counted (FN, by 0.02 pt) |
| WMT-2003 | 23.6 | VERIFIED | No (E1 moat 23; E2 6/10; E7 FCF 27%) | 7.5% | 10.5% | 8.9% | not counted (TN) |
| PFE-2003 | 23.7 | VERIFIED | No (E2/E3/E5 history; passes E1 24, E6 28) | 8.0% | 10.5% | 2.5% | not counted (TN) |
| NESN-2017 | 9.7 | VERIFIED | No (E1 moat 20; E5 capital shrank) | 3.5% | 9.0% | 4.3% | not counted (TN) |
| DGE-2021 | 5.3 | QUALIFIED (no published cap) | No (E1 moat 23; E3 two >15% falls; E8) | 4.9% | 11.0% | −7.4% | not counted (TN) |
| MCD-1999 (reserve 1) | 27.7 | VERIFIED | No (E1 moat 19, trend 2; E2 4 years; E5; E7 FCF 22%) | 5.3% | 10.5% | 7.8% | not counted (TN) |
| JNJ-2004 (reserve 2) | 22.7 | QUALIFIED (cap does not reconcile) | No (E1 moat 22; E2 4 years; E5; E8) | 10.5% | 10.5% | 8.6% | not counted (TN) |
| ULVR-2019 (reserve 3) | 7.7 | VERIFIED | No (E1 moat 21; E6 EQ 26) | 3.9% | 9.0% | 4.5% | not counted (TN) |
| CSCO-2003 (reserve 4) | 23.2 | VERIFIED | No (E1 moat 22; E2 8 years; E3 FY2001 loss; E4 cyclical; E5; E6 EQ 25) | 5.2% | 12.0% | 8.3% | not counted (TN) |
| COST-2013 (winner) | 13.1 | VERIFIED | **Yes** (moat 24 wide, trend 4; E2 8/10 at the margin; EQ 34) | 7.1% (track 5.8%) | 10.0% | 19.0% | counted: no signal at k = 2, 3, 4 → FN |
| MCO-2014 (winner) | 12.8 | VERIFIED | **Yes** (moat 24 wide, trend 3; E2 10/10, organic capital negative; EQ 32) | 10.1% (track 7.49%) | 10.5% | 15.3% | counted: signal at k = 4 only → TP; FN at k = 2, 3 (k = 3 missed by 0.01 pt) |
| ASML-2016 (winner) | 10.8 | VERIFIED | No (E3 FY2009 loss and three >15% falls; E4 cyclical; moat 27, EQ 29) | 6.5% | 10.5% | 30.2% | not counted (FN) |
| RMS-2015 (winner) | 11.6 | QUALIFIED (FY2014 statements not reached) | No (E2/E5 6 years of organic capital; E8; moat 26, EQ 33) | 5.9% | 8.0% | 12.7% | not counted (FN) |

Traps admitted: 0 of 6 registered (5 were real traps to date; MSFT compounded 13.0%). Reserves triggered: all four (MCD-1999, JNJ-2004, ULVR-2019, CSCO-2003) also screened out (0 of 4); the reserve list is used up. Winners
admitted: 2 of 4 (COST-2013, MCO-2014); ASML failed on its loss year and cyclicality, Hermès on history length (a data
limit). **S1 decision (2026-12-12, `score`): k = 2 FAIL (0/2 winners), k = 3 FAIL (0/2), k = 4 PASS (1/2, MCO; zero false
positives) → S1 PROVISIONAL at k = 4.** It needs at least two further cases not yet valued, and the zero false positives
are vacuous: no trap reached the price test. Two traps (WMT, DGE) missed wide by one moat point; PFE was kept out only by history length.

## Change log
- **2026-12-11** — Registered with Mike's approval ("批准"); ten cases added to `backtest_cases.json`; `decide_s1`
  added to `run_backtest.py` (17 tests pass). First case: KO-2003.
- **2026-12-11** — KO-2003 frozen 12:03 UTC (as-of 2003-04-02; price $40.39 on 2003-04-01; issuer's year-end market
  value $108,328m at $43.84 checks the share count). VERIFIED. Moat 24/30 wide, trend 2; EQ 24/40, gate fires.
  **Not admitted** (E1 trend, E6). Current $14.87 (5.8%), R1 $15.71 (6.5%). Outcome $95.18 + $29.83 dividends, ×2 split
  → 8.0% a year vs r 10.5% → TN. About 20 fetches.
- **2026-12-11 (after freeze, note only)** — Second source for the KO price (takemeback.to, C 40.39); the 41.45
  newspaper figure is the 31 Mar close. Mike's $99.5bn cap uses a post-as-of 10-Q: sanity check only.
- **2026-12-11** — MSFT-2003 frozen 13:39 UTC (as-of 2003-09-12; $27.84). VERIFIED (organic capital negative, ROIC n/m;
  WSJ cap share-count test). Moat 26/30 wide, trend 3; EQ 24/40, gate not fired. **Not admitted** (E6). r 10.0%.
  Current $18.65 (7.5%), R1 $22.66 (9.1%). Outcome $441.60 + $37.45 (incl. $3.00 special) → 13.0% a year → FN.
- **2026-12-11 14:10 UTC** — Horizon settled as to date (Mike chose it; agreed). Rule 5 amended; role-label rule added.
- **2026-12-11** — WMT-2003 frozen 16:34 UTC (as-of 2003-04-22; $54.98). VERIFIED. Moat 23/30 narrow, trend 4;
  EQ 33/40. **Not admitted** (E1, E2 6/10, E7). r 10.5%. Current $19.21 (6.7%), R1 $22.84 (7.5%). Outcome $124.62 +
  $13.22, ×3 split → 8.9% a year → TN.
- **2026-12-11** — PFE-2003 (Mike chose option 1, build despite history limit). First prices were Viatris-adjusted;
  actual $32.48 (▲). Frozen 23:59 UTC. VERIFIED. Moat 24/30 wide, trend 4; EQ 28/40 — first trap to pass E1 and E6.
  **Not admitted**: E2/E3/E5 history (4 pooled years). r 10.5%. Current $19.06 (8.1%), R1 $18.72 (8.0%). Would-be FP at
  k = 3 or 4 had the history existed. Outcome $27.82 + $28.33 + $2.03 Viatris → 2.5% a year → TN.
- **2026-12-12** — Mike re-sent the adjusted PFE prices as "raw"; kept $32.48 (issuer's $30.57 and the published cap
  confirm the 1.054 factor). Either price gives no signal and a TN.
- **2026-12-12** — NESN-2017 (as-of 2017-03-14; CHF 75.90 ▲). CHF added to the rate table (8% floor, tg 1.0%; Mike
  agreed; PR #2). Frozen 08:23 UTC. VERIFIED. Owner earnings CHF 8.1bn after recurring restructuring/impairment. r 9.0%,
  tg −0.1%. Moat 20/30 narrow, trend 3; EQ 28/40. **Not admitted** (E1, E5; E2 passes). Current CHF 30.02 (3.6%), R1
  CHF 29.86 (3.5%). Outcome CHF 87.31 + CHF 27.45 → 4.3% a year vs r 9.0% → TN.
- **2026-12-12** — Mike: keep the registered list ("as long as they are listed in US as ADR, I am ok"; DGE = DEO,
  ASML = Nasdaq, RMS = OTC ADR HESAY, unsponsored). GBP added to the rate table (10.5%, tg 3.5%; UK 10y 5.51% on
  8 Oct 2026, ▲ nearest printed day).
- **2026-12-12** — DGE-2021 frozen 09:11 UTC (as-of 2021-08-12; 3,593.5p ▲; 20-Fs FY2013/15/17/19/21). QUALIFIED: no
  published GBP market cap (Mike's £80.9bn/£83.9bn are computed from the issuer's share counts). r 11.0% (GBP base 9.5%
  from UK 0.57% / US 1.24% end-July 2021, + 1.0 for two >15% falls FY2014 and FY2020, + 0.5 narrow); tg 0.57%.
  Organic ROIC 19-42%, E2 passes. Moat 23/30 narrow, trend 4; EQ 28/40, gate not fired. **Not admitted** (E1, E3, E8).
  Current £5.78 (3.4%), R1 £8.75 (4.9%). Outcome (separate agent): £19.89 on 2026-12-11 (two providers, matching only by
  arithmetic) + £3.97 dividends (11) → −7.4% a year vs r 11.0% → TN. Correction: the FY2021 final (44.59p) went ex on
  26 Aug 2021, not 12 Aug as the price note says (the 11 Aug price is cum-dividend either way; no result changes).
  About 14 fetches.
- **2026-12-12** — All six registered traps screened out; reserves triggered in order. MCD-1999 added (FY1998 10-K filed
  1999-03-31; 2-for-1 split March 1999, before the as-of; as-of 1999-04-07).
- **2026-12-12** — MCD-1999 frozen 09:30 UTC (as-of 1999-04-07; $46.0625 on 6 Apr 1999, two providers via Mike;
  FY1998 and FY1996 10-Ks). VERIFIED: 16 numbers second-read; D3.mcap passes on companiesmarketcap's year-end 1998
  $52.08B at the issuer's printed 38 7/16 (gap 0.09%; Mike's 38.4062 = 38 13/32 is 0.08% low). r 10.5% (USD 10% + 0.5
  narrow; no >15% falls FY1988-98); tg 3.5% (r − 7 binds; US 10y 5.23% March 1999 average). Moat 19/30 narrow, trend 2;
  EQ 30/40, gate not fired. **Not admitted** (E1, E2 only 4 balance-sheet years, E5, E7). Current $4.03 (5.1%), R1
  −$7.25 (5.3%): RONIC 3.7% (see Known limits). Outcome (separate agent): $283.78 on 2026-12-11 (two providers) +
  $86.12 dividends (87; no splits; the 2006 Chipotle exchange offer is a split-off and adds nothing) → 7.8% a year vs
  r 10.5% → TN. Data gap: operating lease commitments not obtained. Correction (after freeze, note only): the inputs
  note says organic ROIC was below 15% in all four years; the validator measures FY1995 at 15.4% (tax basis), so one of
  four — E2 still cannot reach 8 of 10. About 7 fetches. Next reserve: JNJ-2004.
- **2026-12-12** — JNJ-2004 (as-of 2004-03-18; FY2003 10-K filed 2004-03-11; $50.88 on 17 Mar 2004, two providers via Mike;
  issuer's 2003 year-end close $50.62 matches Yahoo raw). Operating profit = EBT + interest expense − interest income (no
  operating line printed; IPR&D kept, recurring in 7 of 11 years). Balance sheets 2000-03 only (organic ROIC 45-77%). First
  frozen 11:09:52 UTC; R1 was built with a 1-year window over 2-year segment data (FY2001→03), doubling segment CAGRs (cap
  hid most of it). **Corrected before any outcome existed and re-frozen 11:10:17 UTC** (R1 g1 15.0% → 14.15%). The bare
  `--refreeze` re-valued every READY case and overwrote all 19 freeze times (values unchanged); every results file was
  restored from the saved copies (local out/ and project claude/backtest_*_results.json), the scorecard re-run identical,
  and `run_backtest.py` changed: `--refreeze=<ID>` names cases and refuses any case with an outcome (56 tests pass).
  QUALIFIED: companiesmarketcap's year-end 2003 $153.32B is 2.0% above the issuer's count × $50.62 with no reconciling item;
  the 10-K cover's ~$153bn is non-affiliate stock at an unstated June 2003 price. r 10.5% (narrow); tg 3.5%. Moat 22/30
  narrow, trend 4; EQ 30/40, gate not fired. **Not admitted** (E1, E2 4 years, E5, E8). Current $37.47 (9.1%), R1 $45.08
  (10.5%). Outcome (separate agent, entered 11:14:30 UTC): $258.48 on 2026-12-11 (Longbridge, Motley Fool) + $70.44
  dividends (91; no splits; the 2023 Kenvue exchange offer was voluntary and adds nothing; J&J's remaining Kenvue stake
  went to a debt-for-equity exchange in 2024, not to holders) → 8.6% a year vs r 10.5% → TN. About 12 fetches.
  Next reserve: ULVR-2019 (needs a EUR rate row; Unilever reports in EUR, ULVR trades in GBP).
- **2026-12-12** — EUR row added to the rate table (backtest use, PR #2) with Mike's approval ("Yes, add the EUR row"):
  r = 10% + (Bund 10y − US 10y), floor 8%. ULVR-2019 applies it to its own as-of yields (Bund 0.08%, US 2.60% on
  15 Mar 2019 → 7.5% → floor 8.0%; tg cap min(r − 7, 0.08%) = 0.08%), not the 2026 table's 1.0%.
- **2026-12-12** — ULVR-2019 (as-of 2019-03-18; ARA/20-F 2018 published 2019-03-11). Valued on group figures per combined
  share unit (dual PLC/NV until 2020). Price 4,254p on 15 Mar 2019 (Mike: actual traded close; vendor series restate all
  pre-2025 prices by about ×1.06933 for the Dec 2025 Magnum demerger and 8-for-9 consolidation, so the raw vendor 4,548.93p
  overstates by about 6.9%; cross-checked against the 31 Dec 2018 close 4,109p and the issuer's −0.42% 2018 move) → €49.80
  at the ECB rate 0.85415. Ten years FY2009-18 from the results releases (6-K); operating profit after restructuring,
  before disposal gains and one-offs. Organic ROIC 75-128%, no operating-profit fall over 15%. Published cap €121,850m
  (Unilever Charts 2018) reconciles within 3.2% after the GBP move from year end (NOTE). VERIFIED. Blind scores: moat 21/30
  narrow (files only 18), trend 4; EQ 26/40 (class 1 = 2: the €4.3bn Spreads gain and restructuring every year left out of
  "underlying"), gate not fired. r 9.0% (narrow +0.5, net debt/EBITDA 2.08× +0.5). **Not admitted** (E1 moat 21 < 24, E6
  EQ 26 < 28). Frozen 12:30:52 UTC. Current €18.40 (implied 4.4%), R1 €16.69 (3.9%; R1 g1 0 because Foods &
  Refreshment revenue fell 4.3% a year FY2015-18, partly the Spreads sale). Outcome (separate agent, entered 12:35:37 UTC):
  per original share, 5,098p × 8/9 + 0.2 Magnum (TMICC) at 1,588.5p = £48.49 on 2026-12-11, plus £11.40 dividends (31; the
  4 after the consolidation × 8/9; fractions treated as held) → 4.5% a year in GBP vs r 9.0% → TN. About 25 fetches.
  Data gaps: JV/associate carrying value, the 2016-17 impairment split in D&A, gross capex and the PLC/NV split were beyond
  what the fetch tool returns. Method notes (flagged, not changed mid-test): (1) the EUR rate ignores that 58% of
  turnover was in emerging markets; (2) non-controlling interests are deducted at book (€720m), far below the market value of
  the Hindustan Unilever minority; (3) the outcome is a GBP return scored against a EUR hurdle (the GBP/EUR move over the period
  is not measured here; the rule should state which currency the outcome is in); (4) R1 counts a disposal as
  lost growth. Next reserve: CSCO-2003.
- **2026-12-12** — CSCO-2003 (reserve 4, the last; as-of 2003-09-17; 10-K FY2003 filed 2003-09-10, accession
  0001193125-03-047374). Price $21.29, the raw Nasdaq close on 16 Sep 2003 (Mike: Yahoo raw and stockspricehistory agree to
  the cent; Yahoo's adjusted close 13.5977 is dividend-adjusted by 0.63869 and was not used; last split ex 2000-03-23).
  Ten years FY1994-2003 of income and cash flow, balance sheets FY1996-2003 only (FY2001 10-K changed the theater basis, and
  pre-2001 filings are cut off by the fetch tool). Operating profit as reported: IPR&D and amortization kept (JNJ convention),
  FY2001 restructuring 1,170 and inventory write-down 2,062 net kept (MCD convention), so FY2001 is an operating loss of
  2,004. Organic invested capital negative from FY1999 (deferred revenue and accruals exceed operating assets).
  meta.cyclical true (network-equipment spending cycle; revenue −15% in FY2002): owner earnings $2,094m on a 7-year margin
  base FY1997-2003 (Greenwald maintenance capex, per-year reported tax rates). Published year-end 2002 cap $95.15bn struck at
  $13.10 is 3.65% above the July 2003 count, explained by the 424m-share FY2003 buyback (NOTE). VERIFIED. Blind scores: moat
  22/30 narrow (files only 16), trend 3; EQ 25/40 (class 5 = 2: option cost), gate not fired. r 12.0% (10% + loss year 2.0,
  capped); tg 4.45% (August 2003 US 10-year, below r − 7; above the 3.0% table cap, warning as before). **Not admitted**
  (E1, E2 8 years, E3 loss year, E4 cyclical, E5, E6). Frozen 13:06:33 UTC. Current $6.57 (implied 6.0%; R0 g1 9.36%
  from half the 18.7% FY1998-03 operating-profit CAGR), R1 $5.45 (5.2%; R1 g1 0, theater sales fell 6-11% a year FY2001-03).
  Fair value includes $20.7bn net cash ($2.91 a share). Outcome (separate agent): $117.58 on 2026-12-11 (Twelve Data, Yahoo
  AU) + $18.38 dividends (63, from 2011) → 8.3% a year vs r 12.0% → TN. About 20 fetches. Method notes (flagged, not
  changed mid-test): (1) excluding the FY2001 charges, operating profit would be about 1,228, still one fall over 15%, so
  E3 would pass but E2 (8 years) and E4 still fail; (2) the 12% rate stacks a loss-year add-on and a cyclical add-on on the
  same downturn (capped at 2.0 here); (3) option cost is not deducted from owner earnings (Known limits); (4) the evidence
  file's note on a second option series was corrected after blind scoring (the scorer had flagged it and not used it).
  **Reserves used up.** S1 result: no trap and no winner was admitted, so S1 is not shown at any k (k = 2, 3, 4 all FAIL on
  zero counted eligible cases); the compounder track decision stays DO NOT ADOPT and R1 NOT YET SHOWN. All 14 traps failed
  eligibility (A2 PASS, no false positive), but the gate admitted no miss either (A4 FAIL).
- **2026-12-12 (correction)** — The line above ("S1 is not shown at any k") is premature. S1 has **zero counted cases so
  far**: no trap reached the price test, and the four winners registered on 2026-12-11 (COST-2013, MCO-2014, ASML-2016,
  RMS-2015) are still PENDING_DATA. They are part of the registered test and are now being run, in the registered order
  of the table above. Even if they signal, the trap side of S1 is untested (no trap passed eligibility), so any pass is
  provisional and must still hold on at least two further cases not yet valued.

- **2026-12-12** — The four registered winners, run under the same protocol. Filing dates from the filings (registration
  had guessed Hermès in March; the document de référence 2014 was filed with the AMF on 16 April 2015): COST as-of
  2013-10-23 ($117.81 on 22 Oct), MCO 2014-03-06 ($82.01 on 5 Mar), ASML 2016-02-12 (EUR 72.06 on 11 Feb, Euronext
  Amsterdam), RMS 2015-04-23 (EUR 338.95 on 22 Apr, Euronext Paris); actual closes and fiscal-year-end closes from Mike, each
  checked against a second series or an issuer figure (ASML: own buyback average EUR 74.86 that week; RMS: Digrin
  ex-dividend closes). Evidence and inputs by four separate agents; blind scoring by four further agents (evidence file,
  rubric, pre-cutoff knowledge only): moat 24 / 24 / 27 / 26, all wide (files only 20 / 17 / 22 / 19), trend 4 / 3 / 4 / 4;
  EQ 34 / 32 / 29 / 33, no gate. Wide moat adds nothing to r; terminal RONIC r + 4. MCO's published cap: the 10-K cover's
  non-affiliate value was struck on another count and price (31% CONFLICT), replaced by the year-end 2013 provider cap
  $16.78bn struck at Mike's $78.47 close. All four frozen 15:00:30-31 UTC with R1 and the track.
  COST: VERIFIED, ELIGIBLE (E2 8 of 10 at 15%, FY2007 14.8% and FY2009 13.8% the two misses). r 10.0%, tg 2.60%. Current
  $48.26 (5.8%), track 5.8%, R1 $59.53 (7.1%; R1 g1 11.95% includes the Mexico consolidation step, like-for-like 9.18%
  recorded, not used). Outcome $1,048.88 + $107.21 dividends (58, five specials incl. $30 ex 24 Nov 2026) → 19.0% a year →
  FN at every k.
  MCO: VERIFIED, ELIGIBLE (organic capital negative every year; RONIC at the 60% cap). r 10.5% (one fall, FY2008). Current
  $46.85 (7.49%), R1 $68.72 (10.1%). Outcome $474.99 + $30.84 (51) → 15.3% a year → TP at k = 4 (r − k = 6.5% ≤ 7.49%);
  FN at k = 3 (needs 7.5%).
  ASML: VERIFIED (provider cap 3.4% above the count, unreconciled NOTE; JNJ was QUALIFIED on a similar gap, which would
  not change the result). Not eligible (E3, E4). r 10.5% (capped). Current EUR 32.36 (4.7%), R1 6.5%. Outcome EUR
  1,214.80 + 45.96 (28) → 30.2% a year → FN.
  RMS: QUALIFIED. FY2014 tome 2 (statements) and the FY2004-07 balance sheets could not be reached, so organic capital has
  six years (FY2008-13); E2, E5 and E8 fail on data. Net cash corrected to EUR 1,295m (template definition, after the March
  2015 interim dividend). r 8.0% (EUR floor), tg 0.09%. Current EUR 190.16 (5.2%), R1 5.9%. Outcome EUR 1,230.00 + 126.30
  (27, four exceptional) → 12.7% a year → FN.
  **S1 decision: PROVISIONAL at k = 4** (k = 2, 3 FAIL). Compounder track still DO NOT ADOPT (A4: the track recovers none
  of the misses), R1 NOT YET SHOWN. 64 tests pass. Method notes (flagged, not changed): (1) the pass rests on one winner
  that cleared by 1 point at k = 4 and missed k = 3 by 0.01 pt; (2) no trap has reached the price test, so the
  false-positive side is untested; PFE-2003 would have been a false positive at k = 3 or 4 had its history existed;
  (3) Hermès's implied return 5.2% is within 3 points of its 8.0% rate, so had its organic-capital history been reachable
  and E2 passed, it would have signalled at k = 3 and 4 (a would-be TP lost to a data limit; not counted); (4) both eligible winners compounded 15-19% a year against
  track implied returns of 5.8-7.5%: the method's growth assumptions sit well below what these businesses delivered.
- **2026-12-12 17:28:49 UTC** — **G (growth-premium cap) registered** with Mike's agreement (17:25 UTC, "可以，三档都登记"):
  S1 may signal only if price ≤ m × zero-growth value at full r, m ∈ {2.0, 2.5, 3.0}; largest passing k first, then
  the largest passing m; only cases frozen after this time count. `decide_s1g` added to `run_backtest.py`, and
  `value_case` now records the multiple at the freeze (no frozen result changed; 67 tests pass). Reference multiples,
  not counted: COST 2.75×, MCO 2.20×, Visa 3.71×, Moutai 2.45×.
- **2026-12-13 02:55:44 UTC** — **Amendments registered** with Mike's decisions on the option-cost method note: option cost
  (OC-1 to OC-6, D13) and a listed subsidiary's minority interest at market apply to cases registered from now on;
  adoption bar for S1 and S1 + G (at least three counted eligible winners and three eligible traps). `validate_inputs.py`
  D13, `compounder_track.py` NOPAT basis, `run_backtest.py` `adoption_bar`; 104 script and 68 backtest tests pass. No
  frozen result changed. Current reading: S1 PROVISIONAL at k = 4, bar not met (winners 2/3, traps 0/3).
- **2026-12-13T03:23:23+00:00** — **Tranche A order and Tranche B registered** with Mike's approval (name list agreed; Want Want China
  replaces China Mobile as the reserve, on the second agent's suggestion): Tranche A = the six unvalued 2026-12-10 cases;
  Tranche B = CL-2013, PG-2013, MMM-2018, MDT-2015, 0322-2013; reserve 0151-2013. Added to `backtest_cases.json`
  (`s1g_tranche_b`). Briefs for the evidence, blind-scoring and outcome agents in `backtest/briefs/`.
- **2026-12-13** — **Tranche A frozen and scored** (PR #6, merged): 600519-2014 VERIFIED, ELIGIBLE, current and track TP
  (MoS 36.3%, implied 17.95%; realized 23.5% a year); MSFT-2013, GOOGL-2013 and V-2013 not eligible (FN); IBM-2011 and
  KHC-2017 not eligible (TN). No eligible trap. S1 PROVISIONAL at k = 4; bar winners 3/3, traps 0/3.
- **2026-12-13** — **Tranche B frozen** (branch `backtest/tranche-b`). PG-2013 and 0322-2013 first frozen QUALIFIED,
  then re-frozen at 11:16Z with Mike's approval, before any Tranche B outcome existed, with published year-end caps (the
  COST/MCO method); CL-2013 and MMM-2018 frozen in the same run; MDT-2015 left as frozen (its only pre-as-of year end
  predates the Covidien shares). Listed minorities at market: Colgate-Palmolive India 49% (US$1.6bn), 3M India 25%
  (US$0.9bn). **CL-2013: VERIFIED, ELIGIBLE** (moat 24 wide, files only 20, trend 3; EQ 30): current $45.78 vs $114.46,
  implied return 6.07% vs r − 4 = 6.5% → no signal at any k; G multiple 3.05×. PG, MMM, MDT, 0322 not eligible (E1).
- **2026-12-13** — **Tranche B outcomes** (separate agent, entered 11:29-11:31Z, after the freeze): CL 5.6% a year, PG 7.6%,
  MMM 0.9% (with 0.25 Solventum per share), MDT 4.2%, 0322 0.5% (HKD) → all TN. CL is the first counted eligible trap and S1
  rejected it (TN at k = 2, 3, 4). Decisions: S1 PROVISIONAL at k = 4 (winners 3/3, traps 1/3); S1 + G PROVISIONAL at
  k = 4, m = 3.0 (winners 1/3, traps 1/3); compounder track DO NOT ADOPT (0 of 13 misses recovered); R1 NOT YET SHOWN.
- **2026-12-13** — **Trial decision** (section "Decision 2026-12-13" above): S1 at k = 4 adopted as a 1–2% trial rule in
  SKILL.md Step 7, moat two-reading rule in `moat-analysis.md`, log `references/s1-trial-log.md`; no further cases.
