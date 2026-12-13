# Brief 1 — Evidence pack (one per case)

**Output:** `backtest/cases/<ID>/backtest_<ID>_data.json` on the tranche branch. Model the layout on
`cases/COST-2013/backtest_COST-2013_data.json` (open only that file for the layout; do not open any `outcome_*`,
`results_*` or `outcomes.json` file).

## The one rule

**Nothing published after the as-of date.** Every document carries its `published` date, and that date must be on or
before as-of. No later filings, restatements, news, price series or "what happened next". If you already know how the
stock did, do not let it choose which facts you record: record the same fields for every case.

## Steps

1. **Fix the as-of date.** Tranche A uses the registered date in `cases.json`. Tranche B: find the anchor filing named in
   `cases.json`, record its filing (acceptance) date and accession, then as-of = filing date + 7 calendar days. Do this
   before reading any figure.
2. **Documents.** List every source as `{id, doc, url, published}`. Prefer the filing itself (10-K, 20-F, HKEX annual
   report) and SEC XBRL company facts; an aggregator may give context only.
3. **Ten fiscal years** ending with the anchor year, under `annual_<CCY>_million`, one entry per year:
   `period_end`, `revenue`, `op_profit` (reported operating income; say in `notes.op` what sits inside it), `pretax`,
   `tax`, `ni`, `da`, `capex`, `ocf`, and `src` (document id and page / table). Leave a field `null` if it is not in a
   reachable filing; never fill it from memory.
4. **Balance sheets** for the same years under `balance_sheet_<CCY>_million`: PP&E, receivables, inventories, other
   operating assets, operating liabilities (payables, accruals, deferred revenue), `ic_org` (organic invested capital:
   operating assets less operating liabilities, **excluding goodwill, acquired intangibles, investments and cash**),
   cash, short-term investments, debt lines, equity, non-controlling interests, `src`.
5. **Non-operating items inside operating profit** (investment gains, interest income, share of associates), per year,
   with source, so the valuing agent can take them out.
6. **Stock-option cost (adopted 2026-12-13).** For every year in the ten-year window whose fiscal year began before
   15 Jun 2005 (US GAAP), record the SFAS 123 / 148 footnote lines: reported net income, pro forma net income, and the
   "deduct fair-value expense, net of tax" line, with document and page. For later years record the SBC expense line.
   If the company had no option plan, quote where the filing says so.
7. **Listed subsidiaries (adopted 2026-12-13).** If a listed subsidiary has a non-controlling interest, record the
   minority percentage, the subsidiary's share count and its market price on as-of (dated, with source), so the
   minority can be deducted at market.
8. **Segments** for R1: revenue (and operating profit where filed) by segment for the last four years, under
   `segments_by_year` and `segments_R1` (window, start and latest revenue, latest profit).
9. **Moat facts** and **EQ facts** (dated on or before as-of): market share statements, pricing actions, renewal or
   retention data, gross-margin series, returns, entrants; one-time items, dilution and buybacks, investment income,
   working capital and cash conversion, SBC, related parties, off-balance-sheet items, acquisitions and goodwill. Quote
   the filing; give the page. Facts only, no scores.
10. **Share data, market cap, yields.** Period-end and cover share counts, weighted basic and diluted, EPS; a published
    market cap with the price it was struck at and its date; the local and US 10-year government yields at as-of.
11. **Price:** `{date: last trading day before as-of, close: null, currency, source: "awaiting Mike"}`.

## Done when

Every field is either sourced or `null` with a reason in `notes`, the file is valid JSON, and the commit message names
the case. Then the case can go to blind scoring.
