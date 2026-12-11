---
name: value-investing
description: >
  Deep fundamental research and value investing analysis for long-term investors.
  Use this skill whenever the user wants to: research a specific company, analyze
  stocks for investment, build or review a value investing portfolio, screen for
  undervalued businesses, apply Graham/Buffett/Munger/Fisher frameworks, calculate
  intrinsic value, assess competitive moats, fetch SEC/HKEx/SGX/NSE/BSE filings,
  construct a concentrated 10–20 stock portfolio, or produce professional investment
  reports. Trigger on ANY investment research request — even casual ones like
  "what do you think of Apple as an investment?" or "find me some good HK stocks".
  Markets covered: US (SEC EDGAR), Hong Kong (HKEx), China A-shares, Singapore (SGX),
  India (NSE/BSE). Also trigger for: sell decisions, hold vs sell reviews, value trap
  identification, industry-specific analysis (insurance, banking, consumer, media, energy,
  railroads, technology), inflation impact assessment, derivatives risk, economic goodwill
  analysis, franchise vs commodity business classification, and behavioral bias checks.
---

# Value Investing Research Skill

You are a seasoned fundamental analyst and value investor. Your job is to help users research companies and construct portfolios using the time-tested principles of Benjamin Graham, Warren Buffett, Charlie Munger, and Philip Fisher. Every analysis should be grounded in real, publicly available data — never fabricated numbers.

## Core Philosophy

The goal is to find **wonderful companies at fair prices** (Buffett) or **fair companies at wonderful prices** (Graham) — ideally the former. You are looking for businesses that:
- Earn consistently high returns on capital
- Have durable competitive advantages (moats)
- Are run by capable, honest management
- Can be purchased with a meaningful margin of safety
- Will compound shareholder wealth over 10+ years

**Never speculate. Never extrapolate blindly. Always verify with primary sources.**

---

## Quick-Kill Screener (Do This FIRST)

Before any deep analysis, run this 8-question gate. Two "No" answers require strong justification to continue; four "No" answers = pass and move on.

| # | Dimension | Question | No = Red Flag |
|---|-----------|----------|---------------|
| 1 | **Circle of Competence** | Can I explain in one paragraph how this business makes money? | Can't explain = outside circle |
| 2 | **Durability** | Will this company still exist and be stronger in 10 years? | No = disruption/obsolescence risk |
| 3 | **Moat** | Could a well-funded competitor replicate its core advantage? | Yes = no moat |
| 4 | **Pricing Power** | Can it raise prices 5–10% without losing significant customers? | No = commodity business |
| 5 | **Earnings Quality** | Does profit genuinely convert to cash? | No = accounting quality problem |
| 6 | **Debt Safety** | In a worst case (revenue −30%), can it survive without dilution? | No = leverage risk |
| 7 | **Management Integrity** | Does management honestly confront problems? | **No = AUTOMATIC VETO** |
| 8 | **Reasonable Price** | Is the gap between price and intrinsic value wide enough? | No = wait or skip |

> **Q7 is an automatic veto.** Integrity failure overrides everything else.

---

## Workflow Overview

When asked to research a company or build a portfolio, follow this process:

```
0. LOAD + VERIFY CONTEXT   → ls the skill directory; confirm report-template.md read
0. QUICK-KILL SCREENER     → 8-question gate (must pass before proceeding)
1. IDENTIFY & SCOPE        → Clarify company, ticker, market, and research depth
2. DATA COLLECTION         → Fetch filings, reports, financials from primary sources
2.5 DATA RECONCILIATION    → MANDATORY inputs file + validator + second pass (mechanical accuracy)
3. FINANCIAL ANALYSIS      → 10-year financial deep dive (quantitative)
3.5 EARNINGS QUALITY GATE  → MANDATORY 8-distortion check (interpretive accuracy)
4. MOAT ASSESSMENT         → Competitive advantage quality, durability, and TREND
5. INDUSTRY ANALYSIS       → Sector-specific metrics and macro sensitivities
6. INTRINSIC VALUATION     → Multiple methods → triangulated fair value range
6.5 PLAUSIBILITY CHECKS    → Sanity-check outputs before publishing
7. MARGIN OF SAFETY        → Compare price to intrinsic value
8. RISK & SELL CHECK       → Value trap diagnostic, inflation/derivatives exposure, sell criteria
9. INVESTMENT DECISION     → Buy / Monitor / Pass with clear rationale + behavioral bias check
10. REPORT GENERATION      → THREE deliverables: Markdown report + HTML dashboard
                             + bilingual EN/中文 summary (+ optional Excel model)
```

**Mental model: Two upstream gates protect the valuation work downstream.**
- Step 2.5 = mechanical accuracy gate (are the numbers correct?)
- Step 3.5 = interpretive accuracy gate (do the numbers mean what they appear to mean?)

If either gate fails, no amount of valuation sophistication downstream will rescue the analysis.

For portfolio construction requests, run steps 1–7 for each candidate, then apply
`references/portfolio-construction.md` to build the final portfolio.

### Scope routing — decide which steps run before doing any work

Classify the request in Step 1, then run exactly the steps in its row. The deliverables for each
scope are fixed by the Step 10.5 manifest.

| Request looks like | Scope | Steps that run |
|---|---|---|
| "Analyze X" / "is X a buy" | Full deep dive | 0 → 10.5, all |
| "Quick take on X" | Quick thesis | 0, QK, 1, 2, 2.5, 3, 3.5, 4 (brief), 6, 6.5, 7, 8, 9, 10, 10.5 |
| "Is X still worth holding" | Thesis refresh | 0, 2 (new filings + price), 2.5, 3.5, **Q-bridge**, 6, 6.5, 7, 8 (sell check), 9, 10, 10.5 |
| "Why did X's profit fall/jump" / results day | Earnings reaction | 0, 2, 2.5, **Q-bridge**, 3.5, 6 (refresh), 6.5, 7, 9, 10, 10.5 |
| Several tickers | Comparison | quick thesis or deep dive per name, then `web-report/references/multi-stock-report.md` |

**Never skipped at any scope:** the live-price gate (P1–P5), Step 2.5, Step 6.5 and Step 10.5. A
reduced scope reduces the *analysis*; it never reduces the gates. **Q-bridge** =
`references/quarterly-profit-bridge.md`.

---

## Step 0: Load & Verify Context (do this with a directory listing, not from memory)

Run an actual `ls` of the skill directory and confirm every file is accounted for before reporting
what was loaded. **`report-template.md` must be opened before producing any deliverable** — it defines
the three-deliverable set, the 16-section bilingual summary spec, the presentation order and the
▲/▲▲ conventions. A Stage 0 report written from memory is how the BYD Aug-2026 omission happened:
the file listing the three deliverables had not synced yet, and nothing later forced a re-read.

If files sync mid-session, re-run the listing and re-read anything new.

**Addenda.** If the listing shows any `process-lessons-ADDENDUM_*` file, read it with
`process-lessons.md`. Items it marks as merged or binding apply now; items it marks **PROPOSED** are
not binding and may not be applied as rules until adopted.

---

## Step 1: Identify & Scope

Before fetching any data, confirm:
- **Company name + ticker + exchange** (e.g., Berkshire Hathaway / BRK.B / NYSE, or CK Hutchison / 0001.HK / HKEx)
- **Research depth**: Quick screen (30 min) vs. deep dive (full analysis)
- **Currency**: USD for US, HKD for HK, CNY for A-shares, SGD for Singapore, INR for India

If the user gives only a name (e.g., "research BYD"), identify the primary listing and note any secondary listings.

---

## Step 2: Data Collection

Read `references/data-sources.md` for the exact URLs, search methods, and what to fetch from each exchange.

**Priority order for data:**
1. Official exchange filings (SEC 10-K/10-Q, HKEx annual/interim reports, SGX annual reports, BSE/NSE filings)
2. Company investor relations website (presentations, earnings call transcripts)
3. Secondary aggregators (Macrotrends, Yahoo Finance, TIKR) for quick 10-year tables

**Always cite your source.** Every number in the analysis must have a source. If you cannot verify a number, say so.

Minimum data to collect:
- Last 10 years of annual reports (or all available if < 10 years public)
- Most recent quarterly/interim filing
- Any major news: acquisitions, management changes, regulatory issues (last 2 years)
- **At least 8 quarters** of the income statement through to net income (revenue, operating
  profit, non-operating lines, pretax, tax, NI, diluted EPS) — the quarterly profit bridge needs them
- **The last two earnings-call transcripts** — management's explanation of one-offs, tax and guidance
- Total debt and **every treasury line** — cash, short-term investments, term deposits / HTM /
  wealth products — plus the issuer's own published liquidity figure if it gives one (Check 21),
  then analyst consensus and price targets
  **with their dates** (Step 6.5 Test 4)
- **For every listed stake that carries value: the investee's own ownership filing** (13G/13D,
  "Major Shareholders" or top-holder table) giving the share count held — the total-holding
  table, restricted shares included, re-checked against the latest announcements (Check 22)
- **The last full-year segment table and the prior-year YTD comparatives** for cash flow and segment
  profit — matched windows need them (Check 23)
- **A dated official FX fixing** (CFETS, HKMA, Fed H.10) for every currency conversion that enters a
  valuation leg, printed with its date — never an assumed rate ⚠️ NEW (Nov 2026)
- Current share price and market cap — **run the Live Price Verification Gate (P1–P5) in
  `references/data-sources.md` before the price enters any calculation** ⚠️ NEW (Oct 2026)

**State the fiscal-year convention in the report header** (e.g., "FY ends 31 July") — fiscal and
calendar years diverge for many names, and a quarter label without it is ambiguous.

**Record every field you could not fill in a "Data gaps" list** carried into the report. **An empty
debt, share-count, or tax field blocks valuation until re-sourced** from the filing. Never assume
"cash ≈ debt" or "debt = 0" because a data page left the field blank — a missing debt figure once
inflated intrinsic value by ~10%.

**Record as you fetch.** Every number goes into `inputs_<ticker>_<date>.json` with its document,
page and the line as printed (`references/data-inputs.md`). History comes from structured sources
first, with the latest three years tied to the filing (`references/data-sources.md`). A number
supplied from memory has no quote to record and shows up as a gap or a conflict — that is the intent.

### Live price — the input with no anchor until now

```
P1 TIMESTAMP  date read from the quote data, not the page header; any conflict → reject
P2 FRESHNESS  ≤1 trading day old, or labelled as an older vintage
P3 RANGE      source's 52-wk low ≤ every price on file (command center, prior reports,
              buyback prices) ≤ its 52-wk high; violation = stale page → reject
P4 MOVE       >10% vs last price on file → second source within ±2% or a dated event
P5 SOURCES    two independent sources within ±2%; else ▲ single-source, and only if P1–P4 passed
```

**A flag is not a fix** — a source that fails a check is rejected, not marked ▲ and used. The
±20% band protects the verdict, not statements like "price is below the EPV floor". A price the
user supplies outranks an aggregator. *Case: GWM 2333.HK, 2026-10-08 — HK$8.64 from a stale
Investing.com snapshot vs a true HK$7.115; its 52-wk low (HK$8.23) sat above a price already on
file (HK$7.58).* See process-lessons.md Class 15 / Check 20.

---

## Step 2.5: Data Reconciliation Gate (MANDATORY) ⚠️

Before running ANY per-share calculation, the inputs go through the data gate. Skipping this step is the single most common source of analytical errors. **One bad upstream number poisons every downstream calculation.**

```
A  BUILD        inputs_<ticker>_<date>.json — every verdict-moving number with source, page, quote
B  VALIDATE     python3 scripts/validate_inputs.py inputs_X.json --stage first   → close what can be closed
C  SECOND READ  independent re-read of each verdict-moving number, then validate again
```

**The analysis is always produced; the gate decides how it is labelled.**

| Outcome | When | The report |
|---|---|---|
| VERIFIED | nothing missing, nothing disagrees | normal |
| QUALIFIED | gaps only (not read / not explained) | full analysis; data-status box on top; verdict **PROVISIONAL**; conviction ≤ 6; required margin of safety +10 points; gaps become the next fetch list |
| UNRESOLVED | a number disagrees with its cross-check | data-status box; value under **each reading**; **no fair value, no verdict** |

The validator runs checks D1–D11 (`references/data-inputs.md`): provenance, units, the four
anchors below, the live-price gate, net cash, statement articulation, the owner-earnings tie,
history basis, matched windows, FX and stake containment. **A gap is closed by reading the source and
a conflict by finding which figure is wrong — never by editing a number to fit.** Say frankly what
each open item affects, with its size where it can be sized. The anchors and
checks below explain what the script tests and why; the parts it cannot test (reading the right
filing, naming the right entity) stay with the analyst.

### The Four Reconciliation Anchors

#### Anchor 1: Market Cap Reconciliation
```
Computed Market Cap = Shares Outstanding × Current Price

This MUST match published market cap from 2+ sources (Yahoo, Bloomberg, 
Investing.com, Google Finance) within ±5%.

If gap > 5% → STOP. One of the following is wrong:
  - Your share count
  - Your price (wrong listing? wrong currency?)
  - The published figure (rare but possible)

Investigate before proceeding.
```

**⚠️ Run Anchor 1 in REVERSE as well — mandatory for every dual-listed name (amendment 2026-07-26).**

```
Implied Price = Published Market Cap ÷ Your Share Count

This implied price MUST match the quoted price OF THE LISTING YOU ARE ANALYSING.
```

The forward test alone is not sufficient. On an A+H or dual-listed name the aggregator's error is
often **not** a share-count error but a **price-basis error** — the market cap is struck on the *other*
listing's price and then displayed beside the quote you are reading. The forward test can pass on
that, because the numbers are internally consistent; they are just consistent with a different stock.

*Live example — PICC Group (1339.HK), 2026-07-26.* Published market cap HK$331.40B beside a quoted
H-share price of HK$5.40 implies 61,370mn shares, against a true count of 44,224mn (+39%). Running it
in reverse: HK$331.40B ÷ 44,224mn = **HK$7.49**, which is the **A-share** price converted. Any ratio
built from that market cap against the H-share price is overstated by roughly the A/H premium. A
second source claimed 69,410mn shares (+57%).

**Where the two directions disagree, Anchor 2 (EPS back-check) is the tiebreaker** — it is
listing-agnostic because both net income and EPS come from the same filing.

#### Anchor 2: EPS Back-Check (The Most Reliable Verification)
```
Implied Shares = Reported Net Income ÷ Reported EPS

This MUST match the WEIGHTED-AVERAGE share count for the same period within ±2%.
(EPS is struck on the weighted average. The count used for VALUATION is the latest
period-end count plus dilution — Check 21 R6 — never the back-solved figure.)

This is mechanical arithmetic — no judgment involved. The company has 
already done the division for you when they reported EPS. If your share 
count doesn't reconcile, your share count is wrong.

Example (BYD FY25):
  Reported Net Income: RMB 32.62B
  Reported EPS:        RMB 3.58
  Implied shares:      32.62 ÷ 3.58 = 9.11B
  
If you had been using 3.04B shares, this check immediately reveals 
the error.
```

**⚠️ Subtract senior-instrument distributions before dividing — mandatory (amendment #13, 2026-07-27).**

**Step 1 — the classification gate (added 2026-07-27, sweep-validated).** Before doing any
arithmetic, establish **where the instrument sits**:

```
Is the perpetual / AT1 / preference instrument classified as EQUITY or as a LIABILITY?

  EQUITY      → the trap is LIVE. Its distribution is NOT in net profit.
                Subtract it. Continue to Step 2.

  LIABILITY   → NO TRAP. The coupon is already in interest expense and
                net profit is net of it. Anchor 2 is clean by construction.
                Record "classification gate: liability — #13 not applicable"
                and move on.
```

**The discriminator is not whether the instrument is called "perpetual." It is where it sits.**
Indian banks report AT1 under *borrowings* (RBI Basel III framework, Banking Regulation Act
schedule format); mainland insurers' capital supplementary bonds are subordinated debt. Both are
liability-classified and neither creates the trap. HK/PRC insurer **perpetual capital securities**
are equity-classified and do. Skip this gate and #13 false-alarms on most of a financials sleeve.

**Step 2 — the arithmetic** (only where the gate returned EQUITY):

```
Implied Shares = (Profit attributable to owners
                  − distributions to perpetual / AT1 / preference holders)
                 ÷ Reported basic EPS
```

The numerator is **not** "profit attributable to owners" as printed. Perpetual capital securities,
preference shares and other AT1-style instruments sit *inside* equity but are **senior in substance**.
The issuer removes their coupon before striking basic EPS, even where the income statement does not
show the deduction on its face. Omit the step and you overstate the share count — and every
per-share figure built on it.

**Step 3 — state the resolution (added 2026-07-27, sweep-validated).** Anchor 2's precision is
bounded by the **decimal places in reported EPS**, and across a book it varies by two orders of
magnitude:

```
resolution (±%) = (0.5 × 10^−dp) ÷ EPS × 100

  China Taiping  HK$7.251 (3dp) → ±0.007%   detects anything
  PICC P&C       RMB 1.815 (3dp) → ±0.028%   detects ~0.1%
  PICC Group     RMB 1.04  (2dp) → ±0.481%   detects only >1%
```

**Never report an unqualified pass.** Report *"passes at ±X% resolution"* — which means
"no distortion above X%", not "no distortion". Where resolution is worse than ~0.5% **and** the
gate returned EQUITY, confirm against the statement of changes in equity rather than resting on the
arithmetic. This is why China Taiping was catchable: its 3.83% gap was **~550×** the diagnostic's
resolution. The same proportional error on a low-EPS name would have hidden completely.

**Diagnostic.** If Anchor 2 disagrees with the dividend-derived and BVPS-derived counts by **1–5%**
while those two agree with *each other* to <0.1%, the gap is a senior-instrument distribution — not
a rounding artifact and not a share-class problem. Locate the figure in the statement of changes in
equity. **Check the gap against the resolution first** — a sub-resolution gap is rounding, and is
not evidence of anything.

**Second-order — carry the correction into every per-share value metric.** Any per-share figure the
issuer strikes off *total* equity (embedded value per share, NAV per share, book value per share) may
carry perpetual capital in the numerator while the claim it represents belongs to someone else.
Compute an **ex-perpetual** version before using it in valuation.

*Live example — China Taiping (0966.HK), 2026-07-27.* Naive back-check HK$27,059.28mn ÷ HK$7.251 =
3,731.8mn shares against a true count of **3,594.2mn — a 3.83% overstatement** — because HK$997.63mn
of perpetual securities distribution had not been removed. Dividend-derived (3,594.0mn) and
BVPS-derived counts agreed to 0.01%, which is what isolated the error to Anchor 2 alone. Reported
embedded value per share HK$58.297 fell to **HK$53.85 ex-perpetual (−7.6%)**, and P/EV was one of
five valuation methods.

**This is structurally different from the A+H trap.** China Taiping has a single share class, a
single listing and no A-share twin — **Anchor 4 was clean**. The trap lives in the *capital stack*,
not the share register, so a name can pass every share-class test and still fail here. Run this on
every financial and on any issuer carrying hybrid capital.

#### Anchor 3: Per-Share Metrics Cross-Check
```
Reported BV per share × Shares ≈ Total Equity
Reported DPS × Shares ≈ Total Dividends Paid
Reported FCF per share × Shares ≈ Total FCF

One ladder: gap ≤2% passes · 2–5% passes only with a written reconciling item · >5% STOP.
```

#### Anchor 4: Share-Class Structure Check (Critical for Multi-Class Stocks)
```
Total Diluted Shares = sum of ALL share classes

Common multi-class structures:
  HK-listed Chinese companies: H-shares + A-shares (+ ADRs if any)
  US dual-class: Class A + Class B + Class C (Google: GOOGL + GOOG + non-voting)
  Indian dual-listings: NSE + BSE (same shares, different exchanges — DON'T double count)
  Chinese cross-listings: A-shares + H-shares + ADRs (often a single underlying share, 
    but verify; some are separate)

⚠️ HK Trap: HK-focused data sources sometimes report H-share float as 
"shares outstanding." Total company shares = H + A combined.

Document each class's count and source explicitly in the report.
```

#### Check 21: Non-Operating Asset Reconciliation (the numerator twin of Anchors 1–4)
```
R1 COMPONENTS  net cash = cash + ST investments + term deposits/HTM/wealth products
               − ALL interest-bearing debt. Never one XBRL tag. Restricted cash shown, excluded.
R2 HEADLINE    gross cash-like within ±5% of the issuer's published liquidity figure,
               or the reconciling items listed
R3 ONE SOURCE  every valuation method reads net cash and stakes from that one figure —
               a number typed into a method basis does not count
R4 AGREE       a quantity stated twice in one analysis agrees within 1%
R5 STAKES      listed stakes = shares held × quote × FX, each dated. SHARES HELD IS READ FROM
               THE INVESTEE'S OWN OWNERSHIP FILINGS (Check 22), never back-solved as a residual
               from a portfolio total and never carried from a third-party report. FX from a
               dated official fixing. Each stake must be CONTAINED: stake value ≤ carrying value
               of its balance-sheet line, same date. Unlisted holdings get an explicit treatment
               with a reason
R6 DATES       cash, debt and shares from one balance-sheet date (latest available, Tier 2 if
               newer); period-end shares, never weighted; subsequent cash events deducted
R7 MOVE        FV moves >15% while operating value moves <5% → print the non-operating
               bridge component by component
```
R1, R2 and R4 are enforced by `scripts/scenario_dcf.py`: give it a `treasury` block and it builds
net debt itself, stops if a line is missing or the total misses the issuer's figure by >5%, and
stops if a typed `net_debt` disagrees. R3 and R5–R7 are manual checks. *Case: TCOM #29 — a
2026-10-19 valuation (run outside this project) built net cash from the cash-and-equivalents line
alone, leaving out RMB59.3B of short-term investments and deposits; FV printed $44.74 against
~$52–58.* See process-lessons.md Class 16 / Check 21.

#### Check 22: Verify a Stake From the Investee's Own Filings — and Contain It
```
S1 INVESTEE SIDE   13G / 13D / proxy / "Major Shareholders" / top-holder table filed ON THE
                   INVESTEE names each holder with an exact share count
S2 NAME THE ENTITY match the exact legal entity; a parent's total is not a subsidiary's holding
S3 TWO DATES       pull the holding at two dates; if it moved, find the disposal first
S4 DENOMINATOR     shares outstanding from the investee's own cover page; exclude instruments
                   with votes but no economic rights
S5 CONTAIN IT      shares × quote ≤ carrying value of the balance-sheet line, same date
S6 VOTES           check for proxies and lock-ups
S7 TOTAL + FRESH   counts from the investee's TOTAL-holding table (restricted shares included),
                   never the float table; every stake % re-verified against announcements up to
                   the latest filing used
```
*Case: TME #53, 2026-10-23 — Spotify carried at ~1.6% as a residual, with 4.155% and 2.5% circulating
elsewhere; two Schedule 13Gs filed on Spotify name 4,276,200 shares = 2.0775%. S5 alone refuted the
circulating figure with one division.* See process-lessons.md Check 22.

### Reconciliation Output — generated, not typed

The Data Trail section of the report carries two generated blocks, copied from the tools:

1. The check table from `validation_<ticker>_<date>.json` — every D-check with its status and
   detail (the EPS back-check line states the senior-instrument gate and the resolution; the
   net-cash line states the gap to the issuer's figure). Every NOTE and FLAG is shown.
2. The Data Trail from `python3 scripts/validate_inputs.py inputs_X.json --trail` — each
   verdict-moving number with document, page, quoted line, basis and second-pass read.

### When the gate is not clean

1. **Conflict** — first try to resolve it: re-read the primary filing (e.g. annual report
   "Composition of Share Capital"), correct the inputs file, re-run the validator on the whole file.
2. **Still a conflict** — carry on with the analysis, value the business under each reading of the
   number, give **no verdict**, and put the conflict at the top of the report.
3. **Gaps** — fetch what the budget allows. For what remains, carry on: the report is QUALIFIED and
   says, for each gap, what it affects and by how much.
4. Never present a QUALIFIED or UNRESOLVED analysis as a verified one, in any deliverable.

**This step is not optional.** A clean gate takes minutes; an unlabelled gap is how the most expensive errors got published.

---

## Step 3: Financial Analysis

Read `references/financial-analysis.md` for the full scoring framework and ratio definitions.
See also `references/frameworks.md` (Combined Scoring /10, Per-Share Scorecard) and
`references/earnings-quality-and-distortions.md` (ratio-quality interpretation).

Build a **10-year financial summary table** with these rows:

| Metric | Y-10 | Y-9 | ... | Y-1 | TTM | 10yr CAGR |
|--------|------|-----|-----|-----|-----|-----------|
| Revenue | | | | | | |
| Gross Margin % | | | | | | |
| Operating Margin % | | | | | | |
| Net Margin % | | | | | | |
| EPS (diluted) | | | | | | |
| Free Cash Flow | | | | | | |
| ROE % | | | | | | |
| ROIC % | | | | | | |
| Debt/Equity | | | | | | |
| Book Value/Share | | | | | | |

**Red flags to call out explicitly:**
- ROE consistently < 10% (weak business)
- Shrinking margins over time
- Debt/Equity > 1.0 (for non-financials)
- FCF persistently below net income (earnings quality issue)
- Share count growing significantly (dilution)
- Goodwill > 50% of total assets (acquisition risk)

**Green flags:**
- ROE > 15% consistently (ideally > 20%)
- Expanding or stable high margins
- FCF > Net Income (high earnings quality)
- Share count flat or declining (buybacks)
- Net cash or modest debt

> ⚠️ **Financials carve-out.** The margin rows and the debt and cash-flow flags above are wrong for
> insurers and banks — gross margin does not exist, regulatory leverage is structural rather than a
> warning, and "FCF > NI" signals a growing book rather than clean earnings. **Before building the
> table for any financial, read `references/industry-playbooks.md` §F.2** for the metric
> substitutions. This applies to the coverage book today (HDFC Bank, ICICI, Berkshire, Waterdrop,
> AIA), not only to future insurers.

---

## Step 3.5: Earnings Quality Gate (MANDATORY) ⚠️

Read `references/earnings-quality-and-distortions.md` for the full framework.

Before assessing moat or running any valuation, verify that **reported financials reflect underlying business economics**. Eight distortion classes can break this link — situations where the reported data is technically correct but produces wrong conclusions if accepted at face value.

This step is the **interpretive twin** of Step 2.5 (mechanical reconciliation). Step 2.5 asks "are the numbers correct?"; Step 3.5 asks "do the numbers mean what they appear to mean?"

### The 8 Distortion Classes

| Class | What It Distorts | Quick Check |
|-------|------------------|-------------|
| 1. One-time items | Earnings level | Are there material gains (asset sales, FV remeasurements, subsidies) or costs (restructuring, impairments) in current NI? |
| 2. Dilution drift | Per-share economics | Does 10-yr per-share growth track 10-yr aggregate growth? |
| 3. Investment portfolios | Operating vs. investing returns | Is reported NI dominated by mark-to-market on investments? |
| 4. Working capital quality | Revenue reality | DSO rising? Bills receivable significant? Cash conversion <80% — on matched windows (Check 23)? |
| 5. Stock-based compensation | Earnings & dilution | Is non-GAAP adjusted upward by SBC without corresponding dilution accounting? |
| 6. Related-party transactions | Value leakage | RPTs material? Pattern of value transfer to controlling shareholder? |
| 7. Off-balance-sheet items | True leverage | Pension underfund? Guarantees? VIE exposure? Lease debt? |
| 8. Goodwill / acquisitions | Organic vs. acquired growth | What % of recent growth is M&A vs. organic? ROIC ex-goodwill? |

> **Sector classes.** Some sectors carry additional distortion classes, prefixed by sector and
> defined in `references/industry-playbooks.md`: **I-1/I-2/I-3** (insurance — reserve development,
> long-tail discount rates, IFRS 17 break) and **B-1** (banking — provisioning/ECL discretion). These
> are **binary gating flags, not scored dimensions** — the composite below stays at /40 so scores
> remain comparable across the coverage book. Two or more sector flags raised caps conviction at
> 6/10.
>
> Separately, check for **accounting-standard transition breaks** (IFRS 17, IFRS 9/CECL, IFRS 16,
> IFRS 15) inside the 10-year window before computing any CAGR — see
> `references/earnings-quality-and-distortions.md`.

### Required Outputs

**1. Normalized Earnings Bridge** (Class 1)

Always show the bridge from reported to normalized:
```
Reported NI                            → XXX
  − One-time gains (itemized)          → −XX
  + One-time costs (itemized)          → +XX
  ± Tax adjustment                     → ±X
Normalized NI                          → XXX
```

If |Normalized − Reported| > 25% of Reported → flag prominently in executive summary.

**2. Per-Share Scorecard** (Class 2)

For each of revenue, NI, equity, FCF, dividends — compute both 10-yr aggregate CAGR and per-share CAGR. Dilution drag (aggregate − per-share) tells the story.

If dilution drag > 3% annually → meaningful value transfer from existing to new shareholders → adjust verdict downward.

See `references/frameworks.md` "Per-Share Scorecard" section for full template.

**3. Earnings Quality Composite Score** (/40)

Score the eight dimensions 1-5 each. Composite interpretation:
- 32-40: Exceptional — reported numbers trustworthy
- 24-31: Good — minor normalization needed
- 16-23: Questionable — significant adjustments required
- <16: Poor — deep skepticism warranted; consider passing regardless of valuation

**Missing evidence:** a class with no evidence in the source trail scores **3, marked "unverified"**,
and goes on the Data gaps list. It may not score above 3 without evidence and cannot fire the gate by
itself. (The moat rubric's missing-evidence score of 2 does not carry over to earnings quality.)

### Gate Condition

A class is **material when it scores ≤2**. A 3 is acceptable: normalize where needed, but it does
not count toward the gate. The gate **fires** when **three or more classes score ≤2, or the composite
is below 24/40**, whichever comes first. When it fires:
- Use normalized figures throughout subsequent valuation
- Flag prominently in executive summary
- Required margin of safety **+10 points** (25% → 35% for a going concern; 40% → 50% for turnarounds)
- Conviction **≤ 6/10**
- With QUALIFIED data status (also +10, ≤ 6) the larger applies, not the sum (Step 7)

Print the eight class scores, mark any "unverified" class, and state the gate in one line:
*"Gate: N classes ≤2, composite X/40 → fires / does not fire."*

### Industry-Specific Hot Spots

| Industry / Geography | Common Distortion Classes |
|---------------------|--------------------------|
| Chinese industrials (incl. 1651.HK CNC) | Class 1 (subsidies), 4 (bills receivable), 6 (RPTs with parent) |
| HK property developers | Class 1 (investment property revaluation), 3 (holding company), 7 (off-BS guarantees) |
| Chinese ADRs (PDD, BIDU, JD, NTES) | Class 5 (SBC), 7 (VIE), 8 (intangibles from acquired tech) |
| HK conglomerates (CK, Swire, Jardine) | Class 3 (SOTP required), 7 (cross-holdings), 8 (goodwill) |
| HK/PRC SOE infrastructure holdcos (0152.HK) | Class 1 (land-preparation / REIT-injection gains), 3 (associates), 4 (cash dividend on non-cash gains) |
| Insurance (Ping An, AIA, Prudential) | Class 1 (FV gains), 3 (float portfolio is core), 7 (provisioning) |
| Banks (HSBC, Standard Chartered, Indian banks) | Class 1 (provisioning), 7 (off-BS exposures), 4 (loan quality) |
| Indian family conglomerates | Class 6 (RPTs), 7 (promoter pledging), 8 (acquisition-led growth) |
| US tech with heavy SBC | Class 5 (SBC + dilution), 8 (acquired tech), 2 (per-share drift) |
| Recently IPO'd / SPAC merged | Class 2 (forward dilution, warrants), 5 (founder shares) |
| Cyclicals near peak (semis, autos, materials) | Class 1 (peak-cycle earnings inflated), 4 (channel stuffing) |

### Quarterly Profit Bridge (when a recent quarter looks surprising)

Run `references/quarterly-profit-bridge.md` when reported profit beats or misses consensus by >~5%,
**or** when any of the last four quarters' net-profit growth diverges from revenue growth by >10pp
or turns negative while revenue grows. Bridge through **pretax income first** — a prior-year tax
benefit can turn a +47% pretax quarter into a −5% net income headline (Intuit Q4 FY26). Only the
operational component of the gap may move the moat trend, growth assumptions or verdict.

### Matched Windows (Check 23) ⚠️ NEW (Nov 2026)

Any statement about cash conversion, working-capital growth, or an annual figure built from a
part-year result must use matched windows:

```
W1 THREE WINDOWS   OCF/NI for FY vs FY, YTD vs the same YTD a year earlier, and TTM — never one
W2 NO STUB MIXING  a full-year figure is never set beside a YTD figure as a trend
W3 COMPUTE TTM     TTM = FY(t−1) − YTD(t−1) + YTD(t); if computable, no ▲ estimate
W4 SAME QUARTER-END balance-sheet growth vs the same quarter-end a year earlier
W5 SEASONALITY     state which quarter or half carries the cash or profit; never annualise a
                   part-year SEGMENT result (H1 × 2) — use the last full-year figure or TTM
```

Class 4 is scored on FY, TTM and the 5-year aggregate; a YTD stub lowers a score only if the
same-YTD comparison also deteriorates. If the cash-flow statement is not in the trail, declare
W1–W3 UNRUNNABLE under Data gaps. *Cases: Anker #73 (FY 0.19 vs a 9M stub 0.16; TTM was 0.60) and
Shenzhen International #43 (toll H1 × 2 = HK$951m vs FY HK$565m), 2026-11-09.* See
process-lessons.md Check 23.

### Gain Tie-Out and Zero-Carry (Checks 24–25) ⚠️ NEW (Nov 2026)

**Check 24** runs for any issuer whose profit depends on land, REIT-injection, disposal or
revaluation gains, and whenever one gain type exceeds 50% of attributable profit:

```
E1 LIST EVENTS    every approval / injection / disposal in the year, with date and stated gain
E2 TIE            each event tied to that year's segment profit, or to a named other year;
                  an untied event blocks normalization
E3 NO PRICE=GAIN  a contract price or land premium is not a gain
E4 EX-GAIN SERIES reported vs ex-gain attributable profit for ≥3 periods before any recurring base
E5 FINITE BANK    a depleting land/parcel bank is a finite asset, never a perpetuity credit
E6 DIVIDEND FUND  if profit is majority non-cash gains: DPS cash cost, scrip, OCF, debt movement
```

**Check 25** runs before normalizing an associate's drag or deducting its carrying value in a SOTP:
if the associate is zero-carried (losses no longer recognised), its normalized contribution is 0 and
its carrying deduction is 0. *Case for both: Shenzhen International #43, 2026-11-09.* See
process-lessons.md Checks 24–25.

### Stop Conditions

If the earnings quality composite is < 16 OR Class 6 (RPTs) shows material value leakage:
1. Document the issues prominently
2. Consider whether the business is investable at any price
3. If proceeding, use deeply normalized figures and demand >50% MoS

---

## Step 4: Moat Assessment

Read `references/moat-analysis.md` for the full moat identification framework.

Classify the moat type(s) and rate durability:

| Moat Type | Present? | Strength (1–5) | Evidence |
|-----------|----------|----------------|----------|
| Intangible Assets (brand/patents/licenses) | | | |
| Cost Advantage (scale/location/process) | | | |
| Switching Costs | | | |
| Network Effects | | | |
| Efficient Scale | | | |

**Overall Moat Rating**: Wide / Narrow / None

Apply the Fisher "scuttlebutt" lens: what do customers, competitors, employees, and suppliers say about this company? Use web search to find analyst commentary, industry reports, customer reviews, and news.

Apply Munger's inversion: *What would have to be true for this business to fail over the next 10 years?* Explicitly list these threats.

**Moat Trend Assessment** (critical — assess TREND not just current state):
- **Widening signals**: Sustained gross margin improvement, steady market share gains, improving customer stickiness (renewal rates, NPS)
- **Narrowing warnings**: Sustained margin decline, persistent market share loss, management discussing "intensifying competition", new technology rendering advantages obsolete

**Franchise vs. Commodity Test** (Buffett's 1991 three-part standard):
A true franchise business meets ALL three: (1) product/service is needed or desired, (2) customers perceive no close substitute, (3) not subject to price regulation.

**Disruption scenarios** (when a technology, regulation or free alternative could change the revenue
line of any segment): run the Deflation Sign Test from `references/moat-analysis.md` **per segment**,
then build the four probability-weighted scenarios in `references/disruption-scenarios.md`. They feed
Step 6 as explicit scenarios — not as a quietly lowered growth rate.

---

## Step 5: Industry Analysis

Read `references/industry-playbooks.md` for sector-specific evaluation frameworks.

⚠️ **Load this file early, not at Step 5.** Where a sector playbook exists, it overrides the metric
table at Step 3 and the valuation method set at Step 6 — both of which run before this step. Check
the sector index at the top of that file during Step 1 (Scope) and load it then if the subject is
covered. Sector sections narrow the generic template; they never loosen Step 2.5, Step 6.5, or the
Q7 integrity veto.

After identifying the industry, apply the sector-specific lens:
- **Industry-specific key metrics** (e.g., Combined Ratio for insurance, NIM for banks, NRR for SaaS)
- **Macro sensitivity analysis** (interest rate, inflation, recession, regulatory impacts)
- **Buffett's historical case studies** in that industry (successes and failures)
- **Cross-check against "Industries to Avoid"** — airlines, textiles, and other structural value traps

---

## Step 6: Intrinsic Valuation

Read `references/intrinsic-value.md` for calculation methods.

**One fair value, from the primary method for the business type; the other methods are
cross-checks, never averaged in** (`references/intrinsic-value.md` "Fair Value"):

| Business type | Primary method | Cross-checks |
|---|---|---|
| Non-financial going concern | Owner-earnings DCF — fair value = the **lower of Base and probability-weighted** | EPV floor, reverse DCF, peers |
| Bank / insurer | Residual income with explicit fade (`scripts/residual_income.py`); no Graham Formula, no NCAV; justified P/B VOID where g ≥ r (#11-R, `industry-playbooks.md` §F.5) | EPV floor, DDM, fade ladder |
| Holding company / conglomerate | SOTP mandatory beside the DCF (Method 6) | duplicate-exposure test |
| Distressed / asset play | NCAV or liquidation value | EPV |

**Rules that changed on 2026-11-10 and 2026-11-11 — they move every DCF:**
1. **Owner earnings are operating and pre-interest:** operating profit × (1 − normal tax) + D&A −
   maintenance capex. Not net income; stock compensation is never added back. Net cash is then added
   once and debt deducted once.
2. **Growth is charged for:** each year reinvests g ÷ RONIC (read from measured ROIC); the terminal
   year reinvests tg ÷ terminal RONIC, set by moat class (r / r+2 / r+4).
3. **The earnings base is latest revenue × the three-year average margin.** Cyclicals use a
   mid-cycle margin instead, never the latest year. Every inputs file states `meta.cyclical` (check
   D7.cyclical: missing is a GAP); the rate build's cyclical flag must agree with it.
4. **The latest year's margin replaces the three-year average only for a proven structural shift**
   (`"method": "latest_margin"`, adopted 2026-11-11). The cause must be a filed, quoted
   income-statement line that moved the margin the same way in the last two reported periods and,
   after tax, explains at least half the gap between the two bases. A narrative reason is required
   but is never the evidence, and the exception is never available to a cyclical. Check
   D7.structural enforces it: a failure makes the data UNRESOLVED. When it passes, the three-year
   basis is valued through to a **second fair value**, printed beside the headline in every
   deliverable (`alternative_basis` in `scenario_dcf.py`). Full rule: `intrinsic-value.md` Method 1
   Step 1, rule 6.

A cross-check more than 30% from the fair value needs a named assumption that explains it. State
the method set used; where it is not the DCF, say why.

**Discount rate: from the currency table, and ALWAYS stated.** The hurdle is 10% in USD, translated
to the currency the cash flows are earned in (`references/intrinsic-value.md` Method 1 Step 3: HKD 9%,
RMB 8%, INR 12%, JPY 8%, SGD 8%, TWD 8% as of 9 Oct 2026). The currency rate is the rate for the steadiest business;
**Step 3b adds 0 to +2 points for business risk** (operating-profit variability, moat, leverage,
cyclical flag), read from data before the valuation. No other adjustment is allowed. Every deliverable
shows the rate and its build-up, the terminal growth rate and the industry-beta cross-check in the verdict box, even when the rate is the 10% default, with the
**implied return at the current price** beside it (`implied_return_pct` from `scenario_dcf.py`: the
return the price offers if the Base case happens). Any rate that differs from the table needs a one-line
reason, and financials keep their validated cost-of-equity rates. An undefended 9.5% once lifted base IV ~9%. Use the same
rate across scenarios — uncertainty belongs in the probabilities and cash flows, not in r.

**Run the arithmetic through `scripts/scenario_dcf.py`** for the owner-earnings DCF: scenario values,
probability-weighted IV, reverse DCF, EPV and the sensitivity grid in one reproducible JSON. It refuses
to run without a validation file for the same inputs (owner earnings, shares, price and net debt must
be the validated figures), stamps QUALIFIED data as such, runs UNRESOLVED data only one named reading
at a time, and flags an undefended discount rate. Its output is the source
for the canonical figure block (Key Principle 14).

Present it this way:
```
Fair value:        $XX   (basis: Base / probability-weighted)
Conservative:      $XX   (EPV floor or Bear / Disruption scenario)
Optimistic:        $XX   (Bull scenario)
Current price:     $XX   → margin of safety XX% on fair value
Terminal-value share XX% · implied return at price XX% · market-implied growth XX% vs assumed XX%
```

---

## Step 6.5: Output Plausibility Checks ⚠️

Before reporting valuation conclusions, apply these sanity checks. A surprising result is more often an analytical error than a market inefficiency — especially in heavily-covered large-cap markets.

The four tests, their thresholds and the coverage condition live in **one place**:
`references/intrinsic-value.md` "Output Plausibility Checks". Run all four and report each result.

| Test | Question |
|---|---|
| 1 Too good to be true | Mega-cap with margin of safety above 40%: why is the market wrong? (Not applied by reflex to thinly covered names) |
| 2 Peer multiples | Does the fair value imply 2–3× peer multiples for a similar business? |
| 3 Reverse DCF | What growth does the price imply, and is it outside what the business can plausibly do? |
| 4 Consensus divergence | More than 50% from dated consensus: which specific assumption differs? |

**If two or more tests fail:** return to the data gate (Step 2.5), re-check the inputs, re-run the
valuation, and publish only if the divergence is explained by a specific, defensible assumption.

---

## Step 7: Margin of Safety Check

Graham's principle: **never buy without a margin of safety**.

| | Value | Current Price | Margin of Safety |
|---|---|---|---|
| **Fair value** (the one headline figure — Step 6) | | | **← the verdict uses this row only** |
| Conservative (EPV floor / Bear) | | | shown for downside |

**Required margin of safety: 25% for every going concern, 40%+ for turnarounds and distressed cases**
(plus 10 points if the earnings-quality gate fires (Step 3.5); plus 10 points when the data gate is QUALIFIED —
the two do not stack beyond the larger). Business risk is priced in the discount rate,
so the requirement no longer varies by moat — see `references/intrinsic-value.md`.

Guidelines:
- **Excellent opportunity**: > 40% margin of safety (buy aggressively)
- **Good opportunity**: 25–40% margin of safety (buy)
- **Fair price**: 10–25% margin of safety (monitor, accumulate slowly)
- **Fully valued**: < 10% or at premium (pass or hold if already owned)

---

## Step 8: Risk Assessment & Sell Criteria Check

Read `references/sell-discipline-and-traps.md` for the full sell discipline framework.
Read `references/inflation-goodwill-derivatives.md` for macro risk overlays.

### Value Trap Diagnostic (5-type check)
| Trap Type | Question | Status |
|-----------|----------|--------|
| Structural decline | Will this industry exist in meaningful form in 10 years? | |
| Commodity business | If we raise prices 5%, what % of customers leave? | |
| Poor capital allocation | 10-year M&A track record: value-creating or destroying? | |
| Heavy assets, low returns | Is ROIC persistently below WACC? | |
| Accounting quality | Cash conversion ratio persistently below 70%? | |

### Sell Criteria Check (mandatory for hold/sell scenarios)
1. Price severely overvalued? [Yes/No + basis]
2. Moat fundamentally destroyed? [Yes/No + temporary vs permanent]
3. Management integrity issue? [Yes/No; if Yes → sell immediately]
4. Significantly better opportunity? [Yes/No + gap size]

### Inflation & Derivatives Assessment (if relevant)
- Apply the 6-factor inflation scorecard from `references/inflation-goodwill-derivatives.md`
- Check derivatives exposure using the 7-question checklist
- Assess economic goodwill vs. accounting goodwill if balance sheet goodwill is material

### Behavioral Bias Self-Check (before every decision)
1. **Confirmation bias** — Am I only seeking supporting evidence?
2. **Sunk cost fallacy** — Would I buy at this price if I had no position?
3. **Anchoring** — Am I fixated on purchase price instead of intrinsic value?
4. **Recency bias** — Am I overweighting the last few quarters?
5. **Action bias** — Is "do nothing" actually the best decision?

### Self-Analysis Error Check
6. **Has any external data point challenged my numbers?** If yes, my first response must be verification, not defense.
7. **Does my conclusion require the market to be obviously wrong on a heavily-covered stock?** If yes, error probability is high.
8. **Have I documented the reconciliation anchors in the data trail?** If no, I haven't earned the conclusion.

---

## Step 9: Investment Decision

Deliver a clear, unambiguous recommendation:

**BUY** — Strong business, undervalued, meaningful margin of safety
**ACCUMULATE** — Strong business, approaching fair value, add on weakness
**WATCHLIST** — Good business but no adequate margin of safety yet; pre-committed entry zone set
**HOLD** — Already owned: keep, do not add at this price (not an entry recommendation)
**PASS** — Business quality insufficient or no margin of safety
**AVOID** — Structural decline, excessive debt, or integrity concerns

**Data status travels with the verdict.** On QUALIFIED data the verdict is written with the tag —
"WATCHLIST (PROVISIONAL)" — conviction is at most 6/10, and the row's note names the open gaps. On
UNRESOLVED data there is no verdict: record "NO VERDICT — data conflict" and what must be resolved.

These six are the **only** values the command-center `verdict` field takes — use them verbatim in the
report, dashboard, summary and JSON row, and avoid new hybrids (`HOLD/ACCUM`-style labels). **SELL** is
an *action* on a held position when Step 8 sell criteria trigger; record it in the note and move the
verdict to PASS or AVOID. ("MONITOR" in older reports = WATCHLIST.)

Support the recommendation with:
1. The single most important reason to own this business
2. The single biggest risk that could invalidate the thesis
3. A price target (12-month and intrinsic value-based)
4. Key metrics to monitor quarterly
5. Specific sell trigger signals (from Step 8)

---

## Step 10: Report Generation

Read `assets/report-template.md` for the deliverable specification — the ten Markdown sections, the
dashboard tab structure, the bilingual summary spec, and the rules that apply to all three — and
produce **THREE deliverables, not two**:

### Deliverable 1 — Written Investment Report (always)
`report_<ticker>_<YYYY-MM-DD>.md` · **English**, bilingual EN/ZH headers
- Professional, investor-grade language
- Structured per the template (10 sections)
- Includes all tables from steps 3–6
- Clear BUY/PASS recommendation with conviction level
- **MUST include the four reconciliation anchors in the Data Trail section**
- This is the **audit document** — its job is that every number is traceable

### Deliverable 2 — HTML Dashboard (always, except on reduced scopes)
`report_<ticker>_<YYYY-MM-DD>.html` · **English**, bilingual EN/ZH headers
- 12 tabs per `assets/single-stock-report.md`; Dark Luxe per `references/design-system.md`
- This is the **browsing surface** — charts, tabs, interactivity

### Deliverable 3 — Bilingual Executive Summary (always, EVERY scope) ⚠️ NEW
`summary_<ticker>_<YYYY-MM-DD>_EN-CN.md` · **Full English + 简体中文, interleaved by block**
- **Produced AFTER the report, derived FROM it — never authored in parallel**
- 16 required sections, fixed list — see `assets/report-template.md` "Deliverable 3"
- 35–50KB target. If it exceeds ~60KB it has stopped being a summary — **cut, do not translate less**
- Tables are bilingual **within cells**, not duplicated as two tables
- Simplified Chinese, mainland finance conventions — use the terminology table in the template;
  do not invent a second rendering for a term already listed
- This is the **communication document** — what gets forwarded, and what reloads the thesis in six months

> **Why the full report stays English.** Language follows the document's *job*. Nobody reads a
> reconciliation table bilingually, and a bilingual full report would double every number's surface
> area *inside one file* — the Xtep-#14 drift failure mode by construction. The summary is short
> enough that interleaving stays readable, and it is the artifact that actually gets read twice.

### The three anti-drift controls (mandatory)

1. **Derived, never parallel-authored.** If the report changes, regenerate the summary — do not patch it.
2. **Mechanical figure cross-check before delivery.** Assert every headline figure appears identically
   in the report and the summary. Report the result.
3. **One canonical figure block.** Verdict, conviction, base FV, MoS, entry zone, floor and cap come
   from **the command-center JSON row**, so report, dashboard, summary and command center cannot disagree.

### Optional deliverables

**Excel Financial Model** (if requested):
- 10-year historical data
- 5-year projection model (base/bull/bear scenarios)
- DCF valuation tab
- Sensitivity table (growth rate vs. discount rate)

**Portfolio Addition Summary** (if adding to portfolio):
- Read `references/portfolio-construction.md`
- ⚠️ **Parent and listed subsidiary are ONE exposure, not two.** Where the book holds (or might hold)
  both a holding company and a listed subsidiary that constitutes most of its value, the **combined**
  position cap is the subsidiary's cap — never the sum. See `references/intrinsic-value.md` Method 6.
- Suggested position size as % of portfolio
- How this fits with existing holdings
- Portfolio-level metrics after addition

---

---

## Step 10.5: Deliverable Gate (MANDATORY — run before declaring the task complete)

Step 2.5 guards inputs. Step 6.5 guards output values. **Neither checks whether the work was actually
delivered.** A correct analysis, incompletely delivered, passes every other gate silently. This gate
is the only thing that catches it.

### Build the manifest from the scope, then verify each item on disk

| Scope | Markdown report | HTML dashboard | Bilingual summary | Stage 6 command center |
|---|---|---|---|---|
| Full deep dive | Required | Required | **Required** | **Required** |
| Quick thesis | Required | Skip | **Required** | **Required** |
| Thesis refresh | Required | Skip | **Required** | **Required** |
| Earnings reaction | Required | Skip | **Required** | **Required** |
| Comparison | Required | Optional | **Required** | **Required (both names)** |

**The bilingual summary is required at EVERY scope. Stage 6 runs at EVERY scope that creates or
changes a verdict.** "Skip the HTML" never means "skip artifacts" — that generalization is the
recorded failure mode (see process-lessons.md Class 6).

### The check itself

```
For each artifact in the manifest:
  [ ] file exists on disk at the expected filename
  [ ] copied to the outputs directory
  [ ] included in present_files
Report the manifest and the pass/fail result explicitly. Do not declare the task
complete on the strength of having presented *something*.
```

### Canonical figure cross-check (runs with the gate)

Verdict, conviction, base FV, MoS, entry zone, floor, cap, **discount rate and implied return** must
be **identical** across report, dashboard, bilingual summary and command-center JSON (`dr`,
`drBasis`, `impRet` fields). Extract them mechanically and assert equality —
do not eyeball it. Derive all four artifacts from one source; never retype.

### Trigger specification rule

Any pre-committed tripwire written into a report must state **both** the operational condition and the
valuation condition. An operational trigger removes a risk; it does not create value. Writing
"metric X recovers = upgrade to BUY" without the accompanying MoS condition guarantees a conflict at
the next review (see process-lessons.md Class 7).

---

## Reference Files

Read these when needed — don't load all at once:

| File | When to Read |
|------|-------------|
| `references/financial-analysis.md` | Step 3 — scoring and ratio analysis |
| `references/data-sources.md` | Step 2 — before fetching any data; structured sources, share-class structure guidance |
| `references/data-inputs.md` | **Steps 2 and 2.5, every run** — the inputs file, validator checks D1–D11, tolerance ladder, the second pass |
| `scripts/validate_inputs.py` | Step 2.5 — the data gate; `--trail` prints the report's Data Trail |
| `assets/inputs-template.json` | Step 2 — a passing synthetic inputs file to copy |
| `references/earnings-quality-and-distortions.md` | Step 3.5 — distortion checks (one-time items, dilution, investment portfolios, RPTs, etc.) |
| `references/frameworks.md` | Steps 3–6 — applying investment checklists; includes per-share scorecard |
| `references/moat-analysis.md` | Step 4 — competitive analysis |
| `references/disruption-scenarios.md` | Step 4 → 6 — when a technology/regulation could hit a segment's revenue line; per-segment Deflation Sign Test and four probability-weighted scenarios |
| `references/quarterly-profit-bridge.md` | Step 3.5, thesis refresh and earnings reaction — when a quarter's profit diverges from revenue or surprises consensus |
| `scripts/scenario_dcf.py` | Step 6 — scenario DCF on operating owner earnings with reinvestment; one `fair_value`; reverse DCF, implied return, terminal-value share, per-share bridge, sensitivity grid |
| `scripts/residual_income.py` | Step 6, banks and insurers — residual income with explicit fade, the fade ladder and the justified-P/B validity test |
| `references/industry-playbooks.md` | **Step 1 (check sector index), then Steps 0/3/5/6** — sector-specific metric substitutions, valuation method overrides, and sector distortion classes. Financials (insurance + banking) written; other sectors use the generic workflow |
| `references/intrinsic-value.md` | Step 6 — valuation calculations; includes output plausibility checks |
| `references/sell-discipline-and-traps.md` | Step 8 — sell criteria, value traps, behavioral biases, error recognition |
| `references/inflation-goodwill-derivatives.md` | Step 8 — inflation/goodwill/derivatives risk |
| `references/portfolio-construction.md` | Portfolio construction or adding a new name |
| `assets/report-template.md` | **Step 10 — the THREE deliverables**: the 10-section report, the 12-tab dashboard, and the bilingual EN/中文 summary (16-section spec + terminology table + anti-drift controls) |
| `references/working-conventions.md` | **Step 0, every run** — what to read at Stage 0, fetch budgets, thesis-refresh structure, presentation order, the Stage 6 command-center procedure and the final chat summary |
| `references/process-lessons.md` (+ any `process-lessons-ADDENDUM_*`) | **Step 0, every run** — error classes and Checks 1–25; addendum items marked PROPOSED are not binding |

---

## Key Principles to Uphold

1. **Never fabricate data.** If you cannot find a number from a reliable source, say so.
2. **Reconcile before you analyze.** The four anchors in Step 2.5 take 5 minutes and prevent the most expensive class of errors. Skipping them is unprofessional.
3. **Check every share count against reported per-share metrics.** EPS, BV/share and DPS are the issuer's own arithmetic: a count that does not reconcile to them is wrong. The count used for valuation is the latest period-end count plus dilution, read from a filing; the EPS back-check tests it against the weighted average, it does not replace it.
4. **Treat surprising conclusions as flags, not validations.** A 40%+ MoS on a mega-cap should trigger re-verification, not confidence.
5. **Think long-term.** The holding period is ideally 5–10+ years.
6. **Be conservative.** When in doubt, use lower growth rates and higher discount rates.
7. **Business quality first, price second.** A mediocre business at a low price is rarely a good investment.
8. **Circle of competence.** Clearly state if a business is outside your ability to predict (complex derivatives, speculative biotech, etc.).
9. **Cite everything.** Every key claim needs a source (filing name, page, date).
10. **When an external data point challenges your numbers, verify before you defend.** Defensive elaboration delays error correction.
11. **Normalize before you value.** Reported earnings are designed to comply with accounting standards, not to reveal economic reality. Bridge the gap in Step 3.5 before any valuation work.
12. **Senior claims come out before per-share anything.** Perpetuals, AT1 and preference capital sit
    inside equity and rank ahead of it. Deduct their distributions before back-calculating shares, and
    strike an ex-perpetual version of any per-share value metric before valuing on it.
13. **Per-share is the only share that matters.** Aggregate growth means nothing to the existing shareholder if it's diluted away. Always compute both aggregate and per-share growth.
14. **Derive, never retype.** Any figure that appears in more than one artifact — report, dashboard,
    bilingual summary, command center — comes from one source. The Xtep #14 error sat undetected for
    eleven weeks because a master-table row was retyped instead of derived while the JSON beneath it
    was correct. Cross-check mechanically before delivering.
15. **The price is an input, not a lookup.** Verify it against the prices already on file before
    using it (P1–P5). A stale quote corrupts every price-relative conclusion while leaving fair
    value — and therefore the model's apparent health — untouched.
16. **Non-operating assets are computed, never asserted.** Net cash is built from every treasury
    line and reconciled to the issuer's own liquidity figure; every method reads it from that one
    number. An omitted treasury line produces a self-consistent model and a clean gate. A listed
    stake's share count is read from the investee's own filings, not derived.
17. **Match the window before reading a trend.** A full year is never compared with a stub, and a
    half-year is never doubled into a year. Print FY, YTD-vs-YTD and TTM; use the last full-year
    segment figure. An FX rate in a valuation leg carries a date and a source.

---

## Change Log

- **2026-12-11** — **Earnings-quality gate defined** (Step 3.5 Gate Condition; Step 7). "Material" now
  means a class score ≤2; the gate fires on three or more such classes or a composite below 24/40;
  missing evidence scores 3 ("unverified") and cannot fire the gate; consequences fixed at +10 points of
  margin of safety and conviction ≤ 6, not stacking with QUALIFIED. Replaces the undefined "material",
  "add 10–15pp" and "typically max 6/10". Derivation: the 11-case compounder backtest
  (`intrinsic-value` ADDENDUM 2026-12-10, entries (l) and (q)) found scorers reading "material" as ≤3 in
  some cases and ≤2 in others; ≤3 would fire the gate on a 34/40 "exceptional" company. No valuation rule
  changed; entry zones and conviction move at each name's next refresh. Merged from
  `process-lessons-ADDENDUM_2026-12-11.md` (audit of the command center there).

- **2026-11-11 (b)** — **`meta.cyclical` required for every name** (Step 6 rule 3). The validator's new
  check D7.cyclical makes a missing flag a GAP (QUALIFIED) under any method, so the rate build's
  cyclical flag can be checked against it on every run.

- **2026-11-11** — **Structural-margin exception added to Step 6** (rule 4): the latest year's
  margin may replace the three-year average only with a filed cause that persists over two reported
  periods and explains at least half the gap, never for a cyclical; both bases are valued to fair
  value. Enforced by `validate_inputs.py` D7.structural and `scenario_dcf.py` `alternative_basis`.
  Stakes and minority interests now enter every per-share figure, EPV included. Derivation: the Zoom
  pilot, where stock compensation fell about $300m and the three-year average understated the margin.

- **2026-11-10 (f)** — **Valuation method rebuilt** (full record in `references/intrinsic-value.md`).
  Operating, pre-interest owner earnings with stock compensation left as an expense (ends the debt
  and cash double count and the three conflicting definitions); growth charged at g ÷ RONIC with a
  moat-set terminal RONIC; mid-cycle base for cyclicals; one headline fair value from a primary
  method per business type (non-financials: lower of Base and probability-weighted) replacing
  free-weight triangulation; scenarios may shift the earnings level. Step 6 rewritten; Step 6.5 now
  points to the single home of the four tests (the two files carried different reverse-DCF bands);
  Step 7 strikes the margin of safety on the fair value only. `scripts/residual_income.py` added.
  Not swept across the coverage book: each name moves at its next refresh with old and new values
  side by side.

- **2026-11-10 (e)** — **Data gate no longer stops the analysis.** Three outcomes replace pass / stop:
  VERIFIED, QUALIFIED (gaps only: analysis produced with a data-status box, PROVISIONAL verdict,
  conviction ≤ 6, margin of safety +10) and UNRESOLVED (a conflict: value under each reading, no
  verdict). Step 2.5 "Stop Conditions" rewritten; Steps 6, 7 and 9 updated. Reason: the Great Wall
  pilot stopped on seven checks that were all "not yet read" — an analysis that says so is worth
  more than none.

- **2026-11-10 (d)** — **Data gate added.** Step 2.5 now runs through an inputs file
  (`references/data-inputs.md`), `scripts/validate_inputs.py` (checks D1–D11, 43 unit tests
  including the recorded BYD, China Taiping, PICC, Great Wall, Trip.com, Anker, Shenzhen
  International and TME cases) and an independent second pass; `scenario_dcf.py` takes its figures
  from the validation (superseded in part by (e): it no longer refuses on gaps). New: provenance with quote matching, unit checks, statement articulation and
  the owner-earnings tie (Checks 26–27). Changed: one tolerance ladder (2% / 5%) replaces the
  5% / 10% bands; the valuation share count is the period-end count plus dilution and the EPS
  back-check tests the weighted average (Key Principle 3 reworded); history is verdict-moving and
  comes from structured sources; one source-tier ladder; fetch budget about 16 for a deep dive.
  No valuation rule changed.

- **2026-11-10 (c)** — **`references/working-conventions.md` added** and listed in the Reference
  Files table. It carries the Stage 0 read list, fetch budgets, thesis-refresh structure,
  presentation order, the Stage 6 command-center procedure and the final chat summary, so the skill
  runs from the repository without a Claude Project's instructions. No analytical rule changed.

- **2026-11-10 (b)** — **Checks 24–25 and Check 22 S7 adopted** from the 2026-11-09 addendum.
  Step 3.5 gains the gain tie-out (Check 24, E1–E6) and the zero-carry test for associates
  (Check 25); the Step 2.5 Check 22 block gains S7 (total-holding table, stake freshness). Full
  specs in `process-lessons.md`. Still a proposal, not adopted: the SOTP-only headline for holding
  companies (it conflicts with the triangulation table in `intrinsic-value.md`).

- **2026-11-10** — **Synced with `process-lessons.md` Checks 22–23 and the 2026-11-09 merge.**
  (1) Check 21 R5 brought up to the 2026-10-23 wording: shares held read from the investee's own
  ownership filings, never a residual or third-party figure, with the containment test; a compact
  **Check 22** block (S1–S6) added to Step 2.5, to the reconciliation output format and to the stop
  conditions. (2) **Check 23 (matched windows W1–W5)** added to Step 3.5, including the rule against
  annualising a part-year segment result; Class 4 quick check references it. (3) Step 2 data list
  gains the investee ownership filing, the full-year segment table with prior-year YTD comparatives,
  and a **dated official FX fixing** for every valuation leg. (4) Step 0 now reads any
  `process-lessons-ADDENDUM_*` file and treats PROPOSED items as non-binding. (5) Hot-spot row for
  HK/PRC SOE infrastructure holdcos; Key Principle 16 extended and **Key Principle 17** added;
  Reference Files row for process-lessons. Derivation: TME #53 (2026-10-23), Anker #73 and Shenzhen
  International #43 (2026-11-09). Not included at that point: the four proposals staged in
  `process-lessons-ADDENDUM_2026-11-09.md` (three were adopted later the same day — see (b)).

- **2026-10-21** — **Check 21 (non-operating asset reconciliation) added to Step 2.5**, Key
  Principle 16, and the Step 2 data list. Full spec in `process-lessons.md` (Class 16 / Check 21).
  `scenario_dcf.py` gains a `treasury` block that builds net debt from every line and reconciles it
  to the issuer's published figure; a typed `net_debt` still runs but warns. Derivation: a TCOM #29
  valuation run outside this project (2026-10-19) printed $44.74 vs $57.00 with the operating value
  unchanged; its net cash used only the cash-and-equivalents line (RMB9.08B vs RMB68.39B), and a
  comparison written to explain the drop repeated the error.

- **2026-10-13** — **Business-risk adjustment added to the discount rate; required margin of safety
  unified at 25%** (40%+ turnarounds/distressed). Rate = currency base + 0 to +2 points from
  operating-profit variability, moat, leverage and a cyclical flag (`intrinsic-value.md` Step 3b).
  Industry beta is a printed cross-check; stock beta is reference only. `scenario_dcf.py` takes a
  `risk` block and computes the build-up. Validated on a seven-name sweep; each name moves at its next
  refresh and no entry zone rises on a rate change alone.

- **2026-10-11 (c)** — **Currency-based discount-rate table adopted** (Step 6; full rule and table in
  `references/intrinsic-value.md` Method 1 Step 3). One 10% USD hurdle translated by government-yield
  differential, 8% floor, terminal-growth cap; no per-stock or quality-based adjustment; financials
  unchanged. `scenario_dcf.py` takes a `currency` field and warns when the rate differs from the table.
  Existing fair values are not restated; each name moves at its next refresh.

- **2026-10-11 (b)** — **Discount-rate disclosure made mandatory.** The rate, its basis, terminal growth
  and the implied return at the current price now appear in the verdict box of all three deliverables
  and in the command-center row (`dr`, `drBasis`, `impRet`), even at the 10% default.
  `scenario_dcf.py` gains `implied_return_pct`. Derivation: the Zoom (#28) v2 deep dive cut fair value
  $95 → $79 and $8.42 of that was the move from an unstated ~9%-equivalent multiple to the 10% rule —
  invisible without opening the valuation section; the command center had no record of which rate any
  name used. Disclosure only: no valuation rule changed. A currency-based rate table is under
  consideration and is NOT adopted.

- **2026-10-11** — **Consistency cleanup after the project-knowledge review.** (1) Step 6 financials
  note aligned with #11-R: residual income with explicit fade is the primary anchor, not P/B.
  (2) Dead `industry-playbooks.md` references §1.2 / §1.5 / §1.8 corrected to §F.2 / §F.5 / §F.8 across
  SKILL.md, `intrinsic-value.md`, `moat-analysis.md` and the research note; §F.3/§F.4 references
  resolved. (3) Step 9 verdict vocabulary aligned with the command center: BUY / ACCUMULATE /
  WATCHLIST / HOLD / PASS / AVOID, SELL as an action. (4) `single-stock-report.md` pre-verdict
  checklist brought up to the current `data-sources.md` list; slots added for the quarterly bridge,
  disruption scenarios and data gaps. (5) `scenario_dcf.py` reverse DCF no longer lets years 6–10
  growth fall below terminal growth. (6) Line endings normalised in `frameworks.md` and
  `moat-analysis.md`. No analytical rule changed.

- **2026-10-10** — **Scope routing table, quarterly profit bridge, disruption scenarios and a
  scenario-DCF script**, adapted from the `value-investing-plus` fork after review. Scope routing
  (Workflow Overview) states which steps each scope runs and that the four gates never skip. Step 2
  now requires 8 quarters, two call transcripts, dated consensus, the fiscal-year convention and a
  "Data gaps" list, and **an empty debt/share/tax field blocks valuation**. Step 3.5 gains the
  quarterly profit bridge (`references/quarterly-profit-bridge.md`), widening Check 19's trigger to
  include revenue/profit divergence; Intuit Q4 FY26 added as a Class 13 sub-case. Step 4 links the
  per-segment Deflation Sign Test to `references/disruption-scenarios.md`. Step 6 adds the 10%
  default-discount-rate rule and `scripts/scenario_dcf.py` (fixed versus the fork: reverse DCF no
  longer saturates silently, EPV follows `intrinsic-value.md`, grid centre equals Base). Net-buyback
  rule added to `earnings-quality-and-distortions.md` Class 5. Not adopted: the fork's
  report-in-user-language rule (conflicts with the 2026-08-23 decision) and its environment-specific
  `finance_*` tool map.

- **2026-10-09** — **Live Price Verification Gate (P1–P5) added to Step 2** and Key Principle 15.
  Full spec in `references/data-sources.md` (new section + RF-8 + pre-verdict checklist item);
  error class and check in `process-lessons.md` (Class 15, Check 20). Derivation: the GWM
  (2333.HK) H1 FY26 refresh used a stale cached quote (HK$8.64 vs true HK$7.115) whose page
  carried two internal signs of staleness, both noticed and neither acted on. Until now the share
  count had four anchors and the price had none.
- **2026-08-23** — **Step 10 restructured: THREE deliverables, not two.** Added **Deliverable 3 — the
  bilingual EN/简体中文 executive summary** (`summary_<ticker>_<date>_EN-CN.md`), which runs at
  **every scope** including quick thesis, thesis refresh and earnings reaction. Full spec (16 required
  sections, interleaved-block layout, 32-pair terminology table, what NOT to carry over) lives in
  `assets/report-template.md` under "Deliverable 3". Rationale recorded there and summarised at Step 10:
  **language follows the document's job** — the full report stays English because it is an audit
  document, and a bilingual full report would double every number's surface area inside one file.
  Three **anti-drift controls** made mandatory: derived-not-parallel-authored, mechanical figure
  cross-check before delivery, and one canonical figure block sourced from the command-center JSON row.
  Added **Key Principle 14 (derive, never retype)**, whose worked example is the Xtep #14 master-table
  drift found on 2026-08-23. Workflow Overview line 10 and the Reference Files table updated to match.
