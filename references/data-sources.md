# Data Sources Reference

This file covers where and how to find primary financial data for each covered market. Always prefer official exchange filings over secondary aggregators — they are authoritative and legally required to be accurate.

> **Every number collected here goes into the inputs file and through the validator** —
> `references/data-inputs.md`. That file also defines the single source-tier ladder
> (`filing` / `issuer_release` / `structured` / `aggregator` / `wire`) used throughout the skill.

---

## Structured Sources First — where the history comes from ⚠️ NEW (Nov 2026)

The ten-year history sets the growth rate, the normalised earnings base and the profit-decline count
behind the discount rate, so it is verdict-moving. Take it from a source that is itself drawn from
filings, tie the **latest three years to the full filing**, and use aggregator series only as
`context_only` rows.

| Market | History source (one fetch) | Current share count |
|---|---|---|
| US | SEC company facts: `https://data.sec.gov/api/xbrl/companyfacts/CIK<10-digit CIK>.json` (every tagged fact) or `.../api/xbrl/companyconcept/CIK<10-digit>/us-gaap/<Tag>.json` (one line item). Send a `User-Agent` header; the filing archive (`www.sec.gov/Archives/...`) rejects clients that do not declare a contact address in it, so ask the user which address to send — never choose one for them. Each fact carries `end`, `fy`, `fp`, `form` and the filing accession number — record them as the page and quote. Both endpoints confirmed responding 2026-11-10 | Cover page of the latest 10-Q / 10-K |
| Hong Kong | The annual report's own multi-year "Financial Summary" table (`filing_summary`) | Latest "Monthly Return" or "Next Day Disclosure Return" on HKEXnews; the annual report's share-capital note for classes |
| China A-shares | 年报 "主要会计数据和财务指标" (three years per report; chain successive reports for ten) | 年报 / 季报 "股份变动及股东情况" |
| Singapore / India | The annual report's multi-year highlights table where the issuer prints one; otherwise successive annual reports | Annual report share-capital note; India: quarterly shareholding-pattern filing |

Cautions:
- **Restated comparatives.** The same period appears in several filings. Use the value from the
  latest filing that reports the period, and write a `break_note` when it differs from the original.
- **Tags differ by issuer.** A missing tag is not a zero; find the issuer's tag or read the filing.
  Foreign issuers may be tagged under an IFRS taxonomy rather than `us-gaap` — check before assuming
  no data.
- **Units.** Structured data is in single currency units; filings print thousands or millions. Set
  `quote_scale` in the provenance entry so the quoted figure reconciles (RF-10).

---

## US Markets — SEC EDGAR

**Primary source for all US-listed companies.**

### Key URLs
- **Full-text search**: `https://efts.sec.gov/LATEST/search-index?q="COMPANY NAME"&forms=10-K` (add `&dateRange=custom&startdt=YYYY-MM-DD&enddt=YYYY-MM-DD` for the ten years ending today — never a fixed range)
- **EDGAR company search**: `https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&company=NAME&CIK=&type=10-K&dateb=&owner=include&count=40`
- **Direct CIK lookup**: `https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=TICKER&type=10-K`
- **EDGAR full-text search**: `https://efts.sec.gov/LATEST/search-index?q="ticker"&forms=10-K,10-Q`

### Documents to Fetch
| Document | Frequency | Key Contents |
|----------|-----------|-------------|
| **10-K** | Annual | Full financials, MD&A, risk factors, business description |
| **10-Q** | Quarterly | Interim financials, quarterly updates |
| **DEF 14A** (Proxy) | Annual | Executive compensation, board composition, shareholder votes |
| **8-K** | As filed | Material events: earnings, acquisitions, management changes |
| **13F** | Quarterly | Institutional holdings (if analyzing who owns the stock) |

### What to Extract from 10-K
1. **Item 1**: Business description — what they do, competitive position
2. **Item 1A**: Risk factors — key threats management acknowledges
3. **Item 7**: MD&A — management's narrative on results
4. **Item 8**: Financial Statements — 3 years of income, balance sheet, cash flow
5. **Notes to financial statements**: Segment data, goodwill, debt terms, lease obligations

### Free Financial Data (US)
- **Macrotrends**: `macrotrends.net/stocks/charts/TICKER/company-name/revenue` — 10-year tables ready to use
- **Yahoo Finance**: `finance.yahoo.com/quote/TICKER/financials` — quick access
- **Wisesheets / StockAnalysis**: `stockanalysis.com/stocks/TICKER/financials/` — clean 10-year data

---

## Hong Kong — HKEx

**Primary source for all HK-listed companies (Main Board and GEM).**

### Key URLs
- **HKEx News (filing search)**: `https://www.hkexnews.hk/listedco/listconews/advancedsearch/search_active_main.aspx`
- **Company filings by stock code**: `https://www.hkexnews.hk/listedco/listconews/SEHK/[YEAR]/[MMDD]/[FILING].pdf`
- **Direct company search**: Search by stock code (e.g., 0001, 0700, 2318) at hkexnews.hk
- **Stock code lookup**: `https://www.hkex.com.hk/Market-Data/Securities-Prices/Equities`
- **Scripted lookup (both confirmed responding 2026-11-10):**
  stock id from code — `https://www1.hkexnews.hk/search/prefix.do?callback=callback&lang=EN&type=A&name=<code>&market=SEHK`;
  filings by title — `https://www1.hkexnews.hk/search/titleSearchServlet.do?sortDir=0&sortByOptions=DateTime&category=0&market=SEHK&stockId=<stock id>&documentType=-1&fromDate=YYYYMMDD&toDate=YYYYMMDD&title=<words>&searchType=0&rowRange=20&lang=EN`
  (returns each filing's title, date and PDF path; use `title=annual report` or `title=monthly`)

### Documents to Fetch
| Document | Frequency | Key Contents |
|----------|-----------|-------------|
| **Annual Report** | Annual | Full financials, business review, corporate governance |
| **Interim Report** | Semi-annual (every 6 months) | Mid-year financials |
| **Announcements** | As filed | Material events, results announcements |
| **Circular** | As needed | Major transactions, rights issues |

### HKEx Filing Categories
- Type `"Annual Report"` in the document type filter
- Type `"Results Announcement"` for earnings releases
- HK companies report in HKD (or sometimes USD for dual-listed)

### HK-Specific Accounting Notes
- HK companies use HKFRS (Hong Kong Financial Reporting Standards) — very close to IFRS
- Many HK companies have significant Mainland China operations — look for geographic segment data
- Watch for: related party transactions, VIE structures (for China-exposed companies), RMB/HKD translation effects

### Free Financial Data (HK)
- **AASTOCKS**: `aastocks.com/tc/stocks/quote/detail/main.aspx?symbol=00001` — basic financials
- **AAStocks Financials**: Good for HK blue chips
- **Yahoo Finance HK**: `finance.yahoo.com/quote/0001.HK/`

---

## China A-Shares

**Note**: Disclosure standards have improved but remain less rigorous than US/HK. Exercise additional skepticism on earnings quality.

### Key URLs
- **Shanghai Stock Exchange (SSE)**: `http://www.sse.com.cn/disclosure/listedinfo/announcement/` — search by company name (Chinese) or stock code (6-digit, starts with 6)
- **Shenzhen Stock Exchange (SZSE)**: `http://www.szse.cn/disclosure/listed/bulletinType/index.html` — stock codes starting with 0 or 3
- **CSRC (regulator)**: `http://www.csrc.gov.cn/` — regulatory filings
- **cninfo.com.cn**: `http://www.cninfo.com.cn/new/index` — most comprehensive A-share disclosure aggregator (Chinese interface)

### Documents to Fetch
| Document | Chinese Name | Notes |
|----------|-------------|-------|
| Annual Report | 年度报告 (年报) | Full audited financials |
| Semi-Annual Report | 半年度报告 (半年报) | Mid-year |
| Quarterly Report | 季度报告 | Brief quarterly update |

### A-Share Specific Warnings
- Auditor quality varies — Big Four audits preferred
- State-owned enterprises (SOEs) have different incentive structures — scrutinize capital allocation
- VIE structures: for tech/education/media companies with foreign restrictions
- Regulatory risk: sector crackdowns (fintech 2021, education 2021, gaming scrutiny)
- Watch for: frequent "non-recurring income", asset write-downs, related party transactions

### Free Financial Data (China)
- **Yahoo Finance** covers some ADRs and H-shares
- **Macrotrends** for large companies with ADR listings
- For pure A-shares, use cninfo.com.cn or the exchange websites directly

---

## Singapore — SGX

### Key URLs
- **SGX Filing search**: `https://www.sgx.com/securities/company-announcements`
- **SGXNet announcements**: `https://www.sgxnet.sgx.com/SGXNET/FWPropSearch.nsf/`
- **Company search**: Search by company name or stock code at sgx.com

### Documents to Fetch
- **Annual Report**: Full financials + business review
- **SGX Announcements**: Earnings results, material announcements
- Singapore companies use SFRS (based on IFRS)

### SGX Notes
- Singapore market has many REITs, industrials, and financial companies
- Singapore dollar (SGD) reporting standard
- MAS (Monetary Authority of Singapore) regulations are generally strong — good disclosure

### Free Financial Data (Singapore)
- **Yahoo Finance**: `finance.yahoo.com/quote/D05.SI/` (DBS example)
- **SGX website**: Basic financial data
- **Macrotrends** for large-cap SGX names

---

## India — NSE / BSE

### Key URLs
- **BSE (Bombay Stock Exchange)**: `https://www.bseindia.com/corporates/ann.html` — search by company name or ISIN
- **NSE (National Stock Exchange)**: `https://www.nseindia.com/companies-listing/corporate-filings-announcements`
- **SEBI filings**: `https://www.sebi.gov.in/`
- **MCA (Ministry of Corporate Affairs)**: `https://www.mca.gov.in/` — company registry

### Documents to Fetch
| Document | Notes |
|----------|-------|
| Annual Report | Filed with BSE/NSE — full financials |
| Quarterly Results | Mandatory for listed companies (SEBI requirement) |
| Investor Presentations | Often on company IR website |

### India-Specific Notes
- Indian companies use Ind AS (India Accounting Standards, converged with IFRS)
- Indian Rupee (INR) reporting
- Strong sectors: IT services, pharma, FMCG, banking, insurance
- Family-owned conglomerates are common — check promoter holding % and pledged shares
- Watch for: promoter share pledging (financial stress signal), regulatory issues (especially pharma FDA)

### Free Financial Data (India)
- **Screener.in**: `https://www.screener.in/company/TCS/` — excellent free tool, 10-year financials, ratios
- **Tijori Finance**: Detailed Indian company analysis
- **Moneycontrol**: `moneycontrol.com` — financials and news
- **Yahoo Finance**: `finance.yahoo.com/quote/TCS.NS/`

---

## Universal Sources (All Markets)

### Company Investor Relations Websites
Every major listed company has an IR page. Typical URL patterns:
- `[company].com/investors`
- `[company].com/investor-relations`
- `ir.[company].com`

IR pages typically contain:
- Annual reports (PDFs)
- Earnings presentation slides
- Earnings call transcripts or audio
- Press releases
- Corporate governance documents

### Web Search Strategy for Qualitative Data
Use web search to find:
1. **Competitor analysis**: Search `"[company name] vs [competitor] analysis"`
2. **Industry reports**: Search `"[industry] market share report [year]"`
3. **Management reputation**: Search `"[CEO name] interview"` or `"[company] management quality"`
4. **Customer/product reviews**: Search `"[product] review"` or check relevant review platforms
5. **Regulatory issues**: Search `"[company] SEC investigation"` or `"[company] regulatory fine"`
6. **Recent news**: Search with date filters for last 12-24 months

### Financial News & Analysis
- **Bloomberg** (articles accessible via web)
- **Reuters** company pages
- **Financial Times**
- **Seeking Alpha** (investor analysis — treat as opinion, verify numbers)
- **Value Investors Club** — high-quality write-ups from institutional investors
- **GuruFocus** — Buffett/Munger portfolio tracker, some free data

---

## Data Quality Hierarchy

One ladder, defined in `references/data-inputs.md` §2. When sources conflict, trust in this order:

1. **`filing`** — annual / interim report, 10-K, 10-Q, 20-F, ownership filing. Authoritative
2. **`issuer_release`** — the issuer's own results release with statements. Official; no notes
3. **`structured`** — regulator-hosted structured data drawn from filings (SEC company facts)
4. **`aggregator`** — Macrotrends, Screener.in, Yahoo / Google Finance, quote pages. Context only;
   quotes for the price gate
5. **`wire`** — earnings flashes and news. A logged headline, never a number in the inputs file

Analyst estimates are opinions, not data: they enter only Step 6.5 Test 4, with their dates.
"Tier 1 / 2 / 3" in older text maps to `filing` / `issuer_release` / everything below.

**Always note**: fiscal year end dates vary — Apple (Sep), Berkshire (Dec), many HK companies (Dec or Mar). When comparing across companies, normalize to calendar year or clearly label fiscal years.

---

## Share-Class Structure Warnings ⚠️ NEW (May 2026)

This is where the most expensive share-count errors happen. **Always document share-class structure explicitly before any per-share calculation.** Multi-class structures are the single most common single-point-of-failure in equity valuation.

This section was added after the BYD May 2026 incident where H-share float was incorrectly used as total shares outstanding, producing per-share intrinsic values that were 3x too high and flipping a correct PASS verdict into a wrong BUY verdict.

### Warning Class A: HK-Listed Chinese Companies (H + A Shares)

HK-listed Chinese companies typically have multiple share classes:

| Class | Listing | Investors | Currency |
|-------|---------|-----------|----------|
| H-shares | HKEx | Foreign + HK | HKD |
| A-shares | Shanghai/Shenzhen | Domestic Chinese | CNY |
| B-shares (rare) | Shanghai/Shenzhen | Foreign in domestic exchanges | USD/HKD |
| ADRs (if applicable) | NYSE/Nasdaq | US | USD |

**The trap:** HK-focused data sources (Google Finance, AAStocks) sometimes report H-share count (the float listed in HK) as "shares outstanding." This is wrong for total company valuation.

**Example (BYD as of FY25):**
- H-shares (HK-listed): ~1.10 billion
- A-shares (Shenzhen-listed): ~7.99 billion
- **Total diluted: ~9.09 billion**

Using 1.10B alone understates true company by 8x. Using 3.04B (initial error) understates by 3x.

**Example (Ping An as of FY25):**
- H-shares (2318.HK): ~7.44 billion
- A-shares (601318.SS): ~10.76 billion
- **Total diluted: ~18.20 billion**

Google Finance shows "shares outstanding · 7.45B" for Ping An — this is H-shares only, not total.

**How to verify:**
1. **Company annual report** — search for "Composition of Share Capital" or "Share Information"
2. **EPS back-check** — Reported group net income ÷ reported EPS = total shares (always works mechanically)
3. **HKEx CCASS reports** — show H-share split by holder type but ALSO total issued shares
4. **Cross-check market cap** — published mcap ÷ price = total shares (sanity check)

**Examples of HK-listed Chinese companies with dual H+A structure:**
- BYD (1211.HK / 002594.SZ)
- China Mobile (941.HK / 600941.SS)
- Ping An Insurance (2318.HK / 601318.SS)
- ICBC (1398.HK / 601398.SS)
- China Construction Bank (939.HK / 601939.SS)
- Bank of China (3988.HK / 601988.SS)
- CNOOC (883.HK)
- Petrochina (857.HK / 601857.SS)
- China Life (2628.HK / 601628.SS)
- Sinopec (386.HK / 600028.SS)

**Special case — Tencent (0700.HK):** No A-share class. All shares are H-shares. ~9.2B shares total. Easier to handle correctly, but always confirm.

### Warning Class B: US Dual-Class Structures

| Company | Classes | Notes |
|---------|---------|-------|
| Alphabet | GOOGL (Class A, voting) + GOOG (Class C, non-voting) + Class B (private, super-voting) | Sum all three for total; GOOG and GOOGL trade publicly |
| Meta | Class A + Class B (super-voting, private) | Class B held by founder/insiders |
| Berkshire Hathaway | BRK.A + BRK.B | Different prices, but BRK.B is 1/1500 of BRK.A economic interest |
| Visa | Class A (public) + Class B + Class C (held by banks) | Conversion ratios apply |
| Snap | Class A (non-voting public) + Class B + Class C | Founder control via Class C |
| Liberty Media | Multiple tracking stocks | Complex; verify carefully |

**Action:** Always sum ALL classes for total shares. Most reported earnings/EPS are on a combined basis, so total shares = combined.

### Warning Class C: Indian Equities (NSE + BSE)

The same shares trade on both NSE and BSE. Total share count is NOT NSE + BSE.

| Source | What it shows |
|--------|---------------|
| NSE listing | Same shares as BSE; price may differ slightly due to liquidity |
| BSE listing | Same shares as NSE |
| Company annual report | True total share count |

**Don't double-count.** Look at the company's reported share capital.

### Warning Class D: Chinese ADRs

| Company | Underlying | ADR Ratio |
|---------|-----------|-----------|
| Alibaba (BABA) | 1 ADR = 8 ordinary shares | Confusing for per-share metrics |
| JD.com (JD) | 1 ADR = 2 ordinary Class A shares | |
| Baidu (BIDU) | 1 ADR = 8 Class A ordinary shares | |
| Pinduoduo / PDD | 1 ADR = 4 ordinary shares | |
| NetEase (NTES) | 1 ADR = 5 ordinary shares | |
| NIO (NIO) | 1 ADR = 1 Class A ordinary share | Simpler |

**Ratios change.** Read the current ratio from the cover of the latest 20-F or the depositary's
notice and record it as `meta.ads_ratio`; the table above is a dated example, not a source.

**Critical:** ADR price ≠ ordinary share price × ratio always — premium/discount exists. EPS reported per ADR ≠ EPS per ordinary share. Always confirm which basis you're using.

### Warning Class E: SPAC / Recent IPO / Post-Placement Companies

Companies that have recently:
- Completed an IPO
- Issued PIPE or follow-on offerings
- Completed share placements (HK Chinese companies frequently)
- Granted significant ESOPs / restricted stock units
- Issued convertible notes

...will have share counts that differ between pre/post-event reporting. Always use the most recent post-event count.

**Example:** BYD completed a HK$43.5B placement in early 2025, adding ~130M H-shares. Pre-placement and post-placement share counts differ. Reports written in 2024 may still cite the lower count.

### Warning Class F: Treasury Shares

"Shares issued" can include treasury shares (shares the company has bought back but not retired). For valuation, use:

```
Diluted Shares Outstanding = Issued Shares - Treasury Shares + Dilutive Instruments
```

Where dilutive instruments include:
- In-the-money options
- Convertible notes (if dilutive under if-converted method)
- Warrants
- Restricted stock units

The reported "diluted EPS" already accounts for these — back-solving from diluted EPS gives you the right count.

### Warning Class G: Perpetual / AT1 / Preference Capital ⚠️ NEW (July 2026)

**FIRST — run the classification gate.** The trap only exists where the instrument is classified as
**equity**. Check before anything else:

```
EQUITY-classified    → trap LIVE. Distribution is NOT in net profit. Subtract it.
                       HK/PRC insurer perpetual capital securities live here.

LIABILITY-classified → NO TRAP. Coupon is in interest expense; net profit is
                       already net of it. Anchor 2 clean by construction.
                       Indian bank AT1 (RBI Basel III / Banking Regulation Act
                       schedule format) and mainland capital supplementary
                       bonds (subordinated debt) live here.
```

**The name of the instrument tells you nothing — its classification tells you everything.** Sweep
of 2026-07-27: HDFC Bank and ICICI Bank both carry AT1 and **neither** produced the trap, because
both report it under borrowings. Skipping this gate false-alarms on most of a financials sleeve.

**Where the gate returns EQUITY — equity in form, senior in substance.** Perpetual capital
securities, AT1 notes and preference shares are presented *within* equity but rank **ahead of**
ordinary shares for both distributions and liquidation. Two consequences, both live:

```
1. SHARE COUNT
   Basic EPS is struck AFTER the senior distribution.
   Implied Shares = (Profit attributable to owners − senior distribution) ÷ basic EPS
   Skip the subtraction → share count overstated (3.83% on China Taiping FY25)
   ALWAYS state resolution: ±(0.5 × 10^−dp)/EPS. A gap below resolution is
   rounding, not a finding. EPS at 2dp on a ~1.00 base resolves only ~±0.5%.

2. PER-SHARE VALUE METRICS
   Issuer-published EV/share, NAV/share, BV/share may divide TOTAL equity
   by ordinary shares — attributing senior capital to ordinary holders.
   Strike an EX-PERPETUAL version before valuing on it.
   (China Taiping FY25: EVPS HK$58.297 → HK$53.85 ex-perp, −7.6%)
```

**Where to look:** statement of changes in equity (the distribution line); equity note (instrument
carrying value); and check for **subsidiary-level** perpetuals sitting inside non-controlling
interests — these are easy to miss because they never touch the parent equity note.

**Who carries them:** mainland Chinese insurers and banks (perpetual bonds and capital supplementary
bonds are routine regulatory capital), Indian banks (AT1), European banks, and utilities/REITs with
hybrid capital. **Assume present until checked** for any financial.

**Not a share-class problem.** This is orthogonal to Warning Classes A–F. An issuer with one share
class, one listing and a perfectly clean Anchor 4 can still fail here. The trap is in the **capital
stack**, not the share register.

### The Four Reconciliation Anchors

Before any per-share calculation, verify all four (SKILL.md Step 2.5). This is their one full
definition — moved here from SKILL.md on 2026-12-11, replacing a shorter copy.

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

**Anchor 4 recording template:**
```
□ Class 1: ___ B shares (source: ___)
□ Class 2: ___ B shares (source: ___)
□ Class 3: ___ B shares (source: ___) [if applicable]
□ Total: ___ B shares
□ Reconciled with EPS back-check: Yes/No
```

If any anchor fails → re-source from primary filings and re-run all four; what stays open is a GAP or
a CONFLICT (`data-inputs.md`).

### Quick-Lookup Patterns

**"What's the right share count for an HK-listed Chinese company?"**
1. Annual report → "Composition of Share Capital" section
2. EPS back-check (NI ÷ EPS) using group-level numbers
3. Cross-check via market cap arithmetic

**"What's the right share count for a US company?"**
1. Most recent 10-Q cover page (shares outstanding as of recent date)
2. 10-K share count
3. EPS back-check using group-level numbers

**"What's the right share count for an Indian company?"**
1. Annual report
2. NSE listing page (NOT BSE — they're the same shares)
3. EPS back-check

**"What's the right share count for a SPAC / recent IPO?"**
1. Most recent 10-Q
2. Subtract any subsequently announced buybacks
3. Add any subsequent issuances (read 8-K filings)
4. EPS back-check using most recent quarter's reported EPS

---

## Verdict-Moving Numbers — When to Escalate

The hierarchy above tells you which sources to trust. This section tells you when a number must come from a `filing`, `issuer_release` or `structured` source rather than an aggregator. The validator enforces it (D1, D8).

**The ±20% rule:** if shifting a number by ±20% would flip the recommendation (Buy / Hold / Avoid) or push intrinsic value outside the margin-of-safety band, that number is **verdict-moving** and must be verified against the primary filing before the report reaches verdict stage. Aggregator data is not sufficient for verdict-movers.

Typical verdict-movers:
- Net cash / net debt position
- Owner earnings or FCF base used in DCF
- Non-operating assets in SOTP valuations
- Classification of items as recurring vs. one-time
- **Share count — basic vs. diluted vs. post-buyback vs. all-class total** (see Share-Class Structure Warnings above)
- Segment revenue/profit for moat assessment
- **Any historical year that feeds a growth rate, a normalised average or the operating-profit
  decline count behind the discount rate** (Step 3b) — in practice the whole history used in Step 6

Non-verdict-movers (aggregator acceptable, marked `context_only` in the inputs file):
- Years shown in a chart but excluded from growth, normalisation and the decline count
- General margin trend direction
- Peer figures used only for narrative context

---

## Live Price Verification Gate ⚠️ NEW (October 2026)

**A live price is a verdict-moving input like any other.** Margin of safety, reverse DCF, the
price-versus-floor comparison and the entry-zone trigger all hang off one number, and it is the one
number in the analysis that is fetched last, from a Tier 3 page, under the least scrutiny. The share
count gets four anchors; until this section, the price got none.

*Derivation — Great Wall Motor (2333.HK), 2026-10-08.* An Investing.com page displayed **HK$8.64**
under a header reading "Closed·10/07". The true 7-Oct close was **HK$7.115**. The page was a stale
cached snapshot: its own FAQ read "As of Jul 12, 2026", and it showed a **52-week low of HK$8.23**
while the command center already held an **11-Sep close of HK$7.58** and the company's own September
buyback disclosures averaged **~HK$7.40**. The date conflict was noticed, written up as
"single-source ▲" — and the quote was used anyway. Every downstream price-relative statement was
wrong: MoS 30% (true 42%), "price sits on the EPV floor" (true: 15% *below* it), reverse DCF −0.1%
(true −3.0%). Caught by Mike the next day, not by any gate.

### The five checks — run on every live price before it enters any calculation

```
P1  TIMESTAMP     The quote's own date/time, read from the data itself (quote line, chart
                  tooltip, "as of" field) — not from a page header or template label.
                  Any internal date conflict on the page (header vs FAQ vs meta)
                  → REJECT THE SOURCE. Do not flag-and-use.

P2  FRESHNESS     Quote date within 1 trading day of the analysis date, or explicitly
                  labelled as an older vintage (Check 12 handles the ex-dividend leg).

P3  RANGE         The source's 52-week LOW must be ≤ every price already on file for this
    COHERENCE     name within the trailing 52 weeks (command-center pxNow / pxAnalysis,
                  prior reports, company buyback or placement prices); its 52-week HIGH
                  must be ≥ every such price.
                  A 52-wk low ABOVE a price you already hold is proof the page is stale
                  → REJECT THE SOURCE.

P4  MOVE CHECK    Compute the move vs the LAST PRICE ON FILE.
                  |move| > 10%  → requires a second independent source within ±2%,
                                  or a dated event that explains it (results day, etc.).
                  Direction sanity: if the company has been BUYING BACK below the quote
                  since the last price on file, a rise needs a source.

P5  TWO SOURCES   Two independent sources agreeing within ±2%, at least one passing P1
                  with an explicit timestamp. Where only one source survives P1–P4, the
                  price may be used with ▲ single-source — but a source that FAILED any
                  of P1–P4 may not be used at all. A flag is not a fix.
```

**User-supplied prices outrank aggregators.** Mike follows his names daily. When he gives a price,
adopt it, verify it, and correct downstream — do not defend the aggregator figure (Key Principle 10).

**The ±20% sensitivity band does not cure a bad quote.** On GWM the band around HK$8.64
(HK$6.91–10.37) did contain the true price, and the *verdict* survived — but the band tests verdict
robustness only. **Statements of position relative to a fixed level** (above/below the EPV floor,
inside/outside the entry zone, which tripwire has fired) are not protected by it and flipped.

### Recording format (Data Trail row, mandatory)

```
| Price (2333.HK) | HK$7.115 | Source A (timestamp) + Source B / user-supplied | 2026-10-07 close |
|                 |          | P1 ✓ P2 ✓ P3 ✓ (52-wk low ≤ 7.58 on file) P4 ✓ P5 ✓      |                  |
```

### Source behaviour observed (HK names, 2026)

| Source | Observed failure | Use |
|---|---|---|
| Investing.com | Serves cached snapshots; header date can disagree with on-page data | P1 check mandatory; never sole source |
| Google Finance | No listing for some H-shares (2333:HKG not found) | Absence ≠ error; use another source |
| Sina HK quote page | Placeholder / mixed-vintage fields on the same page (e.g. 昨收 122.45 beside 最新价 11.28) | Reject when internal fields conflict |
| Futu (futunn.com) | 403 rate-limits to automated fetch | Retry later or use alternative |
| StockAnalysis | Can lag by weeks, but **labels its own timestamp honestly** | Passes P1; check P2 |
| Company buyback / placement disclosures (HKEX) | Not a quote, but a Tier 1 traded price with a date | Use as a P3/P4 anchor |

---

## Red-Flag Patterns from Past Analyses — 历史教训

Specific mistake classes that have surfaced in real work. Check for each explicitly on any SOTP, DCF, or verdict-stage analysis.

### RF-1. Pending M&A in current SOTP
Announced-but-not-closed acquisitions must not appear in the current sum-of-parts. Either exclude, or model pro-forma separately with the pending status clearly disclosed.
*Case: TME — pending Ximalaya acquisition was initially double-counted in SOTP.*

### RF-2. Unverified stakes or cross-holdings
Minority investments and strategic stakes must come from the most recent annual report's notes, not from press summaries or legacy filings. **For a listed investee, the share count is read from the investee's own ownership filings** (13G/13D, "Major Shareholders" / top-holder tables) — checks.md Check 22 (added 2026-10-23) — and never back-solved as a residual from a portfolio total. **Use the investee's total-holding table (restricted shares included), not the tradable-float table, and re-verify every stake % against announcements up to the latest filing used** (Check 22 S7, 2026-11-10). **Before normalizing or deducting an associate, run the zero-carry test** (Check 25).
*Case: TME — unverified Spotify stake estimate drove a ~$11B vs. ~$6.4B non-operating asset discrepancy until corrected against the balance sheet; resolved 2026-10-23 to 4,276,200 shares from two Schedule 13Gs filed on Spotify.*

### RF-3. Headline loss vs. cash performance
For companies reporting large GAAP losses, separate cash impact from non-cash impairments, fair-value remeasurements, and one-time writedowns before concluding anything about operating health.
*Case: Fosun — headline loss was dominated by non-cash impairments; core operations were healthier than the bottom line suggested.*

### RF-4. Mixed data vintage
DCFs combining annual actuals with quarterly run-rates must label vintage per line. Do not silently blend annual and quarterly figures.
*Case: BYD — FY2025 actuals (¥804B revenue, 17.7% GM) alongside Q1 2026 sales (700K units, -30% YoY) required explicit vintage labeling.*

### RF-5. Currency and listing-venue mismatches
Price in HKD, financials in RMB, ADR ratio ≠ 1:1 — verify the full conversion chain. For H-share vs. A-share dual listings, confirm which share class the EPS and book value correspond to. **Any FX rate used in a valuation leg comes from a dated official fixing, printed with its date — never assumed** (process-lessons.md Class 2; cases: TCOM 2026-09-23, Shenzhen International 2026-11-09).

### RF-6. Share count confusion
Match the share count to the period of the earnings figure. For companies with aggressive buybacks, current shares outstanding can diverge meaningfully from weighted-average diluted.

### RF-7. Wrong share class as total ⚠️ NEW (May 2026)
For HK-listed Chinese companies (and other dual-class structures), HK-focused data sources sometimes report H-share float as "total shares outstanding." This understates true total by 2x–10x.
*Case: BYD May 2026 — initially used 3.04B shares vs. actual 9.085B (H + A combined). 3x error. Caught only when user provided market cap. Required full report rewrite. See Share-Class Structure Warnings section above for the full reconciliation protocol.*
*Reproduction test on Ping An: Google Finance shows "shares outstanding 7.45B" — this is H-share only. True total: ~18.2B (H + A). EPS back-check (NI ÷ EPS) confirmed.*

### RF-8. Stale cached quote accepted as live ⚠️ NEW (October 2026)
A Tier 3 quote page served an old snapshot under a current-date header. Signals present and ignored:
the page's own FAQ date disagreed with its header; its 52-week low sat above a price already on file;
the "rise" ran opposite to the company's own buyback prices. Run the **Live Price Verification
Gate** (P1–P5) on every live price.
*Case: Great Wall Motor (2333.HK) refresh, 2026-10-08 — HK$8.64 used vs true HK$7.115 (+21%). MoS,
reverse DCF and the price-vs-floor statement were all wrong; caught by the user the next day.*

### RF-9. Seasonal-window mismatch ⚠️ NEW (November 2026)
A flow ratio, a segment profit or a balance-sheet growth rate compared across windows of different
length or season: FY vs a YTD stub, September vs December, H1 × 2 vs a full year. Print FY,
YTD-vs-YTD and TTM; measure balance-sheet growth quarter-end on quarter-end; never annualise a
part-year segment result. Full rule: checks.md Check 23 (W1–W5).
*Cases: Anker #73, 2026-11-09 — "cash conversion broken down" built on FY25 OCF/NI 0.19 vs a 9M stub
0.16; TTM was 0.60 and 9M-on-9M improved −0.45 → +0.17. Shenzhen International #43 v1, 2026-11-09 —
toll segment H1 × 2 = HK$951m vs FY25 HK$565m.*


---

### RF-10. Scale or per-share basis slip ⚠️ NEW (November 2026)
A figure read in thousands and stored as millions, RMB 亿 read as millions, or a per-depositary-share
figure set beside an ordinary-share count. The inputs file declares one scale and one currency; the
quote-matching check (D1) and the unit check (D2) catch the slip when the quoted line is recorded
as printed with its `quote_scale`.

---

## Data Trail — 数据台账

**Mandatory, and generated.** Every report carries the Data Trail printed by
`python3 scripts/validate_inputs.py inputs_X.json --trail`: every verdict-moving number with its
document, page, quoted line, basis and second-pass read, plus the price sources and FX fixings. It
is not typed and it is not limited to a "top 5–10". The rows below show the older hand-built format
for reference only.

| Metric | Value | Source | Date retrieved | Vintage |
|--------|-------|--------|----------------|---------|
| Revenue FY2025 | ¥804B | BYD FY2025 annual report, p.XX | 2026-04-10 | FY2025 reported |
| Net cash | HK$62B | Xiaomi FY2025 annual report, balance sheet | 2026-04-08 | As of 2025-12-31 |
| Q1 2026 units | 700K | BYD monthly sales press release | 2026-04-15 | Q1 2026 |
| **Share count (total)** | **9.085B** | **BYD FY2025 AR composition + EPS back-check (32.62B ÷ 3.58 = 9.11B ✓)** | **2026-05-18** | **Post-2025 placement** |

Purpose: any report can be re-audited six months later to know exactly what went in and where it came from.

**Data gaps.** Alongside the trail, list every field that could not be filled and what was done about
it (re-sourced from which filing / estimated on what basis / left blank). An empty debt, share-count or
tax field blocks valuation until re-sourced — a page that returns no debt figure has not told you the
company has no debt.

**Mandatory rows for share-class structure (added May 2026):** Any company with dual-class, dual-listing, or recent dilution must include explicit share-count row in the Data Trail with the reconciliation source noted (EPS back-check is the most reliable).

---

## Estimation Discipline

When an exact number is unavailable and an estimate is used:

1. **Label it** — prefix with `~` or annotate `(est.)` in tables
2. **Cite the basis** — "estimated from peer-average EV/EBITDA of 8x" is acceptable; "estimated" alone is not
3. **Sensitivity-test it** — if the estimate is verdict-moving (per §"Verdict-Moving Numbers" above), run the DCF/SOTP at the estimate ±20% and report the resulting range

---

## Pre-Verdict Checklist

Run before finalizing any Buy / Hold / Avoid recommendation:

- [ ] **Inputs file validated at the final stage and the outcome stated — VERIFIED, QUALIFIED or
      UNRESOLVED — with the data-status box in every deliverable and every gap, conflict, NOTE and
      FLAG printed (`references/data-inputs.md`). QUALIFIED: verdict PROVISIONAL, conviction ≤ 6,
      margin of safety +10. UNRESOLVED: each reading shown, no verdict** ⚠️ NEW
- [ ] Every verdict-moving number has a Tier 1 or Tier 2 source
- [ ] **Share count reconciled via all four anchors (per Share-Class Structure Warnings section)** ⚠️ NEW
- [ ] **Classification gate run: senior instrument is EQUITY or LIABILITY? (Warning Class G) — only
      equity-classified instruments require the Anchor 2 subtraction** ⚠️ NEW
- [ ] **Where equity-classified: distribution deducted before Anchor 2, and any issuer-published
      per-share value metric restated ex-perpetual** ⚠️ NEW
- [ ] **Anchor 2 reported as "passes at ±X% resolution", never as an unqualified pass** ⚠️ NEW
- [ ] **Book-value denominator READ FROM A FILING, not derived from a ratio, and its GAAP basis named
      where the issuer publishes more than one (e.g. 20-F filers: US GAAP vs local)** ⚠️ NEW
- [ ] **Price vintage stated, and checked for an ex-dividend date passing since the quote (RF-4)** ⚠️ NEW
- [ ] **Live price passed P1–P5 (timestamp, freshness, 52-wk range vs prices on file, >10% move
      second-sourced, two sources) and recorded in the Data Trail with check marks (RF-8)** ⚠️ NEW
- [ ] No pending M&A is embedded in current SOTP (RF-1)
- [ ] **Listed stakes: share count read from the investee's own ownership filings (RF-2 / Check 22)**
- [ ] Headline losses/gains decomposed into cash vs. non-cash (RF-3); **for gain-dependent issuers,
      each gain event tied to a year's segment profit before normalizing (Check 24)**
- [ ] Data vintage labeled per line for time-sensitive figures (RF-4)
- [ ] Currency and share-class conversions verified (RF-5, RF-6, RF-7); **FX from a dated fixing**
- [ ] **Cash conversion, working capital and part-year segment figures on matched windows (RF-9)**
- [ ] Data trail table present for top inputs (including share-count row for multi-class stocks)
- [ ] Estimates flagged with basis and sensitivity tested if verdict-moving
- [ ] **"Data gaps" list present; no empty debt, share-count or tax field reached the valuation**
      (an empty field is re-sourced from the filing, never assumed zero or "cash ≈ debt")
- [ ] **Fiscal-year convention stated; consensus and price targets carry their dates**
