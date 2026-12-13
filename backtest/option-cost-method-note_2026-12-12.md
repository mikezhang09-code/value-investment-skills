# Method note 2026-12-12 — Stock-option cost in owner earnings / 期权成本计入所有者收益

> **Status: ADOPTED 2026-12-13 by Mike** (OC-1 to OC-6 and check D13) for backtest cases registered from now on; on
> live coverage D13 applies through (b) and (c). Implemented in `validate_inputs.py` (D13; `oe_year` deducts the
> after-tax option cost) and `compounder_track.py` (NOPAT basis); 104 script and 68 backtest tests pass. Of the §4
> recommendations Mike adopted one, a listed subsidiary's minority interest at market (ULVR 2); the others stay notes.
> Frozen cases, results files and tally rows are unchanged.
>
> *Original status line (2026-12-12): PROPOSED · NOT BINDING; draft for Mike's review. It changes no frozen case, no
> results file and no tally row.* The figures in §3 come from scratch copies of the frozen inputs (`/home/claude/optcost/`), re-run through
> `validate_inputs.py` and `scenario_dcf.py` with one change: the option cost. The unchanged runs reproduce the frozen
> values exactly (CSCO $6.57 / $5.45; MSFT $18.65 / $22.66), so the differences shown are the option cost alone.

## 1. The problem

Before 2006, US GAAP (APB 25) did not charge employee stock options to earnings when the exercise price was at or above
the market price at grant. Reported operating profit, and therefore the house owner earnings
(operating profit × (1 − t) + D&A − maintenance capex), carry **none of the option cost**. Issuers disclosed it only as
a pro forma footnote under SFAS 123 (from fiscal years beginning after 15 Dec 1995, three years per 10-K) and, from
2003, the SFAS 148 reconciliation.

Since FY2006 (SFAS 123R, now ASC 718; IFRS 2 from 2005) the cost is inside operating profit, so the live method already
charges it. The gap is therefore a **backtest problem for pre-2006 as-of dates** and a **live problem only when a base
is built from something other than operating profit** (FCF, OCF, EBITDA, non-GAAP operating income), which add SBC back.
The 12 Dec refreshes of NOW, META and CRM were exactly that second case.

## 2. Proposed rule (OC-1 to OC-6)

| # | Rule |
|---|---|
| **OC-1 Post-2006 filings** | Owner earnings start from operating profit as reported, which already carries SBC. **SBC is never added back.** Any base built from FCF, OCF, EBITDA or non-GAAP operating income subtracts the SBC line of the cash-flow statement in full, after tax at the normal rate. |
| **OC-2 Pre-2006 filings** | For every component year whose fiscal year began before options were expensed (US: 15 Jun 2005; IFRS: 1 Jan 2005, with `meta.accounting_standard` "IFRS"), enter the option cost from the issuer's SFAS 123 / 148 footnote: **after-tax cost = reported net income − pro forma net income** (equivalently the "deduct fair-value expense, net of tax" line less any "add back expense included in reported income, net of tax"). It goes in the owner-earnings component as `option_cost_after_tax` with `option_cost_basis: "footnote"`; `oe_year` deducts it after tax, so owner earnings fall by exactly that amount. *(Implementation 2026-12-13: the draft entered a pre-tax figure through `non_operating`; the after-tax field is the figure the footnote prints, so the quote can be matched.)* The footnote line is a verdict-moving number: source, page, quote and second read as for any other. A difference of two printed lines lists them in `quoted_values` with the subtrahend negative, e.g. `[7346, -5084]`. For the compounder gate, `statements.years[].option_cost_after_tax` may carry the cost for older years in its 10-year window. |
| **OC-3 Years without a footnote** | Years in the margin window that no available 10-K covers (before FY1996, or filings the fetch tool cannot reach) take the **average after-tax cost/revenue ratio of the footnote years in the same window** × that year's revenue (`option_cost_basis: "fill"`; D13 checks the figure within 2%), flagged ▲▲ and listed under Data gaps. Fewer than two footnote years in the window → GAP, so the data status is **QUALIFIED**. A company with no option plan uses `option_cost_basis: "no_plan"` with `notes["D13"]` citing the filing; silence is a gap, not zero. |
| **OC-4 Cross-check (print only)** | Print the cash cost of dilution beside the footnote figure: shares issued under employee plans × average price, less option proceeds (or buybacks needed to hold the count flat). If the footnote cost is below half of it, say so in one line. The footnote figure stays the one used. |
| **OC-5 Share count** | The diluted count (treasury method) stays. The small overlap with unvested in-the-money grants whose cost is still being amortised is accepted (conservative direction). |
| **OC-6 Earnings quality** | EQ class 5 keeps scoring the size and trend of option cost. With OC-2 the cost is in the valuation, so class 5 no longer has to carry it alone; no change to the rubric. |

**Validator check D13, "stock-option cost" (implemented 2026-12-13).** (a) Any component year whose fiscal year began
before 15 Jun 2005 (US) or 1 Jan 2005 (IFRS) must carry `option_cost_after_tax` with basis "footnote" or "fill", or basis
"no_plan" with `notes["D13"]`, else GAP; a fill with fewer than two footnote years is a GAP and a fill off the average
ratio is a CONFLICT; valid fills are a FLAG (▲▲). An option cost entered for a year after expensing began is a CONFLICT
(counted twice). (b) Satisfied by construction: D7 accepts only operating-profit bases (`average`, `margin`,
`latest_margin`), and operating profit carries SBC after expensing. (c) Any `adjustments` item that adds stock
compensation back is a CONFLICT. D13 is SKIP when every component year postdates expensing and nothing is added back.

**Scope.** Backtest cases registered after adoption; live coverage only through D13(b)/(c). Frozen cases keep their
results; a tally can print an "option-cost reading" beside them as a note, never as a replacement.

## 3. Effect on the two flagged cases (scratch runs, not frozen)

Inputs as frozen (sha256 `2034c885…` CSCO, `97e5c084…` MSFT, both checked), one change: OC-2 / OC-3.

### CSCO-2003 (as-of 2003-09-17; r 12.0%; price $21.29)

Option cost, after tax, from the FY2003 10-K Exhibit 13.1 Note 2 ("Compensation expense, net of tax"):
FY2001 1,691 · FY2002 1,520 · FY2003 1,259 (35% of FY2003 reported net income 3,578; 29% of that year's owner
earnings). FY1997-2000 are not in hand, so OC-3 fills them at 7.43% of revenue ▲▲ (average of FY2001-03:
7.59%, 8.04%, 6.67%).

| | Owner earnings | Fair value (current) | Implied return | R1 fair value | R1 implied |
|---|---|---|---|---|---|
| Frozen (no option cost) | 2,093.5 | $6.57 | 6.01% | $5.45 | 5.23% |
| OC-2 + OC-3 | **690.9** | **$4.12** | **4.96%** | **$3.75** | **4.70%** |
| Bound: FY2001-03 only, no fill | 1,492.4 | $5.52 | 5.55% | $4.72 | 5.00% |

Owner earnings fall by two-thirds; fair value falls less (−37%) because $20.7bn net cash ($2.91 a share) is untouched.
No decision changes: CSCO was not eligible (E1-E6) and stays a TN.

### MSFT-2003 (as-of 2003-09-12; r 10.0%; price $27.84)

Option cost, after tax = reported − pro forma net income, FY2003 10-K Note 1: FY2001 7,346 − 5,084 = 2,262 ·
FY2002 7,829 − 5,355 = 2,474 · FY2003 9,993 − 7,531 = 2,462 (7.7-8.9% of revenue; 25% of FY2003 net income).
Cross-check: the FY2002 10-K pro forma operating income (11,720 → 8,343 in FY2001; 11,910 → 8,272 in FY2002) implies
the same cost at a 32-33% tax rate, matching the case's 33.1% house rate. No fill needed (all three years disclosed).

| | Owner earnings | Fair value (current) | Implied return | R1 fair value | R1 implied |
|---|---|---|---|---|---|
| Frozen (no option cost) | 9,776.0 | $18.65 | 7.49% | $22.66 | 9.13% |
| OC-2 | **7,060.1** | **$15.07** | **6.24%** | **$17.96** | **7.53%** |

Owner earnings fall 28%. MSFT was not eligible (E6, EQ 24) and compounded 13.0% a year, so it stays an FN. Had it
been eligible: its track implied return falls from 7.49% to 6.24% against r 10.0%. It never signalled at k = 2 (8.0%
needed); with the option cost it loses the signal at k = 3 (7.0% needed) and keeps it at k = 4 (6.0% needed). On R1
(9.13% to 7.53%) it would lose the signal at k = 2.

### What it means for S1

- The two counted winners (COST-2013, MCO-2014) file under ASC 718: their operating profit already carries SBC, so OC-2
  does not touch them. **The provisional S1 result at k = 4 is unchanged.**
- OC-2 can only lower pre-2006 implied returns, so it can only remove signals there. PFE-2003, the would-be false
  positive at k = 3 and 4 (track implied 8.05% vs r 10.5%; R1 7.95%), would move toward no signal; the size needs Pfizer's footnote,
  not fetched.
- The bias the rule removes is the one that flatters 2003-era tech: on these two cases the uncorrected method
  overstated owner earnings by 39% (MSFT) and 203% (CSCO, with the OC-3 fill; 40% on disclosed years only).

### Data gaps

CSCO FY1997-2000 option cost (OC-3 fill ▲▲); CSCO and MSFT Black-Scholes inputs and ESPP split (not needed for OC-2);
OC-4 dilution cross-check not run; PFE, KO, WMT, MCD, JNJ footnotes not fetched.

## 4. Review of the other method notes in the addendum's change log

| Note | Would I change the rule? | How |
|---|---|---|
| **CSCO 1** — without the FY2001 charges E3 would pass | **No.** | The $2.2bn inventory write-down and restructuring were real losses in a cyclical bust; E3 is meant to catch them. E2 and E4 fail anyway. |
| **CSCO 2** — loss-year and cyclical add-ons stack on one downturn | **Small wording change, no number change.** | Step 3b: when the loss year *is* the cyclical trough, take max(variability, cyclical) rather than the sum. The 2.0 cap already gives the same 12% for CSCO, so no case moves. |
| **CSCO 3** — option cost | **Yes.** | §2 above. |
| **CSCO 4** — evidence file corrected after blind scoring | **Protocol line, no valuation change.** | Evidence files are frozen before scoring; a later correction goes in an erratum with how the scorer treated the item, and rescoring happens only if the correction would change a scored class. |
| **ULVR 1** — EUR rate ignores 58% emerging-market turnover | **Not yet: print, don't change.** | Print a revenue-weighted rate as a cross-check when more than half of revenue is in markets with a higher base. Adopt as a rule only if it moves a decision in a second case; the rate table is calibrated on reporting currency. |
| **ULVR 2** — listed minority (HUL) deducted at book | **Yes — adopted 2026-12-13.** | A listed subsidiary's non-controlling interest is deducted at market (minority % × the subsidiary's market cap at as-of), mirroring D11's market-value treatment of listed stakes held. Book stays the fallback for unlisted NCI. |
| **ULVR 3** — GBP outcome scored against a EUR hurdle | **Yes.** | Realized return is measured in the currency of r: convert start and end values at the central-bank rate on each date. Record the FX source in the outcome file. |
| **ULVR 4** — R1 counts a disposal as lost growth | **Yes.** | R1 growth is like-for-like in both directions: strip disposals and acquisitions from both endpoints (restated segment figures where printed). COST-2013 is the mirror case: R1 g1 11.95% included the Mexico consolidation, like-for-like 9.18% was recorded but not used. |
| **MCD (Known limits)** — a special-charge year sets incremental ROIC and so RONIC | **Yes.** | Compute incremental ROIC on operating profit before disclosed one-off charges at both endpoints (the same items E3 would look through), keeping the lower-of rule. Without it, one charge year can make all growth value-destroying (MCD RONIC 3.7% vs 14.1% average). |
| **Winners 1** — pass rests on one winner, 1 pt at k = 4, 0.01 pt short at k = 3 | **No change to the registered rule** (it already demands two further cases). | For adoption, I would also ask for at least three counted eligible winners and three eligible traps, so one case cannot decide k. That is Mike's call and belongs in the next registration, not this one. |
| **Winners 2** — no trap has reached the price test | **Selection, not a rule.** | Register traps that can pass eligibility: wide moat ≥24 and EQ ≥28 on the evidence, ten years of organic capital, not cyclical, then a below-r decade. The fourteen so far were all screened out, so the false-positive side is still empty. |
| **Winners 3** — RMS lost to a data limit | **No.** | E2 stays strict. A data-limit failure is already reported and not counted; loosening E2 for reach would admit cases on thinner evidence than the rule asks. |
| **Winners 4** — eligible winners compounded 15-19% vs implied 5.8-7.5% | **Not on two cases, but make it the next test.** | This is the larger finding: the growth assumptions (R0 half of the 5-year CAGR, the caps) sit far below what these businesses delivered. Register a growth-rule test (R1 like-for-like, per ULVR 4) before tuning S1's k further. |

Sources for §3: Cisco 10-K FY2003, Exhibit 13.1 Note 2 (sec.gov/Archives/edgar/data/858877/000119312503047374/dex131.htm);
Microsoft 10-K FY2003, Note 1 (sec.gov/Archives/edgar/data/0000789019/000119312503045632/d10k.htm); Microsoft 10-K
FY2002 pro forma table (sec.gov/Archives/edgar/data/0000789019/000103221002001351/d10k.htm). Scratch runs:
`optcost.py`, `optcost_results.json`, `optcost_results_nofill.json`.

## Change log

- **2026-12-13** — **Adopted by Mike** (OC-1 to OC-6, D13) for backtest cases registered from now on; D13 (b)/(c) on
  live coverage. Implemented: `validate_inputs.py` D13 and `oe_year` (after-tax field `option_cost_after_tax`,
  `option_cost_basis` footnote / fill / no_plan; OC-2 and OC-3 reworded to match), D1 provenance for footnote figures
  (`quoted_values` may list a subtrahend as negative), `compounder_track.py` NOPAT less the pre-tax option cost.
  §4: ULVR 2 adopted (listed minority at market; S1 addendum protocol); ULVR 3, ULVR 4 and the MCD note not adopted,
  CSCO 2 and CSCO 4 not decided — all stay notes. Mike also set an adoption bar for S1 / S1 + G: at least three
  counted eligible winners and three eligible traps (S1 addendum, 2026-12-13).
- **2026-12-12 (Mike's review)** — Two corrections, nothing else changed. (1) §3 MSFT-2003: S1 signals on the track
  implied return (`decide_s1`: trk_ir ≥ hurdle − k), not on R1; the last sentence now gives the track reading first
  (7.49% → 6.24%: no signal at k = 2 before or after, signal lost at k = 3, kept at k = 4) and R1 second (9.13% → 7.53%,
  signal lost at k = 2). (2) §3 "What it means for S1", PFE bullet: "(R1 implied 8.0% vs r 10.5%)" replaced by
  "(track implied 8.05% vs r 10.5%; R1 7.95%)".
