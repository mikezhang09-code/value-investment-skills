# Checks — full text of Checks 1–27

> The one home for every numbered check. `checks-index.md` (read at Stage 0) lists each with its
> trigger and what enforces it; open the check here when its trigger fires. The error classes these
> checks defend against, with their cases, are in `process-lessons.md`. Split out of
> `process-lessons.md` on 2026-12-11 with wording unchanged, except that Checks 1, 2 and 20 now
> point to their single full definition in `data-sources.md`.

---

## Most Useful Sanity Checks

### Mechanical Checks (Step 2.5)

### Check 1: Market Cap Reconciliation (30 seconds)

Full definition: `data-sources.md` "The Four Reconciliation Anchors", **Anchor 1** (forward and reverse). Enforced by `validate_inputs.py` D3.


### Check 2: EPS Back-Check (10 seconds)

Full definition: `data-sources.md` "The Four Reconciliation Anchors", **Anchor 2** (classification gate, senior-instrument deduction, resolution, diagnostic), and Warning Class G. Enforced by `validate_inputs.py` D3.


### Check 3: Currency Self-Consistency (10 seconds)
```
All figures in same currency? Conversion rates documented?
Per-share metrics in same currency as price?
```

### Interpretive Checks (Step 3.5)

### Check 4: Normalized vs. Reported NI Gap (1 minute)
```
What's in this year's NI that isn't normal?
  Big asset sale? Tax benefit? Subsidy spike? FV remeasurement gain?
  Restructuring? Impairment? Litigation? COVID charge?
Compute normalized NI and compare to reported.
If gap > 25% → use normalized for everything downstream.
```

### Check 5: Per-Share Growth vs. Aggregate Growth (2 minutes)
```
10-yr revenue growth: X%
10-yr revenue PER SHARE growth: Y%
Drag: X−Y

Same for NI, equity, FCF.
If drag > 3% annually → dilution is destroying significant value.
```

### Check 6: Operating vs. Investment Income Split (2 minutes)
```
What % of NI comes from:
  Core operations?
  Investment income (interest, dividends)?
  Fair-value gains/losses on investments?
  Asset disposals?

If operating < 70% of NI → not a normal operating business.
Holding company SOTP framework needed.
```

### Output-Stage Checks (Step 6.5)

### Check 7: "Too Good to Be True" Test (1 minute)
```
Is my conclusion that a heavily-covered mega-cap is 40%+ mispriced?
If yes → verify all inputs before publishing.
```

### Check 8: Reverse DCF (5 minutes)
```
What growth rate does the market price imply?
If extreme (<0% or >25%), my model or the market is wrong.
Usually it's my model.
```

### Check 9: Peer Multiple Cross-Check (3 minutes)
```
P/E vs peer median: subject / peer = ratio
If ratio < 0.5 or > 2.0 → why? Is my fair value implausible vs. peers?
```

### Check 10: Single-Input Sensitivity (5 minutes)
```
If I change [share count / growth rate / discount rate / 
 normalized NI / dilution assumption] by 20%, does verdict change?
If yes → conclusion is fragile, verify the key input.
```


### Check 11: Convertible / Hybrid Scan (1 minute)
```
Any convertible bonds, convertible preferreds, or warrants — now OR in the comparison window?
  FORWARD:  compute fully-diluted share count; if overhang > 5% → value fully-diluted.
  IN-TRANSIT: did one convert this period?
     Tells = convert-interest line → 0; basic shares jump while diluted flat;
             diluted-EPS note drops its convertible add-back.
  IF CONVERTED → one-time step-up, NOT chronic dilution. Anchor on diluted.
                 Assess conversion price vs IV (value transfer). Mark overhang cleared.
```

---

### Check 12: Price Vintage and Ex-Dividend (30 seconds)
```
1. What DATE is my price? Is it stated in the report?
2. Has an EX-DIVIDEND date passed between that date and today?
3. If yes → the quote is CUM-dividend and the comparable price is lower.
```
Staleness alone has now bitten twice (sportswear v1/v2; PICC P&C). The dividend leg is the
newer half: on China Taiping a HK$1.23 ex-div step moved margin of safety **15.0% → 20.0%** on
no news whatsoever — a third of the way to the entry threshold. For high-payout financials the
step-down is verdict-relevant by itself. **Confirm both legs before finalizing any verdict.**

### Check 13: Record-Keeping Assertion (10 seconds)

Prose is not validated. Data is. Anything stated in a header, a title or a summary line drifts
silently because no check touches it.

```
assert header_universe_size == len(json_data) == master_table_row_count
```

*Derivation, 2026-07-27.* The command centre header read **46** while the JSON block already held
**49** contiguous entries — stale across roughly three sessions. The definitive cross-file
parsed-dict equality check passed perfectly and caught nothing, because **agreement between the two
checked artifacts said nothing about the unchecked third.** Generalize: when adding a validation,
ask what the check *cannot* see, and whether anything downstream is relying on it anyway.

### Check 14: Is the Book-Value Denominator Real? (60 seconds)

Where a valuation rests on P/B, the denominator deserves the same scrutiny as the numerator.
Three failure modes, all found live in the 2026-07-27 sweep, none of them the one being hunted:

```
1. DERIVED, NOT READ   Was BVPS taken off a balance sheet, or backed out of ROE?
                       (PICC P&C: RMB13.34 reverse-engineered from a ratio)
2. GAAP-BASIS UNNAMED  Does the issuer publish more than one equity figure?
                       (ICICI 20-F: US GAAP Rs409,093cr vs Indian GAAP
                        Rs363,060cr — a 12.7% gap on the same page)
3. SINGLE-SOURCED      One aggregator, never tied to a filing?
                       (ICICI BVPS Rs527 — sits BETWEEN the two bases above)
```

**Name the basis, name the source, and read it to a filing.** A denominator that cannot survive
those three questions makes every multiple built on it decorative.

### Check 15: Full Balance-Sheet Sweep (Step 2.5 extension, 3 minutes)

Step 2.5 reconciles the **share count** — the denominator of per-share value. This check reconciles
the **numerator**. Run it on any issuer where non-operating assets could plausibly exceed ~10% of
market cap; run it always on internet, insurance, conglomerate and holdco structures.

Walk the balance sheet and list every line that **carries equity value but never passes through
operating profit**:

```
[ ] Cash, term deposits, short-term investments   ... and WHERE they sit (Check 16)
[ ] Financial assets at FVOCI / FVTPL             ... COMPOSITION, not just the total
[ ] Investments in associates (equity method)
[ ] Other investments / long-term financial assets
[ ] Investment property, non-core land, surplus assets
[ ] Deferred tax assets of realistic value
[ ] ---- and the LIABILITY side, same discipline ----
[ ] Unrecognised withholding tax on undistributed profits
[ ] Off-balance-sheet obligations (Class 10)
[ ] Minimum guarantees / take-or-pay commitments
[ ] Pension deficits, contingent consideration
```

**Every line is either valued explicitly or written to zero with a stated reason.** Silence is the
failure mode: an omitted asset does not raise an error, it produces a coherent model built on the
wrong number. Where a line's composition is unknown, that is a signal to run **Check 17**, not a
licence to apply a placeholder discount.

**Case:** TME v1 omitted a US$3.3bn portfolio (~23% of market cap) across three valuation methods
simultaneously; the same sweep that found it also found an unrecognised RMB1,725mn withholding
liability. Assets and liabilities both, or the sweep is just a bull case with extra steps.

### Check 16: Where Does the Cash Actually Sit? (60 seconds)

Cash is routinely treated as one number at face value. For China-domiciled, VIE-structured and
emerging-market issuers it is at least two numbers, and the difference is real money.

```
OFFSHORE   parent + non-PRC subsidiaries → distributable now, no withholding
ONSHORE    WOFEs + VIEs                  → 10% withholding to repatriate
                                            (5% via a qualifying HK holdco)
```

Most 20-Fs and HK annual reports disclose this in the **condensed consolidating schedule** filed
for VIE issuers — the same table that gives the VIE revenue and asset percentages. Read the split,
then check it against buyback and dividend capacity: **a company can be cash-rich and still unable
to fund a buyback without a tax event.**

**Case:** TME FY25 — RMB38,043mn total splits offshore RMB13,609mn (36%) vs onshore RMB24,434mn
(64%). The Q2 FY26 US$400mn buyback was executed out of the offshore pocket, so the capacity to
continue is a function of the *offshore* balance, not the headline. The matching liability —
RMB1,725mn of unrecognised withholding on RMB17,247mn of undistributed PRC profits — is disclosed
a few pages earlier in the same filing and was missed twice before it was read.

### Check 17: Read the Same Note Across Successive Annual Reports (5 minutes)

**The single highest-yield technique found this cycle, and it is nearly free.**

When a line item's composition is opaque in the current filing, do not discount it and do not guess
at it. Pull the **same note number from three to seven prior annual reports and read them in
sequence.** Issuers describe a holding in full when it is first acquired and grow terse as it
becomes routine — so the disclosure that is missing today usually exists in the year the position
was opened.

```
TME — Note 18(a), "Financial assets at FVOCI", read across seven 20-Fs:

FY2018-19   "SOLELY represented its equity investment in SPOTIFY"
FY2020      + subscribed ~0.78% of WARNER MUSIC GROUP at IPO for US$100mn
FY2021-22   "mainly Spotify and WMG"
FY2025      + UMG 2% by distribution-in-kind (the RMB2.37bn deemed-disposal gain)

→ Portfolio = Spotify + Universal + Warner. All exchange-listed. All liquid.
  A black box that a single filing left shut, opened by three filings in sequence.
```

**Second use — verify the marks are honest.** A time series of the line tested against the
underlying's share price tells you whether management marks in both directions. TME's FVOCI ran
RMB9,771mn (2020) → **3,168mn (2022, as SPOT fell 66%)** → 14,498mn (2024) → 26,231mn (FY25) →
19,866mn (Q1 FY26). It falls when it should. That is worth more than an assurance in the MD&A.

**Third use — reconstruct history the issuer has stopped disclosing.** Where a metric is
discontinued mid-life (TME dropped quarterly MAU/ARPPU from Q1 FY26), the historical series still
exists in prior filings and can anchor a trend even after the current disclosure goes dark.

**Applies to any issuer with a filing history.** Cost is minutes; it dissolved the largest open
unknown in the book.

### Check 18: Base-Rate Test on Any Absence (20 seconds)

**Trigger:** any sentence in a draft of the form *"management did not …"*, *"no X was declared"*,
*"the company declined to …"*, *"X was notably missing"*.

```
Before the absence may carry ANY interpretive weight:

  Did X occur in >= 2 of the prior 4 comparable periods?

  NO  -> The absence is a STRUCTURAL CONSTANT, not an event.
         Delete the sentence. Do not soften it — delete it.

  YES -> The absence is a genuine change. Proceed, but pair it with the
         PRESENCE evidence on the same underlying question before
         concluding anything.
```

**Why "comparable periods" and not "prior periods":** interim vs annual, H1 vs H2, and pre- vs
post-policy-change are different populations. Tencent declares one annual dividend each March; every
interim quarter for its entire listed history shows "no dividend declared." Comparing Q2 to Q1
rather than Q2 to Q2 manufactures a signal out of a calendar.

**The pairing requirement is not optional.** An absence and its presence-side counterpart answer the
same question and must be read together:

```
Tencent 2Q2026 — "capital returned to shareholders"

  ABSENCE side   no interim dividend      -> structural constant, ZERO information
  PRESENCE side  buyback HKD16.9bn        -> +122% QoQ vs HKD7.6bn in 1Q2026
  ---------------------------------------------------------------------------
  Correct read   distribution INCREASED SHARPLY

  Absence alone produced the exact opposite conclusion.
```

**Cost when skipped:** Tencent v2, 2026-08-12 — a governance thesis ("prioritising AI investment
over shareholder distribution") built on a non-event, while the contradicting evidence sat two
bullets away in the same release.

### Check 19: Operating / Non-Operating Decomposition Before Interpreting Any Profit Surprise (2 minutes)

**Trigger:** reported profit surprises consensus by more than ~5% in **either** direction, **or**
any of the last four quarters shows net-profit growth more than 10pp away from revenue growth (or
negative while revenue grows). Run this *before* writing a single sentence characterising the
business. The full bridge — one-offs, tax, seasonality, definition changes and the driver table —
is in `references/quarterly-profit-bridge.md`; the O/N labelling below is its step 2.

```
Walk the bridge, line by line, and label each line O or N:

  Operating profit .......................... O   <- ONLY this may
  Net gains/losses from investments ......... N      characterise
  Share of associates and JVs ............... N      the BUSINESS
  Interest income / finance costs ........... N
  FX translation / fair-value remeasurement . N
  Income tax (check for one-off items) ...... N?
  ------------------------------------------------
  Profit attributable to equity holders

State explicitly: "Of the RMB X shortfall, RMB Y is operating and RMB Z is not."
If Y is small, the business did not miss — the portfolio did.
```

**The symmetry that Step 3.5 lacks.** Step 3.5 is entered holding reported earnings and asks whether
they are *overstated*. There is no reflex asking whether they are *understated*. A depressed print
therefore passes the gate untouched and gets read at face value. Check 19 makes the question
bidirectional, and it is the same question Class 6 asks of gains.

**Worked example — Tencent 2Q2026:**

```
IFRS operating profit    67,276  vs  60,104   O   +11.9%   <- the business
Share of associates      (9,993) vs   4,473   N   -14,466  <- the "miss"
Investment gains         11,184  vs   2,638   N   +8,546
----------------------------------------------------------
Attributable profit      56,022  vs  55,628       +0.7%

Verdict: operating +11.9%, margin stable at 33%. The flat headline is
entirely a RMB14.5bn associate swing. The business missed nothing.
```

**Second use — protect the multiple.** Where the non-operating drag recurs, reported EPS stays
depressed and the headline P/E stays misleading in the *expensive* direction. Note it as a standing
monitoring item rather than re-deriving the surprise each quarter.


### Check 20: Live-Price Verification Gate (60 seconds)

Full definition: `data-sources.md` "Live Price Verification Gate" (P1–P5, recording format, "a flag is not a fix", user-supplied prices). Enforced by `validate_inputs.py` D4; P1 stays manual. Error class: `process-lessons.md` Class 15.


### Check 21: Non-Operating Asset Reconciliation (2 minutes, partly script-enforced)

**Trigger:** every valuation that adds net cash, investments or listed stakes to an operating value.
`scripts/scenario_dcf.py` enforces R1, R2 and R4 when given a `treasury` block (it stops on a missing
line, a >5% miss against the issuer's figure, or a typed `net_debt` that disagrees). R3 and R5–R7
are manual checks.

```
R1 COMPONENTS    Net cash = cash + short-term investments + term deposits /
                 HTM / wealth products − ALL interest-bearing debt (ST, LT,
                 convertibles, exchangeables). Restricted cash shown, excluded.
                 Never one XBRL tag. Every component carries its source + date.
R2 HEADLINE      Where the issuer publishes a liquidity figure ("cash, cash
                 equivalents, restricted cash, short-term investments and HTM…"),
                 the computed gross cash-like total must be within ±5% — or the
                 reconciling items are listed. Unreconciled → stop.
R3 SINGLE SOURCE Every method's non-operating add-back is READ from the one
                 computed figure. A number stated in a method basis that differs
                 from that figure by >1% → stop and reconcile.
R4 SELF-AGREE    Any quantity computed twice in one analysis (e.g. stakes in the
                 method basis vs an exposure test) must agree within 1%.
R5 STAKES        Listed stakes priced holding by holding: shares held × quote ×
                 FX, each dated (quote ≤ 5 trading days old). SHARES HELD IS READ
                 FROM THE INVESTEE'S OWNERSHIP FILINGS (Check 22), NEVER BACK-SOLVED
                 AS A RESIDUAL FROM A PORTFOLIO TOTAL AND NEVER CARRIED FROM A
                 THIRD-PARTY REPORT. Every priced stake must then CONTAIN (Check 22
                 S5): stake value ≤ carrying value of its balance-sheet line, same
                 date. Unlisted holdings get an explicit treatment (zero, or book
                 less haircut) with a reason.
R6 DATE ALIGN    Cash, debt and share count share one balance-sheet date — the
                 latest available, Tier 2 if newer than Tier 1. Subsequent cash
                 events (fines, special dividends, deal consideration) deducted.
                 Share count = period-end outstanding (+ dilution), never a
                 weighted average.
R7 MOVE REVIEW   |ΔFV| > 15% while |Δoperating value| < 5% → the non-operating
                 bridge must be printed component by component before the
                 verdict is published.
```

**Why R2 is the decisive check.** The TCOM issuer headline (RMB105.8B) was in every release. One
comparison against it would have rejected both the September (RMB67.2B gross) and the October
(RMB39.8B gross) figures. A self-consistent model can't detect a missing line; an external total can.

**R5 FX** — FX from a dated official fixing. *Case (from the SKILL.md Step 2.5 summary, moved here
2026-12-11): TCOM #29 — a 2026-10-19 valuation (run outside this project) built net cash from the
cash-and-equivalents line alone, leaving out RMB59.3B of short-term investments and deposits; FV
printed $44.74 against ~$52–58.*

**Why R3 and R4 are not optional.** Check 13 established that prose drifts and data does not. A method
basis is prose. If a number can be typed into it, it must be recomputed from the balance sheet before it counts.

### Check 22: Verify a Stake From the Investee's Own Filings — and Contain It (3 minutes)

**Trigger:** any holding in a listed company that carries value in a valuation — a stake add-back,
a SOTP component, a net-cash-plus-stakes floor, a duplicate-exposure test.

Check 21 R5 requires stakes to be priced `shares held × quote × FX`. It did not say where
`shares held` comes from, and that is where TME failed. **An investor's own filings frequently omit
the share count; the investee's ownership filings carry it outright.**

```
S1  INVESTEE SIDE FIRST   Search 13G / 13D / proxy / annual-report "Major Shareholders"
                          filed ON THE INVESTEE. Holders are named entity by entity,
                          with exact share counts. The investor's own report often
                          says only "an equity investment in X".
S2  NAME THE ENTITY       Match the EXACT legal entity. A parent's group total is not
                          the subsidiary's holding, and a listed subsidiary's slice is
                          not the parent's. Both appear in the same table.
S3  TWO DATES             Pull the holding at two dates. Static across years -> current
                          == original and the vintage question is closed. Moving ->
                          find the disposal before pricing anything.
S4  DENOMINATOR BASIS     Shares outstanding from the INVESTEE's own cover page.
                          Exclude instruments with votes but NO economic rights.
S5  CONTAIN IT            shares x quote <= carrying value of the balance-sheet line
                          that holds it, at the SAME date. A component cannot exceed
                          its total.
S6  VOTES                 Check for proxies / lock-ups. A stake with no votes is an
                          economic claim, not strategic positioning.
S7  TOTAL TABLE +         (adopted 2026-11-10) Share counts come from the investee's
    FRESHNESS             TOTAL-holding table (restricted / locked-up shares included),
                          never the tradable-float table. Every stake % — listed or
                          unlisted — is re-verified against announcements up to the
                          latest interim/annual report used in the analysis.
```

**S7 cases (Shenzhen International #43, 2026-11-09).** v1 read Xin Tong Chan's Shenzhen Expressway
holding from the float table (654.78m) instead of the total-holding table (730.71m incl. 75.93m
restricted), which invented a 134.2m "H-leg". A competing report used a Shenzhen Airlines stake of
28.09% that a June-2026 announcement had already diluted to 12.37%.

**S5 is the cheapest check in this file and it alone kills the error.** The circulating TME figure of
8,552,440 Spotify shares implies, at SPOT ~US$596, a **US$5.10bn** holding inside an FY25 FVOCI line
of **US$3.75bn** — a negative remainder for UMG and WMG. It breaks above **US$438.59/share**, and SPOT
traded far above that all year. **TME's own audited balance sheet refutes the number — one division,
no external data.** The verified 4,276,200 reconciles instead to within US$15mn.

**Case:** TME #53, 2026-10-23. Spotify holding named as *Tencent Music Entertainment Hong Kong Limited,
4,276,200 shares* in the 2019-02-01 13G (event 2018-12-31) and identically in the Ek / D.G.E. 13G/A
Amd. No.5 (event 2023-12-31). Denominator 205,832,527 off Spotify's FY25 20-F cover; beneficiary
certificates carry votes but no economic rights and are correctly excluded. All three Tencent-group
holdings sit under an irrevocable proxy to D.G.E. Investments — **zero votes**.

*Case summary (from the SKILL.md Step 2.5 block, moved here 2026-12-11): TME #53, 2026-10-23 —
Spotify carried at ~1.6% as a residual, with 4.155% and 2.5% circulating elsewhere; two Schedule
13Gs filed on Spotify name 4,276,200 shares = 2.0775%. S5 alone refuted the circulating figure with
one division.*

### Check 23: Matched-Window Rule for Flow Ratios, Segment Profit and Balance-Sheet Growth (60 seconds)

**Trigger:** any statement about cash conversion (OCF/NI, FCF/NI), working-capital days, growth in
inventory, receivables or payables, **or any annual figure built from a part-year segment result**,
at every scope. Mandatory for any seasonal business (Q4-heavy consumer, retail, tax-season,
agricultural; toll operators with H2 year-end charges).

```
W1 THREE WINDOWS   Print OCF/NI for the last full year (FY vs FY), the year-to-date vs the
                   same YTD prior year, and TTM. Never a single window.
W2 NO STUB MIXING  Never place a full-year figure beside a YTD figure as if they were a trend.
W3 COMPUTE TTM     TTM = FY(t−1) − YTD(t−1) + YTD(t). The prior-year YTD comparative is printed
                   in every quarterly/interim filing. Where it is computable, a ▲ estimate is
                   not allowed.
W4 SAME QUARTER-END  Balance-sheet growth (inventory, receivables, payables, contract
                   liabilities) is measured against the same quarter-end a year earlier, never
                   against the last year-end. Compare it with TTM or same-period revenue growth.
W5 SEASONALITY     State which quarter or half carries the cash or the profit before reading any
                   YTD figure (Anker: Q4-25 OCF ¥1,346m against an FY25 total of ¥481m).
                   Never annualise a part-year SEGMENT result (H1 × 2): use the last full-year
                   segment figure or TTM (0152 toll: H1 475.5 × 2 = 951 vs FY25 565).
```

**Scoring consequence.** Class 4 and the value-trap "accounting quality" test are scored on FY, TTM
and the 5-year aggregate. A YTD stub may lower a score only when the same-YTD comparison also
deteriorates. Where the cash-flow statement is not in the trail, W1–W3 are declared UNRUNNABLE in
Data gaps — never estimated.

**Cases:** Anker #73 and Shenzhen International #43, 2026-11-09 (Class 3 seasonal sub-case).

### Check 24: Event-to-P&L Tie for Gain-Dependent Issuers (2 minutes) — adopted 2026-11-10

**Trigger:** any issuer whose profit depends on land, REIT-injection, disposal or revaluation gains
(HK/PRC SOE holdcos, developers, conglomerates), and in any case when one gain type exceeds 50% of
attributable profit.

```
E1 LIST EVENTS    From the year's announcements, list every approval, injection, disposal or
                  land-swap event, with date and stated gain.
E2 TIE            Each event either appears in that year's segment profit or is shown as
                  recognised in a named other year. An untied event blocks normalization.
E3 NO PRICE=GAIN  A contract price, land premium or consideration is not a gain. Read the gain
                  from the segment note or MD&A.
E4 EX-GAIN SERIES Print reported vs ex-gain attributable profit for at least 3 periods before
                  any "recurring base" is stated.
E5 FINITE BANK    A depleting parcel/land bank is valued as a finite asset (remaining disclosed
                  area × realised gain per unit, haircut, discounted), never as a perpetuity credit.
E6 DIVIDEND FUND  When a period's profit is majority non-cash gains, print DPS cash cost, scrip
                  take-up, OCF and the debt movement together.
```

**Case:** Shenzhen International #43. The June initiation read FY25 (HK$2,249m) as ex-land when it
contained ~HK$2,933m of land-preparation gains (Class 6 case study). A competing report made the
mirror error: it capitalised the same finite land bank as a HK$1.2bn/yr perpetuity, worth ~HK$12bn at
10% against ~HK$7bn gross left in the disclosed pipeline. E6 on the same name: FY25 DPS cost
HK$1,124m in cash (scrip HK$45m) against a profit that was 130% non-cash land gain, while borrowings
rose HK$5.7bn in the next half.

### Check 25: Zero-Carry Test for Associates (30 seconds) — adopted 2026-11-10

**Trigger:** before normalizing any associate's or JV's drag on earnings, and before deducting or
adding any associate's carrying value in a SOTP.

```
Is the investor still recognising its share of the associate's losses (carrying value > 0)?

  YES → the drag is in reported profit; normalize it on evidence.
  NO  → zero-carried (equity-method loss cap). Its losses are NOT in reported profit and
        its carrying value is ~0: normalized contribution = 0, carrying deduction = 0.
        Value any upside as an explicit option, and check separately for guarantees or
        funding obligations (Class 10).
```

**Case:** Shenzhen Airlines inside Shenzhen International #43, 2026-11-09. Zero-carried since 2023.
A competing report added back a +HK$548m "embedded airline drag" that was not in the numbers and
deducted a HK$5.5bn carrying value that does not exist.

### Check 26: Statement Articulation and the Owner-Earnings Tie (script-enforced) — added 2026-11-10

**Trigger:** every valuation. Until this check the share count had four anchors, the price five and
net cash seven, while the owner-earnings base — the DCF's whole numerator — had none.

```
A1 CASH ROLLS      opening cash + operating + investing + financing + FX = closing cash
A2 EQUITY ROLLS    opening equity + profit − dividends − buybacks + issuance + other = closing;
                   an "other" above 10% of profit is itemised (OCI, share-based pay, senior
                   distributions, NCI)
A3 CASH WENT       five-year free cash flow ≈ dividends + buybacks + acquisitions + change in
   SOMEWHERE       net cash. Free cash flow that reached neither owners nor the balance sheet
                   was not free
A4 COMPONENT TIE   each owner-earnings component equals its statement line for the stated years;
                   maintenance capex ≤ total capex, with its basis stated
A5 ONE FIGURE      the owner earnings handed to the valuation is the computed one
A6 VS CASH         owner earnings more than 25% above average free cash flow needs a stated reason
```

Enforced by `scripts/validate_inputs.py` (D6, D7). Spec: `data-inputs.md`.

### Check 27: Provenance and the Second Pass (script-enforced) — added 2026-11-10

**Trigger:** every verdict-moving number.

```
V1 PAGE AND LINE   source, page and the line as printed are recorded with the number
V2 QUOTE MATCH     the quoted line contains the number (after scale) — catches transcription,
                   scale slips and figures supplied from memory
V3 BASIS           a verdict-mover is read from a filing, issuer release or structured filing
                   data — never an aggregator or a wire flash
V4 SECOND READ     an independent re-read of the source, without sight of the first value,
                   returns the same number
V5 HISTORY         latest three years from the filing; older years from structured data or the
                   filing's own summary; aggregator years are context only
```

Enforced by `scripts/validate_inputs.py` (D1, D8). **Why:** every earlier check is filled in by the
reader that made the error; the Great Wall price, Anker windows and Shenzhen International toll
profit all passed written gates and were caught by the user.

## Quick Reference: Share-Class Trap Cheat Sheet

### HK + China Dual-Listed (H + A)
**Symptom:** HK source shows ~1B shares; total company is much larger.
**Fix:** Total = H-shares + A-shares. Check annual report "Composition of Share Capital."

### US Dual-Class
**Symptom:** GOOGL share count alone (~5.8B) understates Alphabet (~12.5B total A+B+C).
**Fix:** Sum all classes.

### Indian Dual-Listed (NSE + BSE)
**Symptom:** Looks like 2x the shares.
**Fix:** Same shares on both exchanges. Don't double-count.

### Chinese ADRs
**Symptom:** ADR EPS differs from ordinary EPS by ratio (e.g., 8x for BABA).
**Fix:** Convert to ordinary basis OR work entirely in ADR basis. Don't mix.

### Recently Diluted (Post-Placement)
**Symptom:** Old share count from prior annual report.
**Fix:** Use most recent quarterly or post-placement count.

### Share-Basis Contamination of the NUMERATOR (investee holdings)
**Symptom:** A stake share count that is an exact small multiple — 2x, 4x, 8x — of the true holding.
**Diagnosis:** The *investor's* ADS ratio applied to an *investee* field. TME is 1 ADS = 2 ordinary
shares; its Spotify holding was carried at **8,552,440 = 2.0000x the true 4,276,200** (plus an
unexplained +40 shares).
**Fix:** ADS ratios belong to the issuer being valued, never to what it owns. Divide the suspect count
by the issuer's own ADS ratio and see whether the result is a round, filed number — then run Check 22 S5.
**Family:** the BYD error (Classes 1/4) moved from the denominator to the numerator. Every other entry
in this cheat sheet is a denominator trap.

---

## "Always Verify" Companies

For these companies (and structurally similar ones), always run extra share-count verification:

**HK-listed Chinese with H+A structure:**
- BYD (1211.HK), Tencent (700.HK, no A), Ping An (2318.HK), China Mobile (941.HK)
- All major Chinese banks listed in HK (1398, 939, 1288, 3328, 3968)
- All major Chinese energy SOEs (857, 386, 883, 2883)
- All major Chinese insurance (2318, 2628, 1336, 2378)

**US Dual-Class:**
- Alphabet, Meta, Snap, Berkshire, Visa
- Most recent tech IPOs (Airbnb, DoorDash, etc.)

**Frequently-Placed Stocks (recent dilution risk):**
- Chinese EV/tech names (BYD, NIO, XPeng, Li Auto)
- High-growth biotech
- SPAC merger products

**Non-Operating-Asset Heavy (run Check 15 — the balance sheet is a material part of the thesis):**
- Tencent (700.HK), Tencent Music (TME) — listed-equity portfolios; **note these two are not independent: Tencent is TME's controlling shareholder and holds the balance of the same Spotify position**
- HK conglomerates and holdcos (Fosun, CKH, Jardine-type structures)
- Insurance (investment book routinely exceeds underwriting profit — Class 3/8 as well)
- Cash-rich compounders where net cash exceeds ~25% of market cap (PDD, Trip.com, TME)
- Any issuer whose FVOCI, associates or term-deposit lines move by >10% of market cap year to year

---

## When in Doubt: Three Anchors

If you have only 60 seconds to verify share count:

1. **EPS back-check:** Net income ÷ EPS = shares.
2. **Market cap arithmetic:** Published mcap ÷ price = shares.
3. **Source agreement:** Do 2+ major sources report the same count?

If all three agree, you're safe. If they disagree, dig deeper.

---
