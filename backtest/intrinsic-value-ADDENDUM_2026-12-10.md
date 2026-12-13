# intrinsic-value.md — ADDENDUM 2026-12-10: the Compounder Track / 复利型企业通道

> **Status: BACKTESTED 2026-12-10, NOT ADOPTED (A4/B3 FAILED), SHADOW ONLY · NOT BINDING.** The 11-case
> backtest (change-log entry (q); `claude/backtest_scorecard_2026-12-10.md`) passed A1–A3 and B1–B2 but
> recovered none of the current method's misses (A4: 0 of 5; B3: 0 of 4), so neither the compounder
> track nor the R1 growth rule is adopted. Nothing in this addendum may move a verdict, conviction, fair
> value or entry zone. An eligible name may still print the track **beside** the current method as a
> cross-check. Any revision is a new proposal, tested on cases not yet valued. Where this file and
> SKILL.md or intrinsic-value.md disagree, they win.
>
> Code: `compounder_track.py` (new), `validate_inputs.py` (check D12, informational), `run_backtest.py`
> (new), tests `test_compounder_track.py` (26) and `test_run_backtest.py` (8), all passing.
> Copy all of them into ONE directory with `scenario_dcf.py`.

---

## 1. Why / 问题

The current method (2026-11-10) is honest about the cost of growth but treats every business as if
its advantage ends at year 10. Three rules compound for long-moat businesses:

| Rule | Effect on a long-moat compounder |
|---|---|
| Fixed 10-year explicit period; growth cut 30–50% from year 6 | A 25-year moat is valued close to an 8-year one; moat class changes only terminal RONIC (≤ r+4) and the rate add-on (0–1 point) |
| Fair value = lower of Base and probability-weighted | The right tail, which is where a compounder's value is, is never paid for |
| Verdicts struck on margin of safety only; implied return is printed but unused | A price offering several points above the hurdle can still be WATCHLIST |

Evidence in the book on 2026-12-10: of 75 names, 2 BUY, 13 ACCUMULATE and 44 WATCHLIST.
Alphabet's entry (≤ $153) sits 43% below its 52-week low. Five names show an implied return at
least 2 points above their hurdle yet are rated WATCHLIST or HOLD: Tencent, CATL, Ping An, TME and
FTA. Some of these have other reasons (QUALIFIED data, financials).

**What is not the problem.** For a long-duration asset, a 25% discount adds only about
0.29 ÷ duration to the annual return (≈1–1.5 points), so the 25% margin of safety is not the main
brake. The brake is the truncated fair value it is struck on. Expensing stock compensation, the
reinvestment charge, the data gate and mid-cycle bases are honesty, not conservatism, and are
unchanged.

---

## 2. Eligibility gate — validator check D12 / 资格门槛

The track exists only for names that earn it from filed data. D12 runs when
`meta.compounder_candidate` is true. It is **informational**: it reports SKIP or FLAG and never
changes VERIFIED / QUALIFIED / UNRESOLVED (tested against the inputs template). Every condition fails
closed if a field is missing.

| # | Condition | Read from | Why |
|---|---|---|---|
| E1 | Moat **≥ 24/30** on the moat-analysis.md card, **trend dimension ≥ 3**, scored on evidence dated on or before the analysis date | `meta.moat_score`, `meta.moat_trend`, `meta.moat_scored_on` (live) or `meta.moat_evidence_cutoff` (backtest) | Wide and not eroding. Alphabet (25/30, trend 2) fails here today |
| E2 | Organic ROIC (NOPAT ÷ invested capital **excluding goodwill and acquired intangibles**) ≥ **currency base rate + 5 points** in **≥ 8 of the last 10** usable years | `statements.years[].invested_capital_organic`, `op_profit`, component tax rate | The moat shows up in returns, persistently |
| E3 | Last 10 years: **no operating-loss year**, at most **one** fall in operating profit of more than 15% | `statements.years[].op_profit` | Predictability; matches Step 3b variability ≤ +0.5 |
| E4 | `meta.cyclical` stated **false** | `meta.cyclical` | Cyclicals use mid-cycle; a long runway on a peak is the ZTT error |
| E5 | **Incremental** organic ROIC over the same 10 years ≥ the E2 hurdle | first and last year of the window | Proven reinvestment, not just a high return on old capital |
| E6 | Earnings quality **≥ 28/40** and the Step 3.5 gate **not fired** | `meta.eq_score`, `meta.eq_gate_fired` | Trustworthy inputs before extending the horizon |
| E7 | **Self-funding:** last 3 years' free cash flow ≥ 50% of NOPAT, latest year positive | `ocf`, `capex`, `op_profit` | A capex surge with unknown returns is not a compounder yet (Alphabet 2026) |
| E8 | Data status **VERIFIED** | validator status | QUALIFIED data never gets a longer runway |

**Advantage period (CAP).** CAP = the number of consecutive most-recent years in which organic
ROIC met the E2 hurdle, **floored at 10 and capped at 20**. This is the Lindy rule: assume the
advantage lasts as long ahead as it has demonstrably lasted. A longer record needs older annual
reports read into `statements.years`, under the same basis rules (D8).

New inputs-file fields (`meta`): `compounder_candidate`, `moat_score`, `moat_trend`,
`moat_scored_on`, `eq_score`, `eq_gate_fired`, optionally `cash_flow_currency`; backtests also use
`moat_evidence_cutoff` and `blind_scoring`. Statement rows need `invested_capital_organic`. These are
added to `data-inputs.md` only on adoption.

---

## 3. What changes for an eligible name / 估值变化

| # | Change | Rule |
|---|---|---|
| C1 | **Explicit period = CAP years** | Years 1–10 are unchanged (g1, g2, RONIC). From year 11, growth fades in a straight line from g2 to terminal growth, and RONIC from the years 1–10 figure to the terminal RONIC; both are reached in year CAP. The terminal value starts after year CAP. At CAP = 10 the arithmetic equals `scenario_dcf.enterprise_parts` exactly (tested) |
| C2 | **Fair value = probability-weighted** | Allowed only with Bull probability ≤ 20% and every g1 ≤ 15%; otherwise the script stops. The lower-of figure on the CAP path is printed beside it |
| C3 | **Second buy signal** | Implied return at the current price (Base, CAP path) ≥ **r + 2 points** qualifies for **ACCUMULATE**. **BUY** still needs the full 25% margin of safety on the track's fair value |

**Unchanged:** the discount rate (currency table + Step 3b), terminal-growth caps, terminal RONIC caps
(r / r+2 / r+4), the RONIC house cap of 60%, operating owner earnings, stock compensation expensed,
the reinvestment charge, the data gate, the 25% margin of safety, position caps, and financials
(banks and insurers keep residual income with the fade ladder: that ladder already is their
advantage-period lever).

**Size of the effect.** On a synthetic wide-moat case (RONIC 30%, terminal RONIC 14%, base g 10% → 7%
→ 3%, CAP 18) the track adds **about 7%** to fair value: +$11.43 from C1. C2 adds nothing there,
because the Disruption and Bear cases pull the weighted value below Base. The track is deliberately
moderate; §5 decides whether it is enough.

Every run prints a step table: current method → + C1 → + C2.

---

## 4. Reporting in shadow mode / 影子模式下的呈现

- Run `compounder_track.py` on the same input file as `scenario_dcf.py`. A validated run needs D12
  ELIGIBLE in the validation file, and the CAP comes from there (typing `cap_years` is refused).
- The Markdown report adds one block after the valuation: **"Compounder track (shadow) / 复利通道（影子）"**,
  with eligibility E1–E8, CAP, the step table, the track's fair value, margin of safety and implied
  return, and both signals.
- The headline fair value, margin of safety, entry zone, verdict and command-center row stay on the
  current method. A note may add `ct:<fair value>` so shadow results can be collected.

---

## 5. Backtest and adoption criteria / 回测与采纳标准

**Design.** Twelve point-in-time cases (`backtest_cases.json`): six compounders the current method
may have missed, and six "moat" stories that failed. Three are non-US.

| Winners (as-of) | Traps (as-of) |
|---|---|
| AAPL 2016-05-16 · MSFT 2013-08-30 · GOOGL 2013-02-15 · V 2013-11-25 · Moutai 2014-03-31 · Tencent 2022-10-31 | IBM 2011-11-14 · KHC 2017-02-24 · INTC 2020-01-24 · NKE 2021-07-23 · EL 2022-08-26 · Hengan 2018-03-20 |

**Anti-hindsight rules (enforced by `run_backtest.py`):**
1. The inputs file uses only documents published on or before the as-of date (`sources[].published`).
   A later source, or a price dated after as-of, stops the case.
2. Moat /30 and EQ /40 are scored **blind**, by an agent given the as-of filings and nothing later
   (`meta.blind_scoring: true`, `meta.moat_evidence_cutoff` = as-of).
3. Scenarios are written before any outcome is seen. `value` freezes `results_<id>.json` with a
   timestamp and input hashes. Outcomes go in `outcomes.json` afterwards, ideally entered by a
   different agent. An outcome entered before the freeze is rejected.
4. Outcome: total return over 5 years (shorter only where time has not yet passed, e.g. Tencent 2022),
   with dividends and splits included.

**Mechanical inputs (fixed 2026-12-10, before any case data was read).** The person running the
backtest already knows roughly how each stock did, so no case input is a judgement. Every case uses
the same formulas on pre-as-of data:

| Input | Rule |
|---|---|
| Owner earnings | `method: margin`: latest revenue × 3-year average operating owner-earnings margin. Operating profit excludes "other gains/losses", interest income and share of associates. Maintenance capex = Greenwald (capex − net fixed assets ÷ revenue × revenue growth), floored at depreciation of PP&E. Tax: 3-year average effective rate on operating profit |
| Base growth | g1 = min(15%, ½ × 5-year CAGR of that operating profit to the latest full year), floored at 0; g2 = 0.6 × g1; tg = the currency cap at as-of |
| Bear / Bull | Bear g1 = max(0, g1 − 5 points), Bull g1 = min(15%, g1 + 3 points); g2 = 0.6 × g1 in each; Bear tg = tg − 1 point (floor 0) |
| Disruption | g1 0, g2 −2%, tg 0, owner earnings × 0.8 |
| Probabilities | Disruption 10 / Bear 25 / Base 50 / Bull 15 |
| RONIC | The lower of average and incremental organic ROIC over the last 5 years, capped at 60%. Terminal RONIC r / r+2 / r+4 by the **blind** moat class |
| Discount rate | The house formula at as-of yields: 10% + (local 10-year − US 10-year), rounded to 0.5, floor 8%; plus Step 3b from the case's own data. Terminal growth ≤ r − 7 points and ≤ the local yield |
| Organic invested capital | PP&E + construction in progress + right-of-use and land-use assets + investment property + intangible assets other than goodwill + trade and other receivables + inventories + prepayments − trade payables − other payables and accruals − deferred revenue and contract liabilities − current tax payable. Investments, cash and goodwill are excluded. For issuers whose intangibles are mostly licensed content rather than acquired, they stay in; this is stated per case |

**§5b — Second growth rule R1, run beside R0 (recorded 2026-12-10, after the AAPL-2019 miss and BEFORE any further
case was valued).** R0 above halves the trailing growth; that haircut is a backtest device, not part of intrinsic-value.md,
whose Step 2 builds growth from drivers, checks it against 5-year operating-profit growth and caps it at 15%. R1 is that
rule made mechanical (`growth_rules.py`, 9 tests):

| Input | R1 rule |
|---|---|
| Driver growth | Σ over filed segments of weight × clip(3-year revenue CAGR, −10%, +25%). Weight = the segment's share of operating profit if filed, else of gross profit, else of revenue; a loss-making segment gets 0 |
| Base g1 | clip(driver growth, 0, min(15%, max(5-year operating-profit CAGR, 0) + 5 points)). No halving |
| Everything else | as R0: g2 = 0.6 × g1; Bear −5 points; Bull +3 (cap 15%); Disruption unchanged; probabilities 10/25/50/15; same rate, RONIC, owner earnings and bridge |
| Buybacks | not added to growth: the DCF already values all cash to current owners |

Each case's dcf file carries `scenarios_R1` (with the segment data and its sources in `growth_R1`), and `run_backtest.py value`
values R0 and R1 at the same freeze. **R1 adoption (B1–B3):** at least 8 cases valued under R1 before their outcome, 3 of them
traps; no false positive that R0 avoided; R1 recovers at least half of R0's misses among those cases. R1 figures for the three
cases already scored are diagnostics only, marked "post-outcome, not counted". The danger R1 carries is plain: a more generous
growth rule is what buys Estée Lauder in 2022 or Nike in 2021, which is why the traps decide it.

**Scoring.** A signal is BUY or ACCUMULATE: for the current method, 25% margin of safety (+10 if
QUALIFIED); for the track, C2 or C3. A name gated out by D12 keeps the current-method signal. The
realized total-return CAGR is compared with the case's hurdle r:
- TP: signal, CAGR ≥ r.
- FP: signal, CAGR < r.
- FN (a miss): no signal, CAGR ≥ r + 3 points.
- TN: otherwise.

**Adoption criteria (all four must pass):**

| # | Criterion |
|---|---|
| A1 | Sample: ≥ 10 scored cases, ≥ 4 traps, ≥ 2 non-US |
| A2 | **The gate does the work:** ≥ 60% of traps fail eligibility |
| A3 | **No new false positive:** zero cases where the track signals and the current method did not, with CAGR < r |
| A4 | **Recovers misses:** the track turns ≥ 50% of the current method's misses into true positives |

Pass all four → `run_backtest.py score` prints "ADOPT (recommend to Mike)" and the decision is Mike's.
Fail → the track stays in shadow, and the failing criterion says what to revise (the gate, the CAP rule
or C2/C3). Revisions are re-tested on the same cases plus at least two new ones, so the rule is not
fitted to twelve names.

**Data plan.** About 4 fetches per case (two annual reports five years apart for the 10-year
series, the interim report nearest the as-of date, and SEC XBRL company facts where available):
roughly 50 fetches for all 12 cases. Every case is built through the normal inputs file, validated
and second-read. Organic invested capital (excluding goodwill) is the one new line per year. Case
status moves PENDING_DATA → READY.

---

## 6. Who could qualify today / 当前覆盖池中的候选

Moat ≥ 24/30 on the current card, from the command center (2026-12-10):

| Name | Moat | Likely D12 result | Note |
|---|---|---|---|
| Kweichow Moutai #52 | 27/30 | Plausible — E1 depends on trend score; E3 and E7 look clear | Strongest candidate for a first live shadow run |
| Microsoft #69 | 26/30 | Uncertain — E7 (capex surge vs free cash flow) | |
| AIA #55 | 26/30 | Out of scope (insurer: residual income) | |
| Alphabet #11 | 25/30 | **Fails** E1 (trend 2 ▼) and very likely E7 (Q3 2026 FCF negative) | The October finding stands |
| HSBC #56 | 24/30 | Out of scope (bank) | |
| Royal Caribbean #62 | 24/30 | **Fails** E3 (2020–22 operating losses) | |
| CATL #30 | 21/30 (was 24) | Fails E1, E4 | |

Many older rows (e.g. Tencent, TSMC, Meta, Amazon, Berkshire, ServiceNow, NetEase) carry no /30 score
in the command center. Each is scored on the card at its next refresh before D12 can run.

---

## 7. Known limits / 已知局限

1. **Hindsight in the moat score** is the largest risk to the backtest. Blind scoring reduces it but
   does not remove it; the case list itself was chosen knowing the outcomes.
2. **Twelve cases is a small sample.** The criteria are set to reject a rule that merely adds
   optimism (A3 is strict), not to prove one.
3. **The CAP rule is a house calibration** (Lindy, 10–20). It is an input the backtest tests, not
   a finding.
4. **Terminal caps are unchanged on purpose.** If the backtest shows the track still misses the
   winners, the next candidate lever is the terminal RONIC spread for wide moats (r+4). That would
   be a separate proposal, tested the same way.

## Change log
- **2026-12-10 (q)** — **1044-2018 (Hengan, trap, non-US, as of 2018-04-19) scored: true negative under every rule — and with it both
  samples are complete. The track fails adoption on A4 alone; R1 fails on B3 alone.** FY2017 annual report published 2018-04-12 (company's
  2018 ESG report; results announced 2018-03-22); the manifest's placeholder 2018-03-20 preceded the results and was replaced before any data
  was read. Price **HK$75.20** (18 Apr close, Mike: East Money unadjusted and Yahoo agree); his HK$90.71bn cap is user-derived from 1,206.19m
  shares (31 Mar 2018) vs 1,205.91m filed at 31 Dec 2017 (+0.02%). Data **VERIFIED**; ~25 fetches (guide 16: each annual report needed two
  to three part-reads).
  - Mechanical treatments recorded before valuation: FY2008-14 were presented in HK$ and are translated at the official annual-average
    RMB/HKD rates (balance sheets too; ratios unaffected); FY2015 onward is the company's RMB restatement excluding the Qinqin food business
    (spun off by distribution in specie, July 2016). Operating profit excludes "other income and other gains" — RMB 1.16bn in FY2017, incl.
    recurring government grants (0.48bn) and deposit interest (0.41bn) — per §5, which also lifts the tax rate on operating profit to 27.9%.
    Price converted at the CFETS HKD fixing of 3 Apr 2018 (80.058; the latest HKD fixing read, ~0.1% from 18 Apr).
  - Blind scores: moat **14/30 (none; trend 2)**, identical on the files alone; EQ 31/40, gate not fired at either threshold. The scorer
    notes the EQ rubric has no missing-evidence rule: with the moat rubric's rule applied, classes 5 and 6 fall to 2, EQ 27, and the gate
    fires at ≤3 but not at ≤2 — a further data point for Mike's open threshold decision. Gated out on E1.
  - Rate **11.5%** (10% + China 10-year 3.50% − US 2.87% = 10.6% → 10.5%; variability 0; no moat +1.0); tg 3.50%. Owner earnings RMB 3.03bn;
    RONIC 18.6% (incremental; 5-year average 21.2%). R0 and R1 frozen together at 17:07:03 UTC; outcome entered 17:10:45 UTC by a separate
    agent: HK$75.20 → HK$21.60 (2026-12-10, two sources) plus HK$18.45 of dividends (18, company HK$ equivalents), no split =
    **−7.0% a year over 8.6 years** vs 11.5%.
  - R0: g1 1.95% (half of the FY2012-17 CAGR 3.9%), fair value **RMB 23.89 ≈ HK$29.8**, MoS −152%, implied return 6.3% → **TN**.
  - R1: driver growth 4.60% (2-year segment window FY2015-17: napkins +6.2%/yr at 77% of contribution, diapers −9.7%), fair value
    **RMB 24.99**, implied return 6.8% → **TN** (counted).
  - **Final tally (11 scored):** winners 2 TP / 5 FN; traps 4 TN. No false positive under any rule.
    - Track: A1 PASS (11 cases, 4 traps, 3 non-US), A2 PASS (4/4 traps gated out), A3 PASS, **A4 FAIL (0 of 5 misses recovered)** →
      **DO NOT ADOPT**; stays in shadow.
    - R1: B1 PASS (8 counted, 4 traps), B2 PASS, **B3 FAIL (0 of 4 R0 misses recovered)** → not adopted.
  - Reading: both proposals are safe (no trap came near a signal under any rule) and both are useless at the prices tested: every
    steady-state winner was priced at 2-3× the method's fair value, and neither a longer advantage period, a weighted fair value, nor
    driver-based growth closes a gap that size. The answer to the original question: the method is conservative by construction at a
    10-11.5% hurdle with a 15% growth cap and a 10-year fade — it buys great businesses only at panic prices (Tencent 2022, Apple 2016)
    and passes on them at ordinary prices. Any further revision (the §7 lever: terminal RONIC spread for wide moats, or normalised owner
    earnings) is a new proposal, to be tested on cases not yet valued.
- **2026-12-10 (p)** — **600519-2017 (steady winner, non-US, as of 2017-04-22) scored: the second case the track admitted, and the fifth
  miss, under every rule.** FY2016 annual report dated 2017-04-15 on cninfo/SSE (released the evening of 14 Apr). Price **RMB 400.53**
  (21 Apr close: Yicai, Economic Observer and Securities Daily; Yicai's total cap RMB 503.1bn = 400.53 × 1,256.2m shares). Mike's RMB 395.45
  is the 14 Apr close, before the release, not the protocol date. Data **VERIFIED**; ~10 new fetches (AR16, AR14, AR12, AR10, the AR08
  summary, yields) plus label-only re-reads of AR16/AR14/AR12 for the second read and the cash and equity roll-forwards.
  - Finance-company treatment (mechanical, recorded before valuation): operating profit = 营业收入 − 营业成本 − 税金及附加 − 销售 − 管理,
    excluding the group finance company's interest income (RMB 1.29bn in FY2016) and 财务费用; deposits it takes from group entities
    (RMB 10.78bn) are debt against consolidated cash; the central-bank reserve and acceptance margins (RMB 4.06bn) are restricted cash.
    With those flows itemised, the five-year cash identity (D6.cumulative) reconciles exactly.
  - Blind scores: moat **24/30 (wide, exactly on the threshold; trend 4)**, EQ 34/40, Step 3.5 gate not fired at either threshold.
    Sensitivity recorded at the freeze: the scorer said market share and trend rest partly on pre-cutoff general knowledge (peers'
    FY2014 revenue falls); on the files alone market share scores 2 and the total 22 (narrow) — gated out on E1. Frozen as scored.
  - **D12 ELIGIBLE**, CAP 10 (organic ROIC ≥ hurdle in all 10 years FY2007-16, so a longer record would raise the CAP). Rate **11.0%**
    (10% + China 10-year 3.46% − US 2.25% = 11.2%, rounded to 11.0%; variability 0; wide 0); tg 3.46%. Owner earnings RMB 16.70bn
    (tax 26.1%); RONIC 60% (house cap; 5-year average 76%, incremental 74%); bridge: minority interests −3.00bn at book, AFS +0.03bn.
  - R0 and R1 and the track frozen together at 16:21:13 UTC; outcome entered afterwards by a separate agent: RMB 400.53 → 1,525.52
    (2026-12-10 close, one direct source; the 9 Dec close of 1,523.00 is confirmed separately) plus RMB 291.66 of dividends (14, incl. the
    2022 and 2023 specials and the 2024-25 interims), no bonus shares = **17.0% a year over 9.6 years** vs 11.0%.
  - R0: g1 7.00% (half of the FY2011-16 operating-profit CAGR 14.0%), fair value **RMB 208.09**, MoS −92%, implied return 7.2% → **FN**.
  - R1: driver growth 7.92% (liquor revenue FY2013-16 as one driver; the product split was not read), fair value **RMB 215.48**,
    implied return 7.4% → **FN** (counted).
  - Track: C1 and C2 add nothing at CAP 10; implied return 7.2% vs r+2 = 13% → **FN**.
  - Reading: Moutai is the cleanest test the track can get — wide moat, ten straight years of ROIC above 47%, no profit fall, EQ 34,
    VERIFIED — and the method's fair value was still half the price (~30× owner earnings). As with Visa, the gap is the growth the rules do
    not pay for after year 1 (halved trailing growth, a 10-year fade, a terminal rate capped at the local yield), not the gate or the horizon.
  - Tally: 10 scored — winners 2 TP / 5 FN; traps 3 TN. No false positive under any rule. A1 now fails on traps alone (3 of 4; 10 cases
    and 2 non-US met); A4 0 of 5 recovered. B1 7/8 counted (3/3 traps); B3 0 recovered.
- **2026-12-10 (o)** — **GOOGL-2018 (steady winner, as of 2018-02-13) scored: the fourth miss, under every rule.** FY2017 10-K filed
  2018-02-06. Price $1,054.56 ▲ (12 Feb close, pre-split, Mike); his $732.69bn cap implies 694.8m shares vs 695.3m on the cover (A + B + C).
  Data VERIFIED; ~16 fetches (FY2008-09 from the full-text FY2009 10-K). Blind scores: moat **21/30 (narrow; trend 3)** — pricing power 2
  (falling cost-per-click; operating margin 35% → 24%), customer retention 2 (missing evidence) — EQ 30/40, gate not fired at either
  threshold. Gated out on E1 alone. Rate 10.5% (10% + variability 0 + narrow 0.5); tg 2.83%. Owner earnings $18.4bn (tax 30.8% incl.
  FY2017's 55.6%; FY2017 operating income after the $2.74bn EC fine); RONIC 38.8%; bridge +$7.8bn non-marketable investments; the
  $12.8bn non-current tax payable (transition tax) not deducted, as AAPL-2019 and MSFT-2017. R0 and R1 frozen at 15:17:31 UTC; outcome
  entered by a separate agent afterwards: $1,054.56 → $282.54 × 20 (split, July 2022) plus $2.30 × 20 dividends = **21.1% a year over
  8.8 years** vs 10.5%.
  - R0: g1 7.71% (half of FY2012-17 CAGR 15.4%; FY2012 includes Motorola), fair value **$485.40**, MoS −117%, implied return 6.0% → **FN**.
  - R1: driver growth 21.3% (Google segment, FY2015-17), capped at **15.0%** — the most generous input of any case — fair value
    **$604.32**, MoS −75%, implied return 7.5% → **FN** (counted).
  - Reading: R1 moved fair value +24% and still left the price 1.7× above it. As with Visa, the realised return came from a decade of
    high growth that a 10-year fade to a 2.8% terminal rate at a 10.5% hurdle does not pay for. **Four steady-state winners, four misses,
    under every rule** — the conservatism Mike asked about is real, and it is structural (hurdle × growth cap × fade), not one input.
  - Tally: 9 scored — winners 2 TP / 4 FN; traps 3 TN. No false positive under any rule. B1 6/8 counted; A1 needs a non-US case and a trap.
- **2026-12-10 (n)** — **V-2017 (steady winner, as of 2017-11-24) scored: the first case the track admitted, and a miss under every rule.**
  FY2017 10-K filed 2017-11-17. Price **$110.82** (22 Nov close: Mike's second source, Investing.com's 24 Nov report of +1.15 to $111.97,
  and Stockchase's dated note); East Money's $111.71 is the day's open and was rejected. Share count: 2,344.8m class A equivalents
  (class A + B×1.6483 + C×4.0 + series B/C preferred 76m as-converted). Market cap: Mike's data-provider total $250.34bn (~2,259m shares)
  reconciled by adding the 76m preferred (0.4%); his class A-only $200.97bn = 1,813.5m matches the cover exactly. Data **VERIFIED**.
  ~19 fetches (guide 16): FY2008-09 balance sheets came from the full-text FY2009/FY2010 10-Ks, read at offsets, after the first pass
  ran without them and D12 failed on history length alone (E2 had 8 years) — a data limit, not a judgement about Visa.
  Blind scores: moat **26/30 (wide; trend 4)**, EQ 33/40, gate not fired at either threshold (the scorer saw FY2010-17 only).
  **D12 ELIGIBLE**, CAP 10 (organic-ROIC streak 5: broken by the FY2012 litigation year, so the 10-year floor applies). Rate 10.5%
  (10% + variability 0.5 [FY2012] + wide 0); tg 2.36%. Owner earnings $7.67bn (tax 32.1%, including FY2017's $1.5bn non-recurring
  deferred-tax charge; FY2016 operating income after the $1.88bn Visa Europe Framework Agreement loss); RONIC 37.3%.
  R0, R1 and the track frozen together at 14:45:11 UTC; outcome entered 14:46:45 UTC by a separate agent: $110.82 → $439.72 (2026-12-09)
  plus $15.31 dividends (36), no split = **16.9% a year over 9.0 years** vs 10.5%.
  - R0: g1 **15.0%** (cap: half of the FY2012-17 operating-income CAGR of 41.5%, itself inflated by the FY2012 litigation base),
    fair value **$55.72**, MoS −99%, implied return 7.5% → **FN**.
  - R1: driver growth 13.06% (net revenue FY2014-17, one segment), fair value **$51.74**, implied return 7.0% → **FN** (counted).
  - Track: C1 adds nothing at CAP 10; C2 adds nothing (weighted < Base); implied return 7.5% vs r+2 = 12.5% → **FN**.
  - Post-outcome diagnostics (not counted): (a) removing the two disclosed one-offs (FY2016 Framework loss; FY2017 $1.5bn tax charge)
    lifts owner earnings 16% to $8.88bn → fair value ≈ $65; (b) the track at CAP 20 gives $62.52, implied return 8.3%. Even together
    (≈ $72) the price stays ~1.5× fair value. The price was ~29× normalised owner earnings; the realised 16.9% needed a decade of
    low-teens growth that no rule here pays for at a 10.5% hurdle.
  - Reading: the first admitted compounder shows the track is too mild to change a decision at a full price. Neither the advantage period,
    the weighted value nor a cleaned-up base closes a 2× gap. The binding limit at steady prices is the combination of hurdle, 15% growth cap
    and fade, not one input.
  - Tally: 8 scored — winners 2 TP / 3 FN; traps 3 TN. No false positive under any rule. A4: 0 of 3 misses recovered. B1 5/8 counted.
- **2026-12-10 (m)** — **INTC-2020 (trap, as of 2020-01-24) scored: true negative under every rule.** The FY2019 results came after the
  23 Jan close and the 10-K was accepted 23 Jan 18:39, so the as-of price is the **24 Jan close, $68.47** (HPCwire; confirmed by Mike from
  East Money after the 13:24 freeze — the valued figure is unchanged, so the case was not refrozen). Mike's 23 Jan close of $63.32 is kept as
  the struck price of his user-derived ~$271bn cap (≈4,280m shares vs 4,277m on the cover). Data VERIFIED; 16 fetches. Blind scores: moat
  **17/30 (none; trend 2)**, EQ 31/40; Step 3.5 gate **not fired at ≤2, fired at ≤3** (one-offs, working capital, acquisitions) — the first
  case where the threshold choice flips the gate (it changes nothing here: E1, E3 and E5 fail anyway). Rate **12.0%** (10% + variability 1.0
  [FY2012, FY2013] + no moat 1.0); tg 1.74%; `meta.cyclical` left false as in every case (no §5 test; Step 3b variability carries the
  falls). Owner earnings $12.97bn (tax 27.6% inheriting FY2017's 59.6%; FY2019 maintenance capex $15.2bn of $16.2bn); RONIC 16.5%;
  bridge +$7.24bn investments at carrying value. R0 and R1 frozen together at 13:24:47 UTC; outcome entered 14:12:37 UTC by a separate
  agent: $68.47 → $55.35 (2026-12-08, last close confirmed by two sources) plus $5.285 dividends (19; cut to $0.125 from May 2023,
  suspended from Q4 2024), no split = **−1.8% a year over 6.9 years** vs 12.0%.
  - R0: g1 3.75%, fair value **$23.95**, MoS −186%, implied return 5.8% → **TN**.
  - R1: driver growth 7.60% (2-year segment window; IOTG and Mobileye combined), fair value **$25.69**, MoS −167%, implied return 6.6% →
    **TN** (counted).
  - Reading: the trap expected to sit nearest fair value still priced at ~23× mechanical owner earnings. **B1's trap requirement (3) is now
    met, but none of the three traps came within reach of a signal**, so B2's pass says little about R1's generosity. What the traps do
    show is that a no-signal method is not being rescued by luck: all three lost money.
  - Tally: 7 scored — winners 2 TP / 2 FN; traps 3 TN. No false positive under any rule. B1 4/8 counted (3/3 traps). A1 needs 3 more
    cases incl. 1 trap and 1 non-US.
- **2026-12-10 (l)** — **EL-2022 (trap, as of 2022-08-26) scored: true negative under every rule.** Data VERIFIED (price $277.32 ▲,
  single source: East Money raw close supplied by Mike; market cap ~$99.0bn is **user-derived, not published** — it implies ~357m shares,
  matching the 356.9m Class A + B cover count; no dated published total cap was found, and HALO's $62.6bn (11 Aug 2022) appears to be
  Class A only). FY2022 10-K filed 2022-08-24. 21 fetches (guide 16). Blind scores: moat 18/30 (narrow, bottom edge; trend 3), EQ 31/40,
  gate fired (one-offs, working capital, acquisitions). Gated out on E1 and E6. Rate 11.0% (10% + variability 0.5 [FY2020] + narrow 0.5);
  tg 3.11% (US 10-year, 25 Aug 2022). Owner earnings **$1.55bn** (FY2020-22 margin 8.7%: FY2020 operating income 606 after $1.43bn of
  impairments, and a 3-year tax rate of 31.7% pulled up by FY2020's 57.8%); RONIC 22.0%; bridge: redeemable NCI (DECIEM) −842 at book.
  R0 and R1 frozen together at 12:40:44 UTC; outcome entered 12:42:22 UTC by a separate agent: $277.32 → $112.42 (2026-12-09) plus $9.03
  dividends (18; quarterly cut from $0.66 to $0.35 from Nov 2024), no split = **−17.5% a year over 4.3 years** vs 11.0%.
  - R0: g1 6.69% (half of the FY2017-22 operating-income CAGR 13.4%), fair value **$40.57**, MoS −584%, implied return 4.6% → **TN**.
  - R1: driver growth **13.41%** (Skin Care 82% of category profit, +14.7%/yr FY2019-22), inside the 15% cap, fair value **$52.00**,
    MoS −433%, implied return 5.3% → **TN** (counted). The most generous growth input so far still left the price at ~5× fair value.
  - Reading: like NKE-2021, the price (~64× mechanical owner earnings) was too far from any fair value for the trap to test R1's
    generosity. Across all four non-crisis cases (two winners, two traps), the binding input is the **owner-earnings base** — reported
    operating income after impairments and deferrals, a 3-year tax average that inherits one-off years, and all capex treated as
    maintenance — not the growth rule, the horizon or the lower-of rule. That base sinks winners and traps alike.
  - **Scoring-consistency finding:** the three blind scorers applied two rubric points differently — customer retention with no data
    (NKE 3, EL 2 per the missing-evidence rule) and the Step 3.5 "material" threshold (class score ≤3 in MSFT/EL, ≤2 in NKE). Neither
    changes an eligibility result in the cases so far (NKE moat 23 → 22 stays narrow; under a ≤2 threshold the gate would not have fired
    for MSFT or EL, but both still fail E1). The EQ rubric never defines "material" by class score. **Proposed, for Mike to confirm:**
    scorer prompts state (a) missing evidence → the rubric's own score, never the scorer's default, and (b) a fixed materiality rule for
    the Step 3.5 gate. Until confirmed, prompts require (a) and ask the scorer to report the gate under both thresholds.
  - Tally: 6 scored — winners 2 TP / 2 FN; traps 2 TN. No false positive under any rule. B1 3/8 counted, 2/3 traps.
- **2026-12-10 (k)** — **NKE-2021 (trap, as of 2021-07-23) scored: true negative under every rule.** Data VERIFIED (price $163.68 ▲,
  single source: East Money raw close supplied by Mike; published cap "over $240bn" at $152 on 25 Jun 2021 reconciles to the 1,581.8m
  cover count within 0.2%; Mike's derived ~$209.5bn counts Class B only). 19 fetches (guide 16: two wrong-page fetches, cover, extra
  cash-flow years). Operating profit = gross profit − S&A (no operating-income line). Blind scores: moat 23/30 (narrow, trend 3;
  customer retention scored 3 where the rubric's missing-evidence rule gives 2 → 22, same class), EQ 35/40, gate not fired. **D12 failed
  on E1 alone, by one point** — every other condition passed. Rate 11.0% (10% + variability 0.5 [FY2020] + narrow 0.5); tg 1.30%
  (US 10-year, Jul 2021). Owner earnings $4.48bn (FY2019-21 margin 10.1%); RONIC 41.2% (lower of 5-yr average 41.2% and incremental 54.8%).
  R0 and R1 frozen together at 12:26:37 UTC; outcome entered 12:27:58 UTC by a separate agent: $163.68 → $35.25 (2026-12-09) plus
  $7.985 dividends (22), no split = **−21.9% a year over 5.4 years** vs 11.0%.
  - R0: g1 4.52% (half of the FY2016-21 operating-profit CAGR 9.0%), fair value **$31.56**, MoS −419%, implied return 3.2% → **TN**.
  - R1: driver growth 8.11% (EBIT-weighted 3-yr segment revenue CAGRs; Greater China +17.3%), fair value **$36.17**, MoS −352%,
    implied return 3.8% → **TN** (counted).
  - Post-outcome diagnostic (not counted): had the gate admitted it, the track gives an implied return of 3.2% (CAP 10) / 3.3% (CAP 20)
    vs the r+2 = 13% that C3 needs → no signal. The trap is refused by valuation, not only by the gate; A2's pass here rests on one
    moat point, so it is weak evidence for the gate.
  - Reading: at 2021 prices (~37× owner earnings) no rule in play comes near a signal; this trap does not test R1's generosity. The traps
    that can test it are those priced near fair value at as-of (candidates: EL-2022, INTC-2020, Hengan-2018).
  - Tally: 5 scored — winners 2 TP / 2 FN; trap 1 TN. B1 2/8 counted, 1/3 traps. No false positive under any rule.
- **2026-12-10 (j)** — **MSFT-2017 (steady, as of 2017-08-09) scored: the second miss, and the first case counted for R1.**
  Data VERIFIED (price $72.79 ▲, single source: East Money raw close supplied by Mike; published cap $570.5bn struck at $74.30 on
  20 Jul 2017 reconciles within 0.4%). Blind scores: moat 22/30 (narrow), trend 3, EQ 31/40 with the Step 3.5 gate fired (one-offs,
  off-balance-sheet, M&A goodwill). Track gated out on E1, E3 (two operating-income falls >15%: FY2012, FY2015) and E6. Rate 11.5%
  (10% + variability 1.0 + narrow moat 0.5). R0 and R1 frozen together at 10:36:21 UTC; outcome entered 11:16:46 UTC by a separate
  agent: $72.79 → $457.89 (2026-12-09) plus $24.33 dividends (38 payments), no split = **22.4% a year over 9.3 years** vs 11.5%.
  - R0: g1 0.26% (FY2012→17 operating-income CAGR 0.5%, both ends depressed by impairments and Windows 10 deferrals), fair value
    **$25.07**, margin of safety −190%, implied return 4.6% → **FN**.
  - R1: driver growth 3.77% (PBP +7.3% and IC +7.6% weighted by segment profit, MPC −5.5%; 2-year window FY2015-17), fair value
    **$27.31**, margin of safety −166%, implied return 5.2% → **FN** (counted: valued before the outcome).
  - Reading (diagnostic, changes nothing): the binding input is the owner-earnings base, not growth or horizon. Owner earnings $16.0bn
    (~$2.06/share) take reported operating income ($22.3bn, after a $6.7bn Windows 10 deferral; company-adjusted $29.3bn) and charge
    all capex as maintenance because the D&A floor (which includes LinkedIn amortization) binds every year. The rules are silent on
    revenue deferred but contractually billed and on non-cash acquisition amortization; any fix is a separate proposal tested on
    cases not yet valued.
  - Tally: 4 scored winners — 2 TP (crisis entries), 2 FN (steady entries). B1 1/8 counted, 0/3 traps.
- **2026-12-10 (i)** — **R1 recorded (§5b) and run on AAPL-2019 as a post-outcome diagnostic (not counted).** Segments from the FY2019
  10-K (2-year window: FY2017 Services was reclassified between filings): Products 70% of gross profit growing 4.3%/yr, Services 30%
  growing 19.0%/yr → driver growth 8.7%, inside the cap of 9.0% (4.0% history + 5). R1 fair value $188.85 vs $257.13: margin of
  safety −36%, implied return 8.7% vs 10.5% → **still no signal**. Reading: even growth built from drivers did not justify the 2019
  price at a 10.5% hurdle. Apple's 2019-26 return came from margin expansion and a higher multiple that no filed driver showed in
  2019; at this hurdle and margin of safety it is a miss the method should be expected to make, not one a rule change can fix.
- **2026-12-10 (h)** — **AAPL-2019 scored: the first miss.** Outcome entered 09:41:16 UTC (after the 09:40:08 freeze) by a separate
  agent: $257.13 → $352.27 ×4 split plus $6.82 dividends per current share = **27.4% a year over 7.1 years** vs a 10.5% hurdle.
  Current method **FN** (no signal at a −74% margin of safety); track gated out, so **FN**; the pre-outcome diagnostic showed the
  track would also have missed if admitted (CAP 10 or 20, implied return 6.5-6.6%). **Finding:** the miss comes from the growth
  input. The backtest's mechanical rule (half the trailing 5-year operating-income CAGR, 2.0% here) saw neither the Services mix
  shift nor ~6%/yr share-count shrinkage; the price implied 11.7%. Neither the advantage period (C1), the weighted fair value (C2)
  nor the return signal (C3) can repair a growth input that low. Any change to the growth rule made now is fitted to this case and
  must be tested on cases not yet valued (MSFT-2017, 600519-2017, V-2017, GOOGL-2018 and the traps) before it counts.
  Scorecard after 3 cases: current TP 2 / FN 1; track identical; no false positives.
- **2026-12-10 (g)** — **Five steady-state winner cases added** (AAPL-2019, MSFT-2017, 600519-2017, V-2017, GOOGL-2018); as-of date
  = 7 days after the annual report for the named year (mechanical, not a price judgement). **AAPL-2019 valued and frozen**
  (09:40:08 UTC; data VERIFIED; 4 new fetches). Blind scores: moat 21/30 (narrow, trend 2: operating margin down four years
  running, 30.5% FY2015 → 24.6% FY2019), EQ 37/40 → gated out (E1). Current method: fair value $147.96 vs $257.13, margin of
  safety −74%, implied return 6.5% vs a 10.5% hurdle → **no signal**. Reverse DCF: the price implied ~11.7% near-term growth;
  the mechanical Base used 2.0% (half the FY2014-19 operating-income CAGR of 4.0%). **Diagnostic, recorded after the freeze and
  before any outcome:** had the gate admitted it, the track gives $147.96 at CAP 10 and $149.72 at CAP 20 (implied return
  6.5-6.6%) → still no signal. The binding input is the growth assumption, not the horizon or the lower-of rule.
- **2026-12-10 (f)** — **Apple 2016 scored.** Outcome entered 08:54:43 UTC (after the 08:53:08 freeze; the file's own write
  time agrees) by a separate agent: $90.34 → $352.27 (9 Dec 2026, post-split) plus $8.99 of dividends per current share,
  split factor 4 = **30.0% a year over 10.6 years**, against a 10.5% hurdle. Current method **TP**; track gated out (E1), so
  also TP. The scorer now compares freeze and entry times as timestamps, not strings.
  **Reading after two cases:** both winners were already bought by the current method at their panic lows (margins of
  safety 32% and 53%), and both were gated out of the track by a falling moat trend at exactly those moments. The
  current set of winner dates tests panic lows, where the current method is not the problem; it does not yet test the
  steadier entry points where the conservatism question actually lives.
- **2026-12-10 (e)** — **Apple 2016 case valued and frozen** (08:53:08 UTC, before any outcome was entered); 9 fetches; data VERIFIED.
  Blind scores: moat 21/30 (narrow, trend 2: operating margin below the FY2012 peak, first revenue decline in 13 years),
  EQ 37/40, so the case is **gated out on E1 alone**. Current method: fair value $190.93 vs $90.34 (12 May 2016 close),
  **52.7% margin of safety (signal: yes)**, implied return 22.8% vs a 10.5% hurdle; even Bear is $169.77. Two caveats
  recorded: (1) the mechanical growth rule set Base g1 at the 15% cap (half of the FY2010-15 iPhone-ramp CAGR) right after
  the first revenue decline, a backward-looking rule that flatters a business just past its best years; (2) no haircut for
  US tax on repatriating offshore cash (the mechanical rules are silent; Tencent had none either). A ~$30bn haircut ≈ $5.4
  per share ▲ would not change the signal. Harness fix: `run_backtest.py value` no longer re-freezes a frozen case (it had
  moved Tencent's freeze past its outcome; Tencent's original freeze was restored); test added (35 in total).
- **2026-12-10 (d)** — **Tencent 2022 scored.** Outcome entered 08:45:50 UTC (after the 08:43:03 freeze) by a separate
  agent: HK$200.80 → HK$347.60 (9 Dec 2026) plus HK$33.73 of distributions (Meituan in specie HK$18.13; cash
  2.40/3.40/4.50/5.30) = **16.9% a year over 4.1 years, no reinvestment** (adjusted-series cross-checks: Futu ~18.2%,
  East Money ~19.6%), against a 9.0% hurdle. Current method **TP**; track gated out, so also TP. Reading: the current
  method caught this winner; the compounder gate excluded it at its cheapest point on a falling moat trend and on
  earnings quality, which is consistent with the gate's purpose but should be watched across the other winners.
  Outcomes file: `claude/backtest_outcomes.json`.
- **2026-12-10 (c)** — **Tencent 2022 case valued and frozen** (08:43 UTC, before any outcome was entered). Data VERIFIED.
  Blind scores: moat 21/30 (narrow, trend 2), EQ 25/40, so the case is **gated out** (E1, E6). Current method: fair value
  RMB 270.06 ≈ HK$296 against HK$200.80, a **32% margin of safety (signal: yes)**; implied return 14.6% vs a 9.0% hurdle.
  Two tool changes made during the case, each tested: (1) `validate_inputs.py` D3: a published market cap may carry
  `struck_at_price` / `struck_on`, so a cap from another day tests the share count, not the price move;
  (2) `compounder_track.py` accepts `terminal_growth_cap` with a reason, so backtests use the as-of rate build.
  Bridge rule used (mechanical, added before valuation): investments at carrying value, non-controlling interests at book.
- **2026-12-10 (b)** — **Gate amendments from the Tencent pilot, made before any valuation or outcome was seen.**
  (1) A year with organic capital ≤ 0 and positive NOPAT counts as meeting E2 ("n/m": customers fund the
  operations through deferred revenue and payables); E5 passes when NOPAT grew while net organic capital
  did not. As first written, the gate dropped such years and would have excluded Tencent on a
  definition, not on economics. (2) E2, E3, E5 and E7 use operating profit less `statements.years[].non_operating`
  (other gains, interest income), the same basis as owner earnings. Three tests added (29 in total).
  (3) Finding: the CAP equals the length of the record that has been read. With FY2012–FY2021 on file,
  Tencent's CAP is 10, so C1 adds nothing; a longer runway needs older annual reports read in.
- **2026-12-10** — Proposed. Code, tests and the 12-case manifest built; no case populated yet. Shadow only.
