# Process Lessons — Self-Improvement Reference

> The case library: the error classes behind every check, with their recorded cases, plus process
> behaviors and recognition patterns. Update it when a new error is discovered. **Not read at Stage 0**
> — `checks-index.md` is. Open this file when a check fires on a name, when a rule is challenged, or
> before amending a rule. Checks referenced by number (Check 1–27) are defined in `checks.md`.

---

## Most Expensive Error Classes

Errors fall into three families:
- **Mechanical errors** (Classes 1-5, 15-16): Wrong inputs. Catastrophic but visible — they break things obviously.
- **Interpretive errors** (Classes 6-11, 13-14): Right inputs, wrong meaning. Subtle but cumulative — they corrupt conclusions silently.
- **Omission errors** (Class 12): Inputs never gathered at all. The most dangerous family, because there is nothing to check — an omitted asset produces a fully self-consistent model built on the wrong number, and no reconciliation complains.

Each family needs a separate defense. Mechanical errors are stopped at Step 2.5 (reconciliation gate). Interpretive errors are stopped at Step 3.5 (earnings quality gate). **Omission errors are stopped only by a positive sweep — Check 15 — because they leave no trace to detect.**

**A cross-cutting condition applies to all three: the source tier must be able to carry the conclusion.** Classes 13 and 14 were both produced in a single session by re-rating a position on wire-service earnings-flash data. No gate fires on a *correctly executed* interpretation of an *insufficient* source — the reconciliation passes, the earnings-quality bridge passes, and the answer is still wrong. See "The source-tier ladder" under Process Behaviors.

---

### MECHANICAL ERROR CLASSES (data correctness)

### 1. Wrong Share Count (Highest-Impact Single-Point-of-Failure)
**Family:** Mechanical
**Frequency:** Common, especially for dual-listed Chinese companies (H+A), US dual-class (GOOG/GOOGL), and post-equity-raise scenarios.

**Cost:** Catastrophic — every per-share metric is wrong, every IV is wrong, the verdict is wrong.

**Prevention:** Mandatory 4-anchor reconciliation in SKILL.md Step 2.5. Always EPS back-check before any per-share calculation.

**Case study:** BYD May 2026 — used 3.04B shares vs. actual 9.085B (3x off). Caught only when user provided market cap. Required full report rewrite.

---

### 2. Currency / Scale Confusion
**Family:** Mechanical
**Frequency:** Moderate, especially in HK markets (HKD vs CNY vs USD).

**Cost:** Outputs systematically off by 10-50%.

**Prevention:** Always state currency explicitly. Cross-check published market cap in user's preferred currency.

**No memorised rates.** A rate quoted from memory is an assumed rate (an earlier version of this file
carried "1 HKD ≈ 0.92 CNY" while the fixing cited below was 0.857). Read the fixing.

**Dated-fixing rule (added 2026-11-09).** An FX rate that enters a valuation leg is read from a dated
official fixing (CFETS central parity, HKMA, Fed H.10) and printed with its date. An assumed rate is
not allowed; if no fixing can be fetched, mark the leg unrunnable. *Case: Shenzhen International #43
v1 — RMB/HKD assumed at 1.10 against a CFETS 6-Nov-2026 fixing of 1.1667 (HKD/CNY 0.85712),
understating the per-share-class stake mark by ~HK$0.36/sh.*

---

### 3. Mixed Data Vintage
**Includes the cum/ex-dividend leg (added 2026-07-27).** A stale price is not only stale — if an
ex-dividend date has passed since the quote, the number is also *cum-dividend* and not comparable to
today's screen. Two errors compound in the same direction, and on a high-payout name the dividend
leg alone can be verdict-relevant. See Check 12.

**Family:** Mechanical
**Frequency:** Common — blending annual actuals with quarterly run-rates without labeling.

**Cost:** Inconsistent base, misleading trends, confused multipliers.

**Prevention:** Label vintage per line. Annual and quarterly figures never silently mixed.

**Seasonal sub-case — windows of different length or season (added 2026-11-09).** A flow ratio, a
segment profit or a balance-sheet growth rate compared across windows that are not matched: FY vs a
YTD stub, September vs December, H1 × 2 vs a full year. See Check 23.

*Case 1 — Anker #73 (0668.HK), 2026-11-09.* The initiation said "cash conversion has broken down",
placing FY25 OCF/NI (0.19, a full year) beside 9M-26 OCF/NI (0.16, a nine-month stub), and showed TTM
OCF as "~0.0 ▲" when it was computable. The 9M-25 comparative (OCF −¥865m) was already in the source
trail. On matched windows:

```
window        OCF (¥m)   NI (¥m)   OCF/NI
9M-2025         −865      1,933    −0.45
9M-2026         +378      2,261    +0.17      ← improving, not breaking down
Q4-2025       +1,346        612    +2.20      ← Q4 is where this business converts
TTM 3Q26      +1,724      2,873    +0.60      ← still below 0.8: weak, recovering
```

The same error ran through inventory: "+68% YTD" compared September with December (the seasonal peak
with the seasonal trough); September-on-September was **+36.5%** against revenue +24%. Cost: no change
to fair value or verdict, but EQ Class 4 2 → 3 (EQ 27 → 28/40), value-trap "accounting quality"
WARNING → CLEAR (monitored), Quick-Kill Q5 No → CONDITIONAL, and the headline risk. **The mirror
failure:** an external harness printed only TTM ("OCF recovered to ¥1,723m"), which hid that three
quarters of 2026 converted at 0.17. Each single window tells half the story. Caught by Mike's
external cross-check, not by any gate.

*Case 2 — Shenzhen International #43 (0152.HK) v1, 2026-11-09.* Toll-segment recurring profit was
taken as H1 × 2 = **HK$951m**; the FY25 segment figure was **HK$565m** (H1-25 484, so H2 ≈ +81,
because Shenzhen Expressway books year-end charges in H2). Recurring look-through base 451 → 65; EPV
floor 1.84 → 0.27. The headline SOTP was insulated (stake at market). Caught by a user-supplied
benchmark adjudication.

---

### 4. Wrong Share Class as Total
**Family:** Mechanical
**Frequency:** Specific to dual-listed Chinese, US dual-class, recently placed stocks.

**Cost:** 2-10x understatement of total shares.

**Prevention:** Sum all classes explicitly. Document each source. See Quick Reference: Share-Class Trap Cheat Sheet below.

---

### 5. Reconciliation Failure Bypass
**Family:** Mechanical
**Frequency:** When analyst skips Step 2.5 gate to "save time."

**Cost:** Variable but propagates everywhere downstream.

**Prevention:** Treat Step 2.5 as non-negotiable, not optional. Five minutes saved upstream can cost a full report rewrite downstream.

---

### INTERPRETIVE ERROR CLASSES (data meaning)

### 6. One-Time Items Treated as Recurring
**Family:** Interpretive
**Frequency:** Very common — especially for Chinese industrials (subsidies), HK conglomerates (asset disposals), cyclicals near peak.

**Cost:** Earnings overstated 10-30%; valuation correspondingly inflated.

**Prevention:** Step 3.5 normalized earnings bridge. Show reported → normalized explicitly.

**Asymmetric trap:** Management highlights one-time costs aggressively but quietly includes one-time gains. The analyst must independently identify both directions.

**The analyst's own asymmetry — and it is the harder one.** A gate built to catch one-time *gains inflating* earnings does not automatically fire on one-time *losses depressing* them. Both are Class 6; only the sign differs. The habit of asking "is this profit too good?" has no reflex counterpart asking "is this profit too bad?" — so a depressed print gets accepted at face value and read as operating deterioration. That is **Class 13**, and it is Class 6 running backwards through the analyst rather than through management.

**Case study — a gain year read as a no-gain year (Shenzhen International #43, found 2026-11-09).**
The 2026-06-24 initiation said FY25 attributable profit (HK$2,249m) reflected the *absence* of land
gains and normalized a "recurring base ~HK$1.3–1.6bn" from it. FY25 in fact contained **~HK$2,933m**
of after-tax land-preparation gains (plot 02-20-02 HK$2,878m + a HK$54m true-up on plot 02-20-04).
The figure the initiation relied on ("only RMB266m land transfer") was a different plot's
*land-premium contract price*. Ex land/REIT, attributable profit was −81.6 (FY24), −683.6 (FY25) and
−220.6 (H1-26) HK$m; the yield-backstopped WATCHLIST at FV ~HK$7.5 had no recurring base under it
(refresh: PASS, FV HK$3.75 ▲▲). **Root cause:** the FY25 segment table was never read; a Tier 3
narrative supplied the normalization, and an event (a contract price) was mistaken for a P&L
recognition (a gain). **Gate that should have caught it:** Check 4. It asks what is unusual in a
reported figure; it does not ask for the list of gain-generating events in the year. **Check 24**
(event-to-P&L tie, adopted 2026-11-10) supplies that question.

---

### 7. Aggregate Growth Mistaken for Per-Share Growth
**Family:** Interpretive
**Frequency:** Very common — Chinese tech, EV, biotech, recent IPOs.

**Cost:** Investment looks like a compounder but isn't for existing shareholders.

**Prevention:** Step 3.5 per-share scorecard. Always present both aggregate and per-share CAGR.

**Mental model:** Revenue grew 100% over 5 years but shares grew 100% too → per-share growth is 0% → no value created for owners.

---

### 8. Investment Portfolio Income Treated as Operating
**Family:** Interpretive
**Frequency:** Critical for HK conglomerates, insurance, holding companies, industrial with strategic stakes.

**Cost:** Operating quality misjudged; SOTP not applied when it should be; reported NI volatility mistaken for business volatility.

**Prevention:** Step 3.5 — separate operating and investing returns. Apply SOTP for holding companies.

**Case studies:** Fosun (headline loss dominated by mark-to-market, operations healthier); Tencent (investment portfolio is 20%+ of value but reported income line is noisy).

---

### 9. Goodwill / Acquired Growth Mistaken for Organic
**Family:** Interpretive
**Frequency:** Common — serial acquirers, M&A-led growth stories, post-IPO consolidators.

**Cost:** Moat assessment wrong (you can't "buy" a moat at peer multiples and create value).

**Prevention:** Step 3.5 — separate organic from acquired growth. Compute ROIC ex-goodwill.

**Tell-tale:** Goodwill > 50% of total assets; acquisitions every year; ROIC reported looks fine but ROIC ex-goodwill is mediocre.

---

### 10. Off-Balance-Sheet Obligations Ignored
**Family:** Interpretive
**Frequency:** Common — pension legacy, JV guarantees, VIE structures, factored receivables, operating leases.

**Cost:** True leverage understated; financial flexibility overstated; downside risk mismeasured.

**Prevention:** Step 3.5 — compute true net debt including pensions, leases, guarantees, JV proportionate debt.


### 11. Convertible / Hybrid Conversion Misread
**Family:** Interpretive
**Frequency:** Common — HK/China names financed via convertible bonds or convertible preferreds; warrant-heavy US names; post-restructuring capital stacks.

**Cost:** Two opposite failure modes. (a) **Missed live instrument** — a convertible/preferred not yet in the basic count is ignored → forward dilution understated, IV overstated. (b) **Misread completed conversion** — a convert that has already converted is mistaken for chronic dilution → conviction wrongly cut, or a flat basic EPS misread as an earnings problem.

**Prevention:** At Step 2.5/3.5, inventory every convertible bond, convertible preferred, and warrant. For each: (1) run the **if-converted test** — compute the fully-diluted share count and per-share IV; if overhang > 5%, value on a fully-diluted basis. (2) Check whether a conversion occurred **within the comparison window**. A completed conversion is a *one-time basic-share step-up, not recurring dilution* — anchor on diluted / fully-diluted per-share metrics, and judge the **value transfer separately** (conversion price vs IV at conversion; converting below IV is a one-off transfer to bondholders, usually small).

**Conversion-in-transit tells:** convertible-interest line drops to zero; weighted-average **basic** shares jump while **diluted** barely moves; the diluted-EPS note drops its prior-year convertible add-back (interest + assumed conversion).

**Case study:** Bosideng (3998.HK) H1 FY26 — profit attributable +5.3% but **basic EPS flat** (diluted +1.5%), driven by the US$275M 1% CB due 2024 converting into ~560M shares at HK$3.83 between the comparison periods. One-time; convert interest fell RMB 36.6M → 0; the diluted-EPS note dropped its convert add-back. Overhang now cleared; mild value transfer (converted below ~HK$5 IV). The trap was over-penalizing it as chronic dilution; correct read was a cleared one-off.

---

### 13. Non-Operating Swing Misread as Operating Deterioration
**Family:** Interpretive — the mirror of Class 6
**Frequency:** Any issuer carrying large associate stakes, an investment portfolio, or FX translation exposure: Tencent, Berkshire-style holdcos, HK conglomerates, insurers, China internet generally. Rises sharply in quarters where equity markets moved.

**Cost:** The verdict moves on a number that never touched the business. On Tencent Q2 FY26 this produced a one-notch conviction downgrade and a HK$50 fair-value cut, both reversed hours later on reading the primary release.

**The mechanism.** A headline profit line comes in far below consensus. The instinct — correctly trained by Class 6 — is that something in the operations has deteriorated. But the income statement below operating profit contains lines with no operating content at all: share of associates, investment gains/losses, FX translation, fair-value remeasurement. **A large negative swing in any of them can drag reported net profit to flat while operating profit is compounding double digits.**

```
Tencent 2Q2026, RMB m          2Q2026      2Q2025      Read
------------------------------------------------------------------
IFRS operating profit          67,276      60,104      +11.9%  HEALTHY
Share of associates/JVs        (9,993)      4,473      -14,466 SWING
Net gains from investments      11,184      2,638      +8,546
------------------------------------------------------------------
Profit attributable            56,022      55,628      +0.7%   "MISS"

The "miss" is a RMB14.5bn associate swing. Operating margin was
stable at 33%. Nothing in the operating business missed anything.
```

**The specific error made:** the flat bottom line was attributed to "real operating deleverage from AI opex and capex depreciation." That thesis was plausible, internally consistent with the capex story, and completely wrong — the AI spend was in fact *inside* operating profit, which grew 11.9%.

**Prevention — Check 19.** Before any interpretation of a profit surprise in either direction, decompose the bridge from operating profit to attributable profit line by line and state which portion is operating. **Only the operating portion may be used to characterise the business.** The non-operating portion is a Class 6 item and belongs in the normalisation bridge, not in the narrative.

**Why the existing gate did not fire:** Step 3.5 is entered with reported earnings in hand and asks whether they are *overstated*. It has no symmetric prompt for understatement. Check 19 supplies it.

**Case study:** Tencent (0700.HK) Q2 FY26 refresh v2 → v3, 2026-08-12, corrected within the same session.

**Sub-case — the tax line (Intuit Q4 FY26).** Net income −4.7% while pretax income rose ~47.5%: the
prior-year quarter carried a −$15M discrete tax benefit against +$177M of tax this year, on top of a
~$300M restructuring charge. Nothing operational deteriorated. Tax sits below operating profit and
swings the headline just as an associate does — **bridge through pretax income before reading net
income**. Full procedure: `references/quarterly-profit-bridge.md`.

---

### 14. Signal Inferred From an Absence, Without a Base Rate
**Family:** Interpretive
**Frequency:** Any time a narrative is built on what management *did not* do — no dividend, no guidance, no buyback, no disclosure, no comment. Wire-service coverage actively encourages this by reporting non-events as bullet points.

**Cost:** An entire governance thesis constructed on nothing, and — worse — pointed in the wrong direction. The inference is unfalsifiable from the current filing alone, because absence looks identical whether it is a change or a constant.

**The mechanism.** An earnings flash prints "DID NOT DECLARE INTERIM DIVIDEND." Read as a change, it implies management withheld a distribution it would normally make, which supports a story about capital being diverted elsewhere. **But Tencent has never paid an interim dividend** — it declares a single annual dividend each March. The flash was reporting a structural constant as though it were an event.

**And the inference ran backwards.** The conclusion drawn was "management is prioritising AI investment over shareholder distribution." In the same quarter, buybacks were **HKD16.9bn, up 122% quarter-on-quarter** from HKD7.6bn. Distribution had increased sharply. The absence was not merely uninformative; the available evidence pointed the other way and was not sought because the narrative already felt complete.

**Prevention — Check 18.** For any inference of the form "management did not do X," confirm X occurred in **at least two of the prior four comparable periods** before treating the absence as information. If it did not, the absence is a constant, and the correct number of words to spend on it is zero.

**Corollary — an absence never stands alone as evidence.** Where the absence is genuine (X did happen before and has stopped), pair it with the *presence* evidence on the same question before concluding. "No dividend" and "buyback doubled" are the same question — capital returned to shareholders — and only the pair answers it.

**Case study:** Tencent (0700.HK) Q2 FY26 refresh v2, 2026-08-12. Diagnosed and corrected the same session on reading the primary release.

---


### 15. Stale Quote Accepted as the Live Price
**Family:** Mechanical — and the only mechanical input with no reconciliation gate until now
**Frequency:** Any session that fetches a price from a Tier 3 quote page. Rises sharply for names
with no Google Finance listing, after long weekends/holidays, and on names that are falling fast
(the stale number is always *higher* than the truth, flattering MoS-to-floor in the wrong direction).

**Cost:** Every price-relative output is wrong at once — MoS, upside, reverse DCF, the
price-versus-floor statement, which entry zone and tripwire has fired. Fair value is untouched, so the
model *looks* healthy.

**The mechanism.** The share count is reconciled through four anchors because a wrong count is
expensive. The price is equally expensive and arrives last, from the least reliable tier, after the
analysis is mentally finished — so it gets the least scrutiny of any input. A cached page renders a
current-date template around old data, and the header is what gets read.

**The specific error made (GWM 2333.HK, 2026-10-08):**

```
Quoted:   HK$8.64  "Closed·10/07"   (Investing.com)
Truth:    HK$7.115  7-Oct close      (user-supplied, corroborated)
Error:    +21%

Signals on the SAME page and in the SAME record, all ignored:
  • page FAQ: "As of Jul 12, 2026"            → P1 timestamp conflict
  • page 52-wk low HK$8.23                    → P3: file already held HK$7.58 (11-Sep)
  • company Sep buybacks ~HK$7.40             → P4: a +14% "rise" against own buyback prices
  • conflict noticed, written as "▲ single-source", USED ANYWAY
```

**The uncomfortable part — same shape as Class 13/14.** The refresh ran Check 19, the reverse DCF,
the ±20% band, and flagged its own price as single-source. Every gate passed. The ±20% band even
contained the true price — but it tests *verdict* robustness, and the errors that mattered were
statements of position against fixed levels (the EPV floor), which no band protects.

**Prevention — Check 20.** Before any live price enters a calculation, run P1–P5 (data-sources.md
"Live Price Verification Gate"). **A source that fails a check is rejected, not flagged.**

**Case study:** Great Wall Motor (2333.HK) H1 FY26 thesis refresh, 2026-10-08 → corrected 2026-10-09
on Mike's challenge. FV and floor unchanged; MoS 30% → 42%; "at the floor" → "15% below it";
reverse DCF −0.1% → −3.0%.

### 16. Non-Operating Asset Asserted, Not Computed (Partial-Tag Treasury and Unreconciled Add-Backs)
**Family:** Mechanical — the numerator twin of Class 1, and the arithmetic sibling of Class 12
**Frequency:** Every issuer whose treasury sits outside the "cash and cash equivalents" line: China
internet (Trip.com, Alibaba, PDD, NetEase, Tencent, Kuaishou), HK industrials holding wealth-management
products, Japanese cash-rich compounders holding time deposits. Also any method basis that states a net
cash or stakes figure in prose.

**Cost:** Moves fair value by more than any operating assumption, with the operating model untouched.
On TCOM #29 it produced a 21% fair-value fall ($57.00 → $44.74) in which the operating business moved
by $0.04B. Nothing flagged it.

**The mechanism — two failures that compound.**

```
1. PARTIAL-TAG EXTRACTION   "Net cash" is built from the single XBRL concept
                            CashAndCashEquivalents. For PRC issuers that line is
                            often a minority of treasury. Term deposits, short-term
                            investments and held-to-maturity wealth products sit
                            on separate lines and silently drop out.

2. ASSERTED ADD-BACK        Each valuation method states its non-operating add-on
                            in prose ("net cash RMB X", "listed stakes RMB Y after
                            20% haircut"). Nothing recomputes X or Y from the
                            balance sheet, and nothing checks that two parts of the
                            same analysis agree with each other.
```

**The specific errors made (TCOM, 31-Dec-2025 balance sheet, RMB B):**

```
                                        Sep-23 run   Oct-19 run   Correct
Cash and equivalents (ex-restricted)       39.848       39.848      39.848
Short-term investments                      —            —          32.007
Held-to-maturity deposits / products       27.302        —          27.302
Less: total debt (19.335 + 11.430)        (30.765)     (30.765)    (30.765)
---------------------------------------------------------------------------
Net cash                                   36.385        9.083      68.392
Issuer's own published liquidity: RMB105.8B (incl. restricted) — reproduced only by "Correct"

Oct-19 run, same analysis:  stakes in the DCF/EPV basis = RMB17.92B after 20% haircut (~$3.2B gross)
                            stakes in its exposure test    = ~$1.70B gross
                            → two figures for one asset, unflagged
```

The October record should have read roughly **$52–58**, not $44.74 — a $7–13/share understatement on
the run that was meant to be the correction.

**The uncomfortable part — the diagnosis repeated the error.** The comparison written to explain the
drop accepted the single-tag XBRL figure as truth and concluded the *older* run had "never deducted the
debt." It had. Rebuilding both numbers from balance-sheet components took one line of arithmetic and
reversed the conclusion. **A diagnosis that names one run "the correction" must first rebuild both
figures from primary components** — agreement with Tier 1 XBRL is not agreement with the balance sheet
when the XBRL concept is narrower than the economic quantity.

**Second finding — the comparison's "September run" did not match the September report.** The
command-center row and report use pro-forma net cash RMB68.9B and 659.4M diluted shares; the comparison
carried RMB36.38B and 632.33M with the same non-operating *total*, so it was a re-derivation, not the
record. **Provenance:** the 2026-10-19 run, its $44.74 figure and the comparison came from a pipeline
outside this project. None of them is in the command center, whose TCOM row is still the 2026-09-23
$57. Before diffing two runs, confirm both exist in the record.

**Prevention — Check 21.** R1, R2 and R4 are enforced in `scripts/scenario_dcf.py` via its `treasury`
block; the rest are manual.

**Case study:** Trip.com (TCOM / 9961.HK) #29, runs 2026-09-23 and 2026-10-19; diagnosed 2026-10-21 on
Mike's challenge to an automated comparison.

---
### OMISSION ERROR CLASSES (data never gathered)

### 12. Balance-Sheet Value Omitted Because It Never Touches Operating Profit
**Family:** Mechanical (omission) — with an Interpretive second stage
**Frequency:** Any issuer where non-operating assets are a material share of market cap: China internet, HK conglomerates, insurance, holdcos, cash-rich compounders. Class 8 covers portfolio *income* misread as operating; **this class covers the portfolio itself never being counted at all.**

**Cost:** The most expensive error class discovered to date *by mechanism*, because it is silent. A wrong share count fails Anchor 1 and announces itself. An omitted asset produces a fully self-consistent DCF, EPV and peer comparison that are simply built on the wrong denominator of value. Nothing in the model complains.

**The three-stage failure, all three of which occurred on TME:**

```
STAGE 1  OMITTED       Asset never enters the valuation at all.
                       (v1: RMB 22.8bn / US$3.3bn portfolio = ~23% of
                        market cap, valued at zero across DCF/EPV/peer)

STAGE 2  GUESSED       Omission caught, but the annual report is not read.
                       A placeholder discount is invented to cover the
                       unknown — and the guess embeds its own thesis.
                       (v2: "opaque Tencent-affiliated private holdings"
                        → punitive 20% haircut)

STAGE 3  READ          The filing dissolves the guess. On TME every one of
                       the four stated grounds for the haircut was false:
                       the holdings are Spotify + Universal + Warner, all
                       exchange-listed, all liquid, and 100% held offshore
                       outside PRC capital controls. Discount 20% → 0-10%.
```

**Prevention — the Step 2.5 upgrade (see Check 15).** Step 2.5 was written as a *share-count* reconciliation. That is the denominator of per-share value; this class attacks the numerator. Both halves must be swept: **every balance-sheet line that carries equity value but never passes through operating profit must be listed and valued explicitly, or explicitly written to zero with a stated reason.**

**Prevention — the second-stage rule.** Where the composition of a material line is unknown, a discount is *not* a substitute for reading the filing. A guessed haircut feels conservative and is not: it is an unexamined thesis carrying the same weight as a researched one, and on TME it happened to be wrong in the favourable direction — which is simply the other way to be wrong.

**Directional warning:** correcting this class is not automatically bullish. The same sweep that added US$3.3bn of portfolio to TME also surfaced an **unrecognised withholding liability of RMB 1,725mn** on undistributed PRC profits that v1 and v2 had both missed. Sweep the liability side with the same discipline; the point is completeness, not a better answer.

**Case study:** Tencent Music (TME) v1 → v3, 2026-05-13 → 2026-08-11. Portfolio omitted entirely in v1; discounted on a guess in v2; decoded in v3 from the 20-F (Spotify + UMG + WMG). Book value per ADS had also never been computed across either prior version — **P/B 1.27×, book alone covering 76% of market cap**, a hard floor that went unrecorded for three months. Related: Tencent (#1) is flagged under Class 8 for the same portfolio being *noisy in the income statement*; TME is the case where it was *missing from the balance sheet*. One asset class, two distinct failure modes.

---

## Process Behaviors to Reinforce

### The source-tier ladder — a conclusion may not outrank its source

The existing rule says a deep dive needs an annual report. That rule has a floor below it that went
unwritten until it was breached: **wire-service earnings flashes cannot support a verdict change of
any size.**

```
TIER 1  ANNUAL REPORT      20-F / HK annual report / 年报
        Supports:          full deep dive, initiation, moat & composition work
        Has:               notes, segment detail, share structure, entity-level cash

TIER 2  QUARTERLY RELEASE  issuer's own press release + condensed statements
        Supports:          thesis refresh, earnings reaction, verdict CHANGE
        Has:               full income statement, balance sheet, MD&A, footnote
                           definitions, management commentary
        Lacks:             notes, composition, related-party detail

TIER 3  WIRE FLASH         First Squawk / Futubull / CNBC / MarketScreener
        Supports:          PRICE REFRESH and a dated "headline logged" note
        MUST NOT SUPPORT:  conviction, fair value, entry zone, cap, verdict
        Has:               headline aggregates, usually accurate
        Lacks:             YoY BASES, the operating/non-operating split, footnote
                           scope definitions, everything that decides whether a
                           miss is core or noise
```

**The rule:** when a result has printed but the issuer's own release has not been read, record the
price, log the headline, and mark the entry **PENDING-PRIMARY**. No conviction, fair-value,
entry-zone or cap field may move. `PENDING-PRIMARY` is a legitimate terminal state for a session —
it is *more* informative than a number derived from a source that cannot carry it.

**Why flashes fail in a specific, predictable way.** They are not inaccurate; every headline
aggregate in the Tencent flash was right. They are *incomplete along exactly the dimensions that
determine meaning*:

| Flash gives | Flash omits | What the omission caused |
|---|---|---|
| Segment revenue level | The prior-year base for that segment | Domestic games read as +11%; actual **+17%** |
| Attributable net profit | The operating / non-operating split | A 14.5bn associate swing read as operating deleverage (Class 13) |
| "No interim dividend" | Whether one was ever paid | A governance thesis built on a non-event (Class 14) |
| Capex level | Cash-flow context and prepayment split | FCF assumed "lower"; actual **negative**, but **+37.6bn ex-prepayments** |
| — | The issuer's own footnote definitions | Scope of "New AI Products" (Xiaowei added) unknown |

**Cost when ignored, measured:** Tencent 2026-08-12. A refresh built on Tier 3 cut conviction
8.5 → 7.5, fair value HK$700 → 650 and the cap 10% → 8%. The Tier 2 release, read four hours later,
re-rated in the *opposite* direction on two of three drivers (conviction → 8.0, FV → HK$670,
cap → 9%) and corrected three factual errors. **Three of the five items the refresh itself flagged
as "pending verification" resolved favourably — including the single most important one, the ex-AI
disclosure, which was not merely preserved but accelerating (+17% → +19%).**

**The uncomfortable part.** The v2 refresh was internally rigorous. It ran the sell-trigger tests,
scored them honestly, documented the partial trigger, cut conviction rather than rationalising, and
listed its own open items. Every gate in this file passed. **A correctly executed analysis of an
insufficient source produces a confident wrong answer with no error signal anywhere** — which is
precisely the Class 12 property (silence) reappearing at the level of sourcing rather than at the
level of a balance-sheet line.

**Corollary — a same-session correction is a success, not an embarrassment.** The verification step
exists to do this. What must not happen is the correction never occurring because the deliverable
already read as finished. Where a re-rate has been published on Tier 3 and Tier 2 later contradicts
it, **supersede in place**: one dated entry carrying the correction inside it, not two dated entries
contradicting each other.

### Quarterly filings cannot support a deep dive — they have no notes

A quarterly release carries the three statements and little else. **The notes are where composition
lives**, and composition is where the errors hide. Everything below requires the annual report
(20-F, HK annual report, A-share 年报) and cannot be answered from a quarterly:

```
Investment / FVOCI composition        Related-party terms and pricing
Share-class structure and voting      Undistributed profits and withholding
Entity-level cash location            Segment detail below the headline split
Content / minimum-guarantee commitments   Purchase price allocation on acquisitions
```

**Rule:** a "full deep dive" label requires at least one annual report in the source trail. Working
from quarterlies alone produces at best an *earnings-reaction* note, and the honest move is to say
so and name the gaps rather than to let the deliverable's title overstate its foundation.

**Cost when ignored:** TME v1 and v2 were both built on quarterly releases. v1 omitted a US$3.3bn
portfolio; v2 caught the omission but, still without the 20-F, replaced it with a guess. The single
20-F read in v3 closed **twelve** open items at once — portfolio composition, entity-level cash,
withholding liability, share-class structure, VIE quantification, book value, three-year audited
trajectory, goodwill baseline, and more. One filing, three months late.

**Corollary — state the tier before starting, not after.** When the person asks for a deep dive and
only quarterlies are in hand, say which questions can be answered now, which need the annual report,
and offer to fetch it. That conversation costs one message and prevents a mislabelled deliverable.

### Validate new rules by sweeping backwards, not by waiting forwards

When a rule is derived from a single case, the instinct is to mark it unvalidated and wait for the
next name that triggers it. **Sweep the existing book instead.** The retrospective run is faster,
it is bounded (the population is known), and it tests the rule against more variation than any
single future case will.

*Derivation, 2026-07-27.* Amendment #13 was adopted with "validates on the next issuer carrying
perpetual or AT1 capital." Sweeping the seven financials already in coverage instead produced,
within hours: (1) **two defects in the rule itself** — no classification gate, no resolution
statement — either of which would have generated false findings for months; (2) confirmation that
**no existing entry was corrupted**; and (3) a **larger, unrelated error** on ICICI's P/B
denominator that no #13-triggered future case would ever have surfaced.

The general form: **a rule derived from one case encodes that case's peculiarities as though they
were general.** Only contact with the rest of the population separates the two, and that population
is already sitting in the book.

*The pre-, during- and post-analysis checklists and "When Challenged" moved to `checks-index.md` §8 (read at Stage 0), 2026-12-11.*

---

## Interpretive Error Recognition Patterns

Unlike mechanical errors (which fail loudly via reconciliation), interpretive errors fail quietly. Train pattern recognition for these specific tell-tales:

### Pattern: "It's growing fast but per-share economics are flat"
**Trigger:** Revenue grew at 15% CAGR but EPS grew at 6% over 10 years
**Diagnosis:** Heavy dilution — frequent equity issuances or M&A paid in stock
**Response:** Capital allocation history audit. Was equity issued above or below IV?

### Pattern: "The reported earnings look great this year"
**Trigger:** YoY earnings spike of 30%+ with no obvious operational reason
**Diagnosis:** Likely one-time gain — asset disposal, FV remeasurement, tax benefit, subsidy
**Response:** Read income statement bottom-up. Identify the source of the spike. Normalize.

### Pattern: "ROIC looks fine but operating margins are mediocre"
**Trigger:** Reported ROIC 12% but operating margins 5%
**Diagnosis:** Asset turnover doing the heavy lifting, OR investment income inflating numerator
**Response:** Decompose ROIC into operating ROIC and contribution from investments.

### Pattern: "Cash conversion is below earnings consistently"
**Trigger:** OCF / NI < 0.8 for 3+ years
**Diagnosis:** Earnings quality issue — working capital building, aggressive accruals
**Response:** Working capital trend analysis (Class 4 in Step 3.5).

### Pattern: "The market cap is far below what the parts obviously add to"
**Trigger:** Headline P/E looks merely cheap, but cash + investments + a recently acquired subsidiary approach or exceed half of market cap
**Diagnosis:** Either (a) the non-operating assets are being ignored by the market — a real opportunity; or (b) *you* are about to ignore them, which is Class 12. Run the inversion before deciding which.
**Response:** Strip the balance sheet from the market cap layer by layer and read what is left for the operating business alone, then test that residual against a reverse DCF. TME: US$14.95bn less net cash US$5.67bn less portfolio US$2.84bn less Ximalaya at cost US$2.40bn leaves **US$4.04bn against ~US$1.48bn of TTM earnings = 2.7×**, implying ~−8%/yr in perpetuity for a segment growing +11%. The two statements cannot both be true, and the gap is the margin of safety. Note the asymmetry: this pattern is also how a *value trap* presents, so the residual multiple must be paired with evidence the core is not actually shrinking.

### Pattern: "An acquisition closed mid-quarter and the growth still looks weak"
**Trigger:** A material acquisition consolidates, yet reported revenue growth barely moves — prompting "did the prior-year base get restated?"
**Diagnosis:** Under IFRS 3 (and ASC 805) consolidation is **prospective**: the comparison base contains none of the acquired entity, so the contribution is purely additive and the base was *not* inflated. Weak growth despite the deal means (a) partial-period consolidation, (b) the target is smaller than assumed, or (c) an offsetting decline elsewhere — usually more than one.
**Response:** Build the bridge in absolute currency, not percentages, and count the **days consolidated**. TME Q2 FY26: deal closed 18-May so only 44 of 91 days (48%) consolidated, contributing RMB407mn; organic music-related added ~RMB380mn; **social entertainment subtracted RMB260mn** — netting to +RMB490mn, +5.8%. Pro-forma a full quarter the print is ~+11.0%. Then compute what the *first full quarter* must show and pre-commit it as the validation quarter (TME: Q3 FY26 must print >+12%, and below that the composition explanation is falsified).

### Pattern: "Operating earnings are stable but reported NI swings wildly"
**Trigger:** Operating profit 800-1000 range; reported NI 200-1800 range
**Diagnosis:** Investment portfolio mark-to-market dominating reported NI
**Response:** Separate operating from investing. Likely needs SOTP valuation (Class 3).

### Pattern: "Profit missed badly but operating profit grew double digits"
**Trigger:** Attributable net profit flat or down versus a consensus miss of 5%+, while operating profit is up 10%+ and operating margin is stable
**Diagnosis:** The miss lives below operating profit — associates, investment marks, FX, or a tax one-off. **Class 13.** The business did not miss; the portfolio did.
**Response:** Run Check 19 and state the operating/non-operating split in currency before writing any sentence about the business. Tencent 2Q2026: attributable profit +0.7% against operating profit **+11.9%** with margin stable at 33%, the entire gap being a **RMB14.5bn** swing in share of associates (−9,993 vs +4,473). Then ask the standing question: if the non-operating drag recurs, reported EPS stays depressed and the headline P/E stays misleading in the expensive direction — flag it as a monitoring item rather than re-deriving it each quarter.

### Pattern: "Management didn't do X this quarter"
**Trigger:** A draft sentence built on a non-event — no dividend, no guidance, no buyback, no comment, a disclosure "notably absent"
**Diagnosis:** Possibly **Class 14**. Absence is indistinguishable from constancy without a base rate, and wire coverage reports structural constants as though they were events.
**Response:** Run Check 18 — did X occur in ≥2 of the prior 4 **comparable** periods? If no, delete the sentence entirely. If yes, pair it with the presence-side evidence on the same question before concluding. Tencent 2Q2026: "no interim dividend" is a constant (annual dividend only, every March), and the presence side — buybacks **+122% QoQ to HKD16.9bn** — pointed the opposite way to the conclusion drawn from the absence.

### Pattern: "Growth came almost entirely from acquisitions"
**Trigger:** 5-year revenue CAGR 12%, but acquisitions contributed 9% of that
**Diagnosis:** Organic growth is only 3% — moat may be weaker than reported growth suggests
**Response:** Compute organic-only growth and operating margins (Class 8).

### Pattern: "Non-GAAP earnings are way higher than GAAP"
**Trigger:** Adjusted EPS $5.00; GAAP EPS $1.50
**Diagnosis:** Either (a) genuinely non-recurring items (acceptable) or (b) SBC and amortization add-backs (suspect)
**Response:** Reconcile each adjustment. SBC is real expense.

### Pattern: "Strong dividends in HK but tiny EPS coverage"
**Trigger:** DPS 0.50, EPS 0.45, payout > 100%
**Diagnosis:** Dividend funded by debt, asset sales, or capital reduction — unsustainable
**Response:** Check dividend coverage from FCF (not earnings) over 5+ years.

### Pattern: "Big asset disposal in cash flow but no gain in NI"
**Trigger:** Sold subsidiary or property for $X, but NI didn't move
**Diagnosis:** Sold at or below book value — could be value-destructive or could be intelligent capital recycling
**Response:** Compare disposal price to book value and to market comparables.

### Pattern: "Promoter holding declining over time" (India)
**Trigger:** Indian company; promoter stake fell from 65% to 45% over 5 years
**Diagnosis:** Either dilution from QIPs, sales by promoter (often distress), or pledged shares sold
**Response:** Check pledging status, equity issuance history, and any forced sales.

### Pattern: "Net income rose but basic EPS is flat (or basic and diluted EPS diverge)"
**Trigger:** NI up mid-single-digits, basic EPS ~0%, diluted EPS +1-2%; or weighted-avg basic shares jump while diluted barely moves
**Diagnosis:** A convertible (bond or preferred) likely converted — shares crossing from *potential* (diluted-only) to *actual* (basic). Not chronic dilution; not an earnings miss.
**Response:** Confirm via the convert-interest line (→ 0) and the diluted-EPS note (add-back dropped). Anchor on diluted per-share growth; assess conversion price vs IV for value transfer; mark the overhang cleared going forward.

---

## Change log

Moved to `CHANGELOG.md` (2026-12-11), with every earlier entry.
