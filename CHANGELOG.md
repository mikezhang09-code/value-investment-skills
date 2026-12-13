# Change Log

> Every dated rule change, collected on 2026-12-11 from the files that used to carry their own logs,
> so that history is not read on every run. The skill does not load this file. Entries keep their
> original wording and order; a reference to a numbered Check in `process-lessons.md` written before
> 2026-12-11 now means `references/checks.md`.

---

## Cross-file

- **2026-12-13 (e)** — **`scripts/compounder_track.py` added; first S1 trial-log row.** `validate_inputs.py` imports
  `compounder_track` from its own directory for check D12, but the module lived only in `backtest/`, so a live run with
  `meta.compounder_candidate` true stopped on the import. The same file is now in `scripts/` (copied unchanged; it imports
  `scenario_dcf`, which is already there). Project Knowledge must carry it under `claude/` beside the other scripts.
  `references/s1-trial-log.md`: first entry, Kweichow Moutai 600519.SH quick thesis of 2026-12-13 — S1 fired at 1%
  (D12 ELIGIBLE, implied return 6.34% ≥ 4.0%, moat full 25 / files-only 21), verdict PASS, FV ¥1,155.17.
- **2026-12-13 (d)** — **S1 adopted as a trial rule; moat scored on two readings (Mike).** After Tranche B was scored
  (CL-2013 the first eligible trap, correctly rejected; eligible winners 3/3, traps 1/3), Mike chose not to enlarge the
  sample. (1) SKILL.md Step 7: the **S1 trial starter**, the one exception to "no new money below R": a name not owned,
  D12 ELIGIBLE, implied return ≥ r − 4 → 1–2% starter; the verdict word, fair value and entry zone are unchanged; the
  report prints an "S1 trial starter" line and the command-center note "S1 1%/2%"; every firing and near-miss is logged in
  the new `references/s1-trial-log.md`; amended on the first wrong call. (2) `moat-analysis.md` "Two readings": files-only
  and full (files + general knowledge dated before the analysis); a knowledge point needs a dated source; full sets the
  class, r, terminal RONIC and E1; files-only sets the S1 size (2% if ≥ 24, else 1%). (3) `data-inputs.md` D12 and
  `checks-index.md` reworded: ELIGIBLE opens the S1 starter, never the verdict word or data status. G, the compounder
  track's valuation and R1 stay not adopted. No script changed. Backtest record: `backtest/intrinsic-value-ADDENDUM_2026-12-11_S1.md`.
  Added before merge (Mike, 13:33 UTC): where a dated moat source comes from (issuer documents, competitors' filings,
  regulators, industry data in dated reports; never the model's own knowledge), a moat-evidence allowance of up to 3
  extra fetches when the files-only total is 20 or more (`working-conventions.md` §3), and a note in the S1 log that the
  backtest's knowledge points were unsourced.

- **2026-12-13 (c)** — **Backtest scorer reads `price_end_equivalent`. A measurement fix, not a method change.**
  `backtest/run_backtest.py` `realized_cagr` now uses an outcome's `price_end_equivalent` (end-date close plus the
  end-date value of shares distributed to holders, per current share) in place of `price_end` when it is present and
  numeric; `split_factor` still applies, and a missing, null or non-numeric value falls back to `price_end`. Hurdles,
  `FN_MARGIN`, classifications, the S1 / G / adoption-bar logic and all timestamps are unchanged, and no frozen file was
  edited or re-run. Realized returns that move: GOOGL-2013 14.98% → 20.84% a year (+5.86 points; the 2014 Class C
  distribution and the 2015 adjustment shares were missing) and IBM-2011 4.46% → 4.52% (+0.06 points; the 2021
  Kyndryl shares). No other case carries `price_end_equivalent`, and no TP / FN / TN / FP label or DECISION line
  changes. `backtest/briefs/outcome-entry.md` now says spin-off value goes in `price_end_equivalent`, not in
  `dividends_per_share`, with `price_end` kept as the plain close. One test added; 173 tests pass.

- **2026-12-13 (b)** — **Option-cost rule adopted (Mike); S1 adoption bar.** (1) `validate_inputs.py` check **D13**
  and `oe_year`: for a fiscal year that began before stock options were expensed (US 15 Jun 2005; IFRS 1 Jan 2005), owner
  earnings deduct the after-tax option cost from the SFAS 123 / 148 footnote (`option_cost_after_tax`, basis footnote /
  fill / no_plan); an OC-3 fill uses the footnote years' average ratio (▲▲); an option cost after expensing, or any
  stock-compensation add-back, is a CONFLICT. Footnote figures are verdict-moving (D1; `quoted_values` may list a
  subtrahend as negative). `compounder_track.py` strikes NOPAT after the same cost. `data-inputs.md`, `checks-index.md`
  and `intrinsic-value.md` Method 1 Step 1 rule 2 updated. Live coverage is affected only through the add-back and
  double-count checks. (2) `backtest/`: method note marked ADOPTED; S1 addendum amendments registered 02:55:44 UTC —
  option cost and a listed subsidiary's minority interest at market for cases registered from now on, and an adoption
  bar for S1 and S1 + G (at least three counted eligible winners and three eligible traps; `run_backtest.py`
  `adoption_bar`). No frozen result changed. 104 script tests and 68 backtest tests pass. (3) Cases to reach the bar
  registered (S1 addendum amendment 4): Tranche A = the six unvalued 2026-12-10 cases, run first; Tranche B = CL-2013,
  PG-2013, MMM-2018, MDT-2015, 0322-2013; reserve 0151-2013 (`cases.json` `s1g_tranche_b`). `backtest/briefs/` holds
  the evidence, blind-scoring and outcome briefs for a second agent, with the per-case handoff path.

- **2026-12-13** — **Repository and Claude Project brought back in step. No analytical rule changed.**
  (1) `scripts/validate_inputs.py` replaced by the `backtest/` copy, which the Project has run since
  2026-12-10: it adds D12 (compounder-track eligibility; informational, SKIP or FLAG only, never changes
  the outcome) and lets a published market cap carry `struck_at_price` / `struck_on`, so a cap from
  another day tests the share count rather than the price move (used by the 2026-12-12 META and CRM
  refreshes). `data-inputs.md` and `checks-index.md` note both. All 96 script tests and 64 backtest
  tests pass. (2) Added from the Project: `backtest/intrinsic-value-ADDENDUM_2026-12-10.md` (compounder
  track, backtested, not adopted), `backtest/option-cost-method-note_2026-12-12.md` (pre-2006 option
  cost and the proposed D13, not binding) and `history/process-lessons-ADDENDUM_2026-12-11.md` (the
  merged earnings-quality gate addendum, kept for its reasoning and the command-center audit).
  (3) `docs/claude-project-instructions.md`: the Stock Deep Analysis project instructions as of
  2026-12-13, the project-specific layer on top of `working-conventions.md`.

- **2026-12-11 (d)** — **Context-load restructure. No analytical rule changed; one procedural change:
  what is read at Stage 0.** (1) Change logs moved here from `SKILL.md`, `process-lessons.md`,
  `intrinsic-value.md`, `industry-playbooks.md`, `earnings-quality-and-distortions.md`,
  `data-inputs.md` and `working-conventions.md`. (2) `process-lessons.md` split: `references/checks.md`
  holds the full text of Checks 1–27, the share-class cheat sheet and the "always verify" list;
  `process-lessons.md` keeps error classes 1–16, process behaviors and recognition patterns (a pattern
  misfiled in the update log moved to the patterns); new `references/checks-index.md` lists every gate,
  check, RF pattern and error class and carries the pre/during/post-analysis checklists. (3) One home
  per rule: the four reconciliation anchors moved from SKILL.md Step 2.5 to `data-sources.md`
  (replacing its shorter copy; its "STOP" line aligned with the three-outcome gate); SKILL.md's
  copies of P1–P5 and Checks 21–25 became one-line pointers; Checks 1, 2 and 20 in `checks.md` point
  to `data-sources.md`. (4) Stage 0 reads `SKILL.md`, `working-conventions.md`, `data-inputs.md` and
  `checks-index.md` (+ addenda); `data-sources.md` at Step 2; `report-template.md` at Step 10 (Step
  10.5 records it); `checks.md` when a check fires; `process-lessons.md` on demand. Merged on top of
  remote commit c339dea (earnings-quality gate); its +10-point rule carried into `intrinsic-value.md`,
  `data-inputs.md` and a Step 3.5 row in `checks-index.md`. Stage 0:
  268 KB → 86 KB. (5) History records moved to `history/`.

---

## `SKILL.md`

- **2026-12-11 (c)** — **Rule change: no new money below the required margin of safety.** Step 7's
  four guideline bands (the 10–25% "accumulate slowly" band sat below the 25% requirement) replaced
  by one table keyed to R, the required margin after all add-ons: ≥ R + 15 → BUY; R to R + 15 →
  ACCUMULATE; below R → WATCHLIST, or HOLD if owned; above fair value → PASS, or HOLD / trim if owned.
  Step 9 definitions and `portfolio-construction.md` "When to Add" aligned. **Dashboard theme:**
  Dark Luxe is the default for single-stock dashboards as well as portfolios (`web-report`). Existing
  ACCUMULATE rows below their required margin move to HOLD / WATCHLIST at their next refresh.

- **2026-12-11 (b)** — **Consistency cleanup after the 2026-11-10/11 valuation rebuild. No analytical
  rule changed.** (1) Workflow overview: Step 6 reads "one fair value, others cross-checks"; Step 9
  lists the six verdicts. (2) `intrinsic-value.md` opening paragraph, the summary spec §7 and
  `industry-playbooks.md` §F.5 no longer ask for triangulation or method weighting.
  (3) `report-template.md` verdict box: fair value (lower of Base and weighted) instead of a range,
  margin of safety on fair value, conviction /10, PROVISIONAL / NO VERDICT tags; Markdown-section →
  dashboard-tab map renumbered to the actual sections. (4) `disruption-scenarios.md` rate reference
  points to the currency table. (5) Step 10 dashboard path corrected to `web-report/references/`.
  (6) `web-report`: phantom skill references removed, delivery made environment-neutral, six-verdict
  badge mapping, data-status box in the checklist. (7) `residual_income.py` documented as not yet
  gated (manual gate in `data-inputs.md` §5); `validation_inputs-template.json` and the external
  command center documented in the README.

- **2026-12-11** — **Earnings-quality gate defined** (Step 3.5 Gate Condition; Step 7). "Material" now
  means a class score ≤2; the gate fires on three or more such classes or a composite below 24/40;
  missing evidence scores 3 ("unverified") and cannot fire the gate; consequences fixed at +10 points of
  margin of safety and conviction ≤ 6, not stacking with QUALIFIED. Replaces the undefined "material",
  "add 10–15pp" and "typically max 6/10". Derivation: the 11-case compounder backtest
  (`intrinsic-value` ADDENDUM 2026-12-10, entries (l) and (q)) found scorers reading "material" as ≤3 in
  some cases and ≤2 in others; ≤3 would fire the gate on a 34/40 "exceptional" company. No valuation rule
  changed; entry zones and conviction move at each name's next refresh. Merged from
  `process-lessons-ADDENDUM_2026-12-11.md` (audit of the command center there). *(Remote commit
  c339dea, PR #1. Its follow-through to `intrinsic-value.md` "Margin of Safety Calculation",
  `data-inputs.md` §1 and `checks-index.md` §1 was made in 2026-12-11 (d).)*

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

---

## `references/process-lessons.md (formerly "Update Log")`

| Date | Lesson Added | Trigger |
|------|--------------|---------|
| 2026-11-10 | **Valuation method rebuilt** — operating pre-interest owner earnings, growth charged for reinvestment, mid-cycle base for cyclicals, one headline fair value, anchored moat scorecard (`intrinsic-value.md` change log) | Repo review: the DCF deducted interest and then net debt again, let growth cost nothing, carried three owner-earnings definitions, and left the headline figure and method weights open to choice |
| 2026-11-10 | **Checks 26–27 and the data gate** — inputs file, `validate_inputs.py`, second pass; outcomes VERIFIED / QUALIFIED / UNRESOLVED — the analysis is always produced and labelled, never withheld | Repo review: owner earnings and the ten-year history had no check, the fetch budget forced aggregator data, and every gate was self-attested |
| 2026-05-18 | Share count reconciliation (BYD case) | User caught wrong market cap on BYD deep dive |
| 2026-08-31 | Deliverable omission (Class 6) + Step 10.5 Deliverable Gate | User caught 4 consecutive rounds missing the bilingual summary and Stage 6 |
| 2026-08-31 | Trigger specification (Class 7) | June "OCF rebound = BUY" trigger fired against a valuation that did not support BUY |
| 2026-05-23 | Interpretive error framework (8 distortion classes) | User identified gap: one-time items, dilution, investment portfolios not systematically addressed |
| 2026-07-27 | Check 12 — price vintage + ex-dividend leg | China Taiping: price 6.5 weeks stale AND cum-dividend; the HK$1.23 ex-div step alone moved MoS 15.0% → 20.0% |
| 2026-07-27 | Check 13 — record-keeping assertion (header == data == table) | Command-centre header read 46 against 49 live entries; cross-file equality passed and caught nothing, because both checked artifacts agreed with each other |
| 2026-07-27 | Check 2 extended — senior-instrument subtraction (amendment #13) | China Taiping: perpetual distribution omitted from Anchor 2 numerator overstated share count 3.83%; EVPS overstated 7.6% |
| 2026-07-27 (b) | Check 2 extended again — classification gate + resolution statement | #13 sweep: HDB and IBN both carry AT1 and neither produced the trap (liability-classified); PICC Group's +0.47% gap proved indistinguishable from EPS rounding at ±0.48% resolution |
| 2026-07-27 (b) | Check 14 — is the book-value denominator real? | The #13 sweep found three weak P/B denominators, none weak for the reason #13 predicted: derived-not-read, GAAP-basis unnamed, single-sourced |
| 2026-07-27 (b) | **Run a new rule's validation as a retrospective sweep, not as a wait** | #13 was adopted with "validates on the next issuer carrying perpetual capital". Sweeping the existing book instead surfaced two defects in the rule within hours, and a larger unrelated error (ICICI, 12.7%) on the way |
| 2026-08-11 | **Error Class 12 — balance-sheet value omitted because it never touches operating profit** | TME v1 valued cash + operating business by DCF/EPV/peer and omitted the entire investment portfolio: RMB22.8bn / US$3.3bn, **~23% of market cap**, at zero across all three methods simultaneously. Nothing in the model complained — an omitted asset is silent where a wrong share count fails Anchor 1 loudly |
| 2026-08-11 | **Check 15 — full balance-sheet sweep (Step 2.5 extension to the numerator)** | Step 2.5 reconciled the share count (denominator) and had no counterpart for the numerator. Assets **and liabilities** both: the sweep that added US$3.3bn of portfolio also surfaced an unrecognised RMB1,725mn withholding liability missed in v1 and v2 |
| 2026-08-11 | **Check 16 — where does the cash actually sit?** | TME FY25 cash splits offshore RMB13,609mn (36%, distributable now) vs onshore RMB24,434mn (64%, 10% withholding to repatriate). The Q2 US$400mn buyback ran off the offshore pocket, so continuation capacity is a function of that balance, not the headline. Disclosed in the VIE condensed consolidating schedule |
| 2026-08-11 | **Check 17 — read the same note across successive annual reports** | **Highest-yield technique of the cycle and nearly free.** TME Note 18(a) across seven 20-Fs: FY2018-19 "solely Spotify" → FY2020 adds WMG 0.78% at IPO → FY2025 adds UMG 2%. A black box one filing left shut, opened by three in sequence — and the same series proved the marks are honest (FVOCI fell 68% in 2022 as SPOT fell 66%) |
| 2026-08-11 | **A guessed discount is not a conservative substitute for reading the filing** | TME v2 caught the v1 omission but, still working from quarterlies, invented "opaque Tencent-affiliated private holdings" and applied a 20% haircut. All four grounds were false — the holdings are Spotify/UMG/WMG, exchange-listed, liquid, held 100% offshore. The guess carried the same weight as research and happened to be wrong in the favourable direction, which is simply the other way to be wrong |
| 2026-08-11 | **Quarterly filings cannot support a deep dive — they have no notes** | TME v1 and v2 were both built on quarterly releases. One 20-F read in v3 closed **twelve** open items at once: portfolio composition, entity-level cash, withholding, share-class structure, VIE quantification, book value (P/B 1.27×, never computed before), three-year audited trajectory, goodwill baseline. A deep-dive label now requires ≥1 annual report in the source trail |
| 2026-08-11 | **Pattern — acquisition closed mid-quarter, growth still looks weak** | IFRS 3 consolidates **prospectively**, so the base is never inflated and the contribution is purely additive. Build the bridge in absolute currency and count days consolidated: TME Q2 FY26 had 44 of 91 days (48%), and social entertainment (−RMB260mn) ate more than half of Ximalaya's +RMB407mn. Pre-commit the first full quarter as the validation quarter |
| 2026-08-12 | **The source-tier ladder — a conclusion may not outrank its source; Tier 3 (wire flash) cannot move any verdict field** | Tencent Q2 FY26. A refresh built on earnings-flash aggregates cut conviction 8.5→7.5, FV HK$700→650 and cap 10%→8%. The issuer's own release, read four hours later, re-rated in the **opposite** direction on two of three drivers (→8.0 / HK$670 / 9%) and corrected three factual errors. Flashes are not inaccurate — they are incomplete along exactly the dimensions that decide meaning: **segment YoY bases, the operating/non-operating split, and footnote scope definitions.** New terminal state **PENDING-PRIMARY**: refresh the price, log the headline, move nothing else. **The uncomfortable part is that every existing gate passed** — a correctly executed analysis of an insufficient source produces a confident wrong answer with no error signal anywhere |
| 2026-08-12 | **Error Class 13 — non-operating swing misread as operating deterioration (the Class 6 mirror)** | Tencent 2Q2026 attributable profit +0.7% versus operating profit **+11.9%** with margin stable at 33%; the entire gap was a **RMB14.5bn** swing in share of associates (−9,993 vs +4,473). It was attributed to "real operating deleverage from AI opex" — plausible, internally consistent, and wrong, since the AI spend sits *inside* the operating profit that grew 11.9%. Step 3.5 asks only whether earnings are **overstated**; it has no symmetric prompt for understatement, so a depressed print passes untouched |
| 2026-08-12 | **Check 19 — operating/non-operating decomposition before interpreting any profit surprise** | Supplies the missing symmetry. Walk the bridge from operating profit to attributable profit, label every line O or N, and state "of the RMB X shortfall, RMB Y is operating and RMB Z is not" **before** writing any sentence about the business. Runs on surprises in **either** direction, at a ~5% threshold |
| 2026-08-12 | **Error Class 14 — signal inferred from an absence, without a base rate** | Tencent 2Q2026 "did not declare interim dividend" was read as capital being diverted from shareholders to AI. **Tencent has never paid an interim dividend** — one annual dividend each March; the flash reported a structural constant as an event. The inference also ran **backwards**: buybacks that quarter were **HKD16.9bn, +122% QoQ**, so distribution had increased sharply. Absence is indistinguishable from constancy without a base rate |
| 2026-08-12 | **Check 18 — base-rate test on any absence, plus mandatory pairing with the presence side** | For any "management did not do X": did X occur in ≥2 of the prior 4 **comparable** periods? If no, the absence is a constant — delete the sentence rather than soften it. If yes, pair it with the presence-side evidence on the same underlying question. "No dividend" and "buyback doubled" answer the same question and only the pair answers it. Note *comparable*: Tencent's every interim quarter shows no dividend, so a Q2-vs-Q1 comparison manufactures a signal out of a calendar |
| 2026-08-12 | **Supersede in place when a Tier 3 re-rate is later contradicted** | Where a verdict moved on flash data and the primary release reverses it, the record must carry **one dated entry with the correction inside it**, not two dated entries contradicting each other. A same-session correction is the verification step working, not an embarrassment — the failure mode to avoid is the correction never happening because the deliverable already read as finished |
| 2026-10-09 | **Error Class 15 — stale quote accepted as the live price; Check 20 — live-price verification gate (P1–P5)** | GWM 2333.HK refresh used HK$8.64 from a cached Investing.com page (header 'Closed·10/07', FAQ 'As of Jul 12', 52-wk low HK$8.23) against a true 7-Oct close of **HK$7.115** (+21%). The file already held HK$7.58 (11-Sep) and the company had bought back at ~HK$7.40 — two checks against data in hand would have rejected the quote. The conflict was noticed and flagged ▲ but not acted on. MoS 30%→42%, 'at the floor'→'15% below', reverse DCF −0.1%→−3.0%. **The ±20% band contained the truth and still did not help** — it protects the verdict, not statements of position against fixed levels. Caught by Mike, not by any gate |
| 2026-10-21 | **Error Class 16 — non-operating asset asserted, not computed; Check 21 — non-operating reconciliation (R1–R7); `scenario_dcf.py` gains a `treasury` block enforcing R1/R2/R4** | A TCOM #29 valuation run outside this project (2026-10-19) printed $44.74 vs the recorded $57.00 with the operating value unchanged ($25.24B → $25.20B). Its net cash RMB9.08B was cash-and-equivalents less debt — RMB59.3B of short-term investments and HTM deposits omitted. The comparison's Sep-23 figure RMB36.38B omitted the RMB32.0B short-term investments. Correct: RMB68.39B; the issuer's published RMB105.8B reproduces it. The run also carried two stakes figures (~$3.2B vs ~$1.70B), unflagged. Corrected FV ≈ $52–58. **The comparison repeated the error** — it trusted the single-line figure and blamed the older run for not deducting debt, which it had. Caught by Mike's challenge |
| 2026-10-23 | **Check 22 — verify a stake from the investee's own filings, and contain it (S1–S6); Check 21 R5 amended** | TME #53 carried Spotify at **~1.6%, back-solved as a residual** from the FVOCI total, while a circulating third-party report carried **4.155%** and a third source **2.5%**. Truth: **4,276,200 shares = 2.0775%**, named outright in two Schedule 13Gs filed **on Spotify** — a document class never consulted because the search had been framed around TME's own filings. **R5 (adopted 2026-10-21) already required stakes to be priced from a share count; it did not say where the count comes from, and the TME record predating it was never swept** — the file's own rule *validate new rules by sweeping backwards* was not applied to R5 |
| 2026-10-23 | **The containment test — a component cannot exceed the line that holds it** | The circulating 8,552,440 implied a **US$5.10bn** Spotify stake inside an FY25 FVOCI line of **US$3.75bn** — a negative remainder for UMG and WMG; it breaks above **US$438.59/share** and SPOT was far above that all year. **Falsifiable against TME's own audited balance sheet with one division.** The verified count reconciles to within US$15mn. Also retired a **vintage error of my own**: the UMG mark was carried at a mid-2026 US$36–43bn ▲ range against a Dec-2025 balance sheet, which manufactured a phantom "fourth unidentified asset" |
| 2026-10-23 | **A residual is not a measurement — being conservative does not make it safe** | The ~1.6% residual **understated** the stake by ~US$250mn (~US$0.15/ADS) while the third-party figure **overstated** it by US$2.18bn (~US$1.35/ADS). Both came from not reading a filing that names the number. Class 16 extends: a figure derived by **subtraction from a total** is asserted, not computed, even when the total is audited and the arithmetic is right |
| 2026-10-23 | **Cheat-sheet entry — share-basis contamination of the numerator** | 8,552,440 = exactly 2.0000× the true 4,276,200: TME's own 1 ADS = 2 ordinary ratio applied to an investee field. The BYD error moved from denominator to numerator; the cheat sheet previously held only denominator traps |
| 2026-11-09 | **Class 3 seasonal sub-case; Check 23 — matched windows (W1–W5)** | Anker #73: "cash conversion broken down" built on FY25 (0.19) vs a 9M stub (0.16); TTM OCF guessed at ~0 when ¥1,724m was computable; inventory "+68% YTD" was +36.5% Sep-on-Sep. Mirror failure in an external harness (TTM only) hid the 2026 YTD 0.17. Caught by Mike's external cross-check |
| 2026-11-09 (d) | **Class 6 case — a gain year read as a no-gain year** | Shenzhen International #43: the June initiation read FY25 (HK$2,249m) as ex-land when it contained ~HK$2,933m of land-preparation gains, and normalized a HK$1.3–1.6bn recurring base that does not exist (ex-land: −81.6 / −683.6 / −220.6 HK$m). WATCHLIST FV ~7.5 → PASS FV 3.75. Led to Check 24 (adopted 2026-11-10) |
| 2026-11-09 (e) | **Check 23 W5 extended to segment profit; dated-FX rule (Class 2)** | #43 v1, caught by a user-supplied benchmark: toll segment annualised H1 × 2 = 951 vs FY25 565 (recurring base 451 → 65); RMB/HKD assumed 1.10 vs CFETS 1.1667. Remaining v1 lessons adopted 2026-11-10 (next row), except the SOTP-only headline for holdcos, still a proposal in the addendum |
| 2026-11-10 | **Check 24 — event-to-P&L tie (E1–E6); Check 22 S7 — total-holding table + stake freshness; Check 25 — zero-carry test for associates** | Adopted from the 2026-11-09 addendum after the Shenzhen International #43 benchmark: June read a land-gain year as a no-gain year; v1 read a stake from the float table (654.78m vs 730.71m); a competing report capitalised a finite land bank as a perpetuity, used a stake six months stale (28.09% vs 12.37%) and normalized a drag from a zero-carried associate |

### 2026-09-23 — TCOM #29 Q2 FY26 earnings reaction: two corrections to the 2026-06-03 initiation
| Error | Class | Root cause | Gate | Impact | Fix |
|---|---|---|---|---|---|
| June model used USD/RMB 7.12 (30-Sep-2025 Fed rate), stale on 3-Jun-2026 (actual ≈6.8) | Mechanical — currency/scale (Class 2) | FX carried forward from the most recent *fetched* exhibit rather than re-quoted at analysis date | Step 2.5 currency self-consistency | June FV understated ~$1–3; no verdict change | Re-quote FX at analysis date; state the rate's own date beside it |
| June prose: "Q1 FY26 reported May 18, roughly in-line" — Q1 actually printed 24-Jun-2026 (+17%, EPS miss, Q2 guided 3–8%, −18% intraday) | Sourcing — Tier-3 calendar listing written as a reported result | Event date not checked for staleness/existence; ▲ flag present but prose asserted the fact | RF-4 (event dates) + source-tier ladder | No valuation impact; misstated the information set | An earnings result may only be cited from the issuer release or a filing; calendar/preview pages = expectation, never outcome |
**Positive control exercised:** re-derived FV rose on bad news ($58→$63 raw). Treated as a flag, bridged step-by-step: FX +2.85, buyback +2.70, business −7.20, method +4.01. Adopted $57 with EPV retained at 15%; constant-FX/method business FV ≈$53.5 disclosed. Rule reinforced: *a methodology change must not be first applied on the same print as a business deterioration without a like-for-like number beside it.*

---

## `references/intrinsic-value.md`

- **2026-12-12** — **CHF added to the rate table at the 8% floor, max terminal growth 1.0%** (same treatment
  as JPY/SGD/TWD; the house formula is below the floor for any Swiss 10-year yield under 3.2%). Needed so the
  S1 backtest case NESN-2017 can run (`scenario_dcf.py` stops on a currency not in the table; the compounder
  check takes its ROIC hurdle from the table base). Agreed by Mike. Backtest use only: coverage stays US and HK.
  **GBP added the same day: 10.5%, max terminal growth 3.5%** (house formula 10% + (UK 10-year 5.51% on 8 Oct
  2026, Trading Economics, ▲ nearest printed day − US 5.24%) = 10.3%, rounded to 10.5%; tg cap = r − 7). Needed for
  DGE-2021. **EUR added the same day: 8.0%, max terminal growth 1.0%** (house formula 10% + (German 10-year
  Bund 3.45% on 6 Oct 2026 and 3.46% on 12 Oct, Trading Economics, ▲ nearest printed days − US 5.24%) = 8.2%,
  rounded to 8.0%; tg cap = r − 7). Needed for ULVR-2019, ASML-2016 and RMS-2015. Agreed by Mike. Backtest use
  only: coverage stays US and HK. Each backtest case applies the formula to the yields at its own as-of date.

- **2026-11-11 (b)** — **`meta.cyclical` required for every name** (validator check D7.cyclical: not
  stated is a GAP; true is a FLAG that the mid-cycle base applies). The rate build's cyclical flag is
  checked against it on every validated run, not only under `latest_margin`.

- **2026-11-11** — **Structural-margin exception to the three-year margin rule (Method 1 Step 1,
  rule 6).** `"method": "latest_margin"` uses the latest full year's actual margin only with a
  filed, quantified cause that shows in the last two reported periods and explains at least half the
  gap; both bases print through to fair value; not available to cyclicals (`meta.cyclical`, enforced).
  Enforced by `validate_inputs.py` D7.structural and
  `scenario_dcf.py` `alternative_basis`. Derivation: the Zoom pilot (2026-11-10), where the
  three-year average valued a 23% margin business on 13.6% after stock compensation fell ~$300m.

- **2026-11-10** — **Method 1 rebuilt on operating owner earnings; growth charged for reinvestment;
  one headline fair value.** (1) Owner earnings start from operating profit after normal tax, not
  net income — the old base deducted interest and then deducted net debt again (and capitalised
  interest income, then added the cash). (2) Stock compensation is never added back; the three
  conflicting definitions are one. (3) Step 2b: each year reinvests g ÷ RONIC, the terminal year
  tg ÷ terminal RONIC (r / r+2 / r+4 by moat class). (4) Mid-cycle base for cyclicals. (5) Scenarios
  may shift the level of owner earnings. (6) "Triangulation" with free weights is replaced by a
  primary method per business type with cross-checks; fair value for non-financials is the lower of
  Base and probability-weighted. (7) Stale constants removed (EPV 8–12%, DDM 8–10%, a 2024 bond
  yield). `scripts/scenario_dcf.py` implements 1–6; `scripts/residual_income.py` added for
  financials. **Effect, script sample (USD, r 11%):** Base $427 on the old method; $329 at RONIC 30%
  / terminal 15%; $260 at RONIC 15% / terminal 11% — the same growth path. **Not validated by a
  retrospective sweep** of the coverage book; the terminal-RONIC spreads (0 / 2 / 4 points) are a
  house calibration to be tested at each refresh. Holding companies unchanged.

- **2026-10-13** — **Step 3b business-risk adjustment adopted; margin of safety unified at 25%.** The
  rate is now currency base + a one-directional addition (0 to +2) from operating-profit variability,
  moat, leverage and a cyclical flag; industry beta printed as a cross-check; stock beta reference
  only. Validated on a seven-name sweep in which a two-sided draft failed (6 of 7 rates lowered, 0
  raised). The margin-of-safety tiers collapse to 25% (40%+ turnaround/distressed) so risk is not
  charged twice. Effect: cyclicals and narrow-moat names get higher rates but a smaller required MoS;
  wide-moat steady names keep the base rate and need 25% instead of 20–25%. Each name moves at its next refresh.

- **2026-10-11 (c)** — **Method 1 Step 3 rewritten: currency-based discount-rate table adopted.** One
  hurdle (10% in USD) translated to other currencies by the 10-year government-yield differential,
  rounded to 0.5, floored at 8%; terminal growth capped at r − 7 points and at the local yield. The
  quality-based ladder (8–9% safe … 12–15% risky) is withdrawn. Financials unchanged. **Not validated
  by a retrospective sweep:** the per-name models are not on file, so fair values are not restated;
  each name moves at its next refresh with old-rate and table-rate values shown side by side, and
  entry zones do not rise on a rate change alone. Expected direction: RMB-earning non-financials move
  from 10% to 8% (fair values up); USD names unchanged; HKD-earning names 10% → 9%.

- **2026-07-27** — **Amendment #14: a Method 6 holding-company discount now requires a named
  enforcing mechanism.** **BINDING on adoption** — the rule is a *restraint*, not a number: it demands
  that an assumption be stated rather than imposing a valuation input, so adopting it can only surface
  an assumption, never manufacture one. Derived from the **China Taiping (0966.HK) vs PICC Group
  (1339.HK)** contrast: both are holding companies over regulated insurance subsidiaries, but PICC
  Group's 22% discount is *enforced* by a separately listed subsidiary (PICC P&C, 2328.HK) plus an A/H
  pair — observable stub — while CTIH has no listed subsidiary, no A-share twin, and minority leakage
  already removed via attributable figures. **No discount applied to CTIH.** Materiality: a reflexive
  15% would have cut base FV HK$24.51 → ~HK$20.83, **to roughly spot**, turning a 15%-MoS WATCHLIST
  into a false PASS on a manufactured number. General form: **structural resemblance is not a
  mechanism.** The mechanism table (1–3) is **explicitly non-exhaustive** and is the part still open —
  a fourth candidate (controlling shareholder with a demonstrated history of value transfer) is a
  *governance* discount with different sizing logic and should be argued separately rather than folded
  in. Companion rule added in the same commit: **decompose bundled discounts** — a single "SOE /
  holdco / leverage" range is three claims wearing one number. Retrospective scope: PICC Group (#49)
  **passes** as written; **Shenzhen International (#43)** carries a bundled 30–40% discount ▲ on a name
  where the SOTP *is* the valuation, and is flagged for re-examination.

- **2026-07-26 (d)** — **#11 VALIDATED on ICICI Bank (IBN) → promoted to #11-R, binding.** Threshold
  rewritten from "(r − g) < 3pp" to **g ≥ r**; where g ≥ r the method is **void**, not demoted. IBN
  returned a negative justified P/B (−1.62×). Perverse property identified: the method breaks down
  precisely on high-ROE, low-payout compounders. §F.5 method table corrected in the same commit —
  P/B demoted from primary anchor to conditional; residual income with explicit fade promoted in its
  place. Materiality: ~33% FV cut on HDB, ~17% on IBN.
- **2026-07-26 (c)** — **Amendment #11: Mandatory Fade Disclosure (financials) added.** ⚠ **UNVALIDATED —
  single-case derivation from HDFC Bank (HDB) Q1 FY27 refresh.** Requires the fade-sensitivity ladder
  to be printed for any financial valued on justified P/B or residual income, and demotes justified
  P/B to corroborative where **(r − g) < 3pp**. Derivation: HDB base fair value swung **₹542 → ₹1,051
  (94%)** on the fade assumption alone, from an identical ROE and discount rate; roughly two-thirds of
  the gap to sell-side consensus was attributable to that one choice. Note that for a bank the
  narrow-spread condition is the **normal** case, since sustainable g = ROE × (1 − payout).
  **Scheduled validation: ICICI Bank (IBN)** — non-merged balance sheet in the same market and
  sector. Do not extend beyond financials until validated. Companion to `industry-playbooks.md` §F.5
  (P/B and EPV are not independent — count as one method).
- **2026-07-26 (b)** — Method 6 (SOTP) duplicate-exposure test and the parent/subsidiary
  single-exposure rule for concentration caps added (amendments #6 and #8, PICC session).

> **Commit-letter convention (set 2026-07-26 (d)).** Suffix letters are **session-level, not
> per-file**: (a) file created · (b) PICC session · (c) HDB session · (d) IBN validation session.
> A given letter therefore means the same commit in every knowledge file, so cross-file references
> resolve. Corrected here on 2026-07-26 (d), where the IBN commit had been labelled (c) in this file
> and (d) in `industry-playbooks.md` while a cross-reference in the same file pointed to (d).

---

## `references/industry-playbooks.md`

- **2026-10-11** — **Housekeeping, no rule change.** §F.5 fade note updated from the superseded
  "UNVALIDATED / (r − g) < 3pp" wording to the binding #11-R condition; the "usually triangulate
  on" sentence aligned with the corrected method table; §F.3/§F.4 dangling references resolved (the
  content lives in §Insurance "Additional Metrics").

- **2026-07-27** — **Amendment #15: §F.8 outcome set extended to UNRUNNABLE.** **BINDING on adoption**
  — the amendment adds a third bucket to an outcome set, and a category meaning *"we do not know"*
  cannot produce a worse answer than forcing the case into PASSED or FAILED. Derivation: Taiping
  Insurance (the P&C arm of China Taiping, 0966.HK) discloses only a **headline combined ratio
  (98.8%, −1.3pt)** with no expense/loss split, so the improvement is real but undiagnosable — it could
  be underwriting discipline, expense leverage or reserve release, three findings with three different
  persistence profiles. Recorded as **unrunnable, not failed**; improvement **excluded from fair
  value**; the disclosure gap logged as a governance datapoint. Contrast **PICC P&C (#48)**, where the
  same test **ran and failed** — materially different information that must not be conflated.
  Companion to Amendment #12 (`earnings-quality-and-distortions.md`): both hold that **the issuer's
  disclosure perimeter constrains the analysis**, and that saying so explicitly beats manufacturing a
  number to fill the gap.

- **2026-07-27** — **#11-R: third live case, and the first PASS. No rule change.** China Taiping
  (0966.HK) **cleared** the gate — g = ROE 11.5% × (1 − 0.70 payout) = **8.05%** against r = 11.0%,
  **(r − g) = +2.95pp** — where HDB and IBN both failed it. It passed **precisely because ROE is low
  and payout is high**, which is the perverse property #11-R was written to capture, now **observed
  from the passing side** rather than inferred from two failures. The rule has therefore been tested
  on both sides of the threshold and **stands as written**. Second observation, logged for future
  calibration: where **ROE ≈ r**, the mandatory fade ladder is unusually **fade-*insensitive***. CTIH's
  full ladder spanned 282% (HK$16.79–64.17), but the *defensible* rungs clustered tightly at
  **HK$25–33**, against HDB's ₹542–1,051 (94%) swing across the same rungs. Reading: **the ladder's
  informativeness scales with (ROE − r)** — printing it remains mandatory in all cases, but where
  ROE ≈ r it is *confirming* the answer rather than *choosing* it, and the analyst should say so
  rather than presenting the wide headline spread as though it were live uncertainty.

- **2026-07-26 (d)** — **Amendment #11 validated on ICICI Bank (IBN) and promoted to binding as
  #11-R.** The scheduled validation ran the same day and **confirmed the rule while proving the
  original threshold too weak.** IBN — non-merged, CASA 39%, ROE 16.0%, payout 15.5% — produced a
  **negative** justified P/B (g 13.53% ≥ r 12%), not merely a fragile one. The problem is **general
  to financials**, not specific to post-merger franchises; HDB was the milder case.

  | Change | Detail |
  |---|---|
  | **#11-R** | Binding condition rewritten from "(r − g) < 3pp" to **g ≥ r, i.e. ROE × (1 − payout) ≥ r**. Where g ≥ r the method is **VOID**, not demoted. Primary-weight ban where ROE × (1 − payout) ≥ r − 1pp. No-fade rung must be **stated as undefined** rather than omitted |
  | **#11-R(b)** | **§F.5 method table corrected** — "P/B calibrated to sustainable ROE" demoted from **Primary anchor** to **Conditional** for both insurance and banking; **residual income with explicit moat-calibrated fade** inserted as the primary anchor. This inconsistency was *created* by #11 on the same day and is fixed in the same commit |
  | **#9-R** | B-1 positive case given **two branches**. The original construction assumed a miss and was undefined on IBN, which beat. **Miss branch:** did management decline a release that would have converted it? **Beat branch:** was the beat earned or manufactured — test PAT growth against pre-provision/core operating profit growth, buffer intact. Miss branch is probative; beat branch confirmatory |

  **Why the perverse property matters:** higher ROE and lower payout are the two defining features of
  a great compounder, and **both push g up toward and past r.** Justified P/B is most reliable on
  mediocre, high-payout banks and breaks down entirely on the franchises a value investor most wants
  to own. Visible from the algebra before either deep dive — it was not run.

  **Materiality:** #11 cut base fair value **~33% on HDB and ~17% on IBN**, with negligible FX
  contribution. Not cosmetic.

  **Process note — RF-4 fired twice in one run, both times on my own arithmetic:** (i) 1bn shares =
  100 crore, not 10 → the A1 market-cap anchor first returned a 90% gap; (ii) 1 crore = 0.01bn, not
  0.1 → EPV first returned P/B 13.6×. **Both were caught by the gates and neither reached the
  report.** Absurd-output checking earned its place twice in a single session; the lesson is that
  crore/billion conversion is the highest-frequency unit trap in Indian filings and should be done
  once, explicitly, at the top of the working file.

  **Confirmation-bias control used:** the #11 hypothesis was **pre-registered in the report before
  IBN data was fetched**. The confirming input (payout 15.5%) is a reported fact rather than a
  modelling choice. Recommend adopting pre-registration as standard practice whenever a run's stated
  purpose is to validate a prior amendment.

- **2026-07-26 (c)** — **Validated against a third live deep dive** (HDFC Bank, HDB — Q1 FY27 thesis
  refresh). Amendments **#9–12** applied, continuing the #1–8 series from 2026-07-26 (b). The refresh
  downgraded HDB from BUY 8/10 to HOLD 6/10 and cut base FV from $31.23 to $21.00; three of the four
  amendments are direct outputs of root-causing that error.

  | # | Amendment | File |
  |---|---|---|
  | 9 | **§F.7 B-1 given a positive-case diagnostic** — mirrors amendment #3 (I-1). A bank that leaves a discretionary buffer unreleased through a consensus miss has demonstrated reporting integrity; the diagnostic is the **ratio of the miss to the buffer**. On HDB, 3.0% of an unreleased ~₹9,000cr buffer would have turned a ₹272cr miss into a beat. Set the verdict floor at HOLD rather than AVOID | this file |
  | 10 | **§F.2 post-merger funding-mix rule** — decompose margin compression into asset-side (CD ratio, transitional) and liability-side (CASA mix, **structural**). **Never assume a merged bank recovers to the acquirer's pre-merger NIM.** Track CASA as the deciding series | this file |
  | 11 | **Mandatory fade disclosure** — print the fade-sensitivity ladder; demote justified P/B to corroborative where **(r − g) < 3pp**. ⚠ **UNVALIDATED** — single-case derivation | `intrinsic-value.md`, §F.5 note here |
  | 12 | **Transition-break rule extended to corporate transactions** — merger/demerger/disposal breaks a series like an accounting standard does, and **the issuer's own "not comparable" statement is binding on the analysis** | `earnings-quality-and-distortions.md` |

  **What performed as designed:** the B-1 harvesting check returned a clean negative on first use and
  the positive-case extension then produced the decision-relevant finding — the same two-step that
  I-1 produced on PICC P&C. The Step 2.5 four-anchor gate passed cleanly (single share class, ADR
  1:3), and the A1-reverse test from amendment #5 correctly landed on the ADR as the listing under
  analysis.

  **What did not, and is now flagged:** amendment **#11 is provisional.** It was derived from one
  name and would retroactively demote the primary valuation method for every financial in the book
  (CMB, ICICI, Berkshire, PICC ×2, Waterdrop). **Scheduled validation: ICICI Bank (IBN)** — same
  market and sector but a *non*-merged balance sheet, which isolates whether the fade problem is
  general to financials or specific to post-merger franchises. Do not extend #11 beyond financials
  until that run completes.

  **File-hygiene defect logged:** the 2026-07-26 (b) entries reference **§F.3** and **§F.4**, but no
  such headers exist — the file runs §F.2 → §F.5 and that content sits inside §F.2. Amendment #10 was
  placed in §F.2 accordingly. Either create the headers or correct the dangling references on next
  touch; do not add more of them.

- **2026-07-26 (b)** — **Validated against two live deep dives** (PICC P&C 2328.HK; PICC Group
  1339.HK). Eight amendments applied across four files:

  | # | Amendment | File |
  |---|---|---|
  | 1 | Float cost promoted from prose to a **mandatory metrics table** in §Insurance "Additional Metrics" (then labelled §F.3) | this file |
  | 2 | **Book-value quality caveat** added to §F.2 — BVPS is itself mark-to-market for equity-heavy insurers, so P/B struck at a market high re-imports the cyclicality that normalizing the numerator removed | this file |
  | 3 | §F.7 **I-1 given a positive-case diagnostic** — a *rising* reserve ratio is strengthening and acts as a credibility multiplier on every other underwriting number, not merely the absence of harvesting | this file |
  | 4 | §F.5 notes that **P/B and EPV are not independent** (they converge as normalized ROE → r); count them as one method in the probability weighting | this file |
  | 5 | **Step 2.5 Anchor 1 must run in reverse** (market cap ÷ share count → implied price, matched to the listing under analysis) — catches dual-listing *price-basis* errors that the forward test passes | `SKILL.md`, `data-sources.md` |
  | 6 | **Duplicate-exposure test** added to SOTP Method 6 — above ~80% stake concentration, holdco-vs-subsidiary replaces holdco-vs-NAV as the deciding comparison | `intrinsic-value.md` |
  | 7 | §Insurance "Additional Metrics" (then labelled §F.3) requires **PV of loss-making (onerous) new contracts** and channel mix for life — NBV growth alone actively misled (sector's fastest NBV belonged to its worst new business) | this file |
  | 8 | **Parent + listed subsidiary = one exposure** for concentration caps; combined cap is the subsidiary's, never the sum | `intrinsic-value.md`, `SKILL.md` |

  Two open questions **resolved**: the pre-2023 insurance series is unusable (comparable window is
  four years, not ten — a ten-year table is impossible for any HK/mainland insurer), and
  comprehensive solvency is always > core.

  What performed as designed and needed no change: the §F.2 metric substitutions, the §F.8 signature
  test (which returned a clean, decision-relevant negative on its first use), the I-3 transition
  break, and the §F.9 data-source routing.

- **2026-07-26 (a)** — File created. Resolves the dangling `references/industry-playbooks.md` reference in
  SKILL.md Step 5. §F Financials written, covering insurance and banking, adapted from an external
  insurance sector draft. Changes from that source: scope widened from insurance-only to all
  financials (the existing book holds two banks that hit the identical misfires); proposed earnings
  quality Classes 9–11 renumbered to I-1/I-2/I-3 to avoid collision with the `process-lessons.md`
  error-class series, and made binary gating flags rather than scored dimensions so the /40 composite
  stays comparable across the book; screener Q5/Q6 substitutions added (the source asserted the
  screener applied unchanged, which contradicted its own deletion of cash-conversion logic); banking
  metrics and class B-1 added; data-source block added; the IFRS 17 rule generalized into
  `earnings-quality-and-distortions.md` with I-3 retained as the sector instance; the underlying
  directional thesis and its candidate shortlist deliberately excluded from Project Knowledge.

- **Pre-2026-07** — Original ten-sector playbook (Insurance, Banking, Consumer Brands & Retail, Media
  & Publishing, Energy & Utilities, Railways, Technology, Industries to Avoid, HK/China notes).
  Retained in full; the §F financials block was added alongside it, not in place of it.

---

## `references/earnings-quality-and-distortions.md`

- **2026-12-11** — **Gate condition defined.** Material = class score ≤2; the gate fires on three or more
  such classes or a composite below 24/40; missing evidence scores 3 ("unverified") and cannot fire the
  gate; consequences fixed at +10 points of margin of safety and conviction ≤ 6 (larger-applies with
  QUALIFIED). Same change as SKILL.md 2026-12-11; merged from `process-lessons-ADDENDUM_2026-12-11.md`.

- **2026-07-26 (c)** — **Amendment #12: transition-break rule extended to corporate transactions.** A
  material merger, demerger, spin-off or disposal breaks a time series exactly as an accounting
  transition does. **The binding test is the issuer's own statement** — where a company states that
  prior periods are not comparable, that statement governs the analysis and is not boilerplate to be
  noted and stepped past. Derivation: HDFC Bank's own deck states prior periods are not comparable
  after the 1-Jul-2023 HDFC Ltd merger, collapsing a 2026 analysis to a **three-year** comparable
  window (FY24–FY27); the pre-merger 16–18% ROE series belongs to a differently-funded institution,
  and anchoring a recovery thesis to it was the substantive error in the May-2026 analysis of that
  name. Parallels **I-3** in `industry-playbooks.md`, where HKFRS 17 collapsed the insurance window
  to four years. Both produce the same instruction: **state the truncated window explicitly rather
  than silently building a ten-row table.**

---

## `references/data-inputs.md`

- **2026-11-11 (b)** — **D7.cyclical: `meta.cyclical` required for every name.** Not stated (or not
  true/false) is a GAP under `average` and `margin`; under `latest_margin` it stays a CONFLICT in
  D7.structural and is not reported twice. True is a FLAG reminding that the base must be mid-cycle.
  Every validated run can now be checked against its rate build's cyclical flag.

- **2026-11-11** — **D7.structural and the `latest_margin` method.** The structural cause's figures
  are verdict-moving numbers (provenance, quote and second read required); the validation file
  carries `derived.owner_earnings_alternative` (the three-year-margin basis), which `scenario_dcf.py`
  values through to a second fair value. A cyclical (`meta.cyclical` true) cannot use it, and the flag
  must be stated; `scenario_dcf.py` stops when its rate build's `risk.cyclical` disagrees with the
  validated flag. Rule in `intrinsic-value.md` Method 1 Step 1.

- **2026-11-10 (b)** — **Three outcomes replace pass / stop.** Every failed check is a GAP or a
  CONFLICT; the result is VERIFIED, QUALIFIED or UNRESOLVED. The analysis is always produced: gaps
  qualify it (status box, PROVISIONAL, conviction ≤ 6, margin of safety +10), conflicts remove the
  verdict and show each reading. Decision by the user after the Great Wall pilot stopped on seven
  checks that were all "not yet read".

- **2026-11-10** — Created. Mechanises Anchors 1–4, P2–P5, Check 21 R1/R2/R6, Check 22 S5,
  Check 23 W1–W3 and the dated-fixing rule; adds provenance with quote matching (D1), unit checks
  (D2), statement articulation (D6), the owner-earnings tie (D7), history basis rules (D8) and the
  second pass. Resolves the Key Principle 3 / Check 21 R6 conflict in favour of the period-end count.

---

## `references/working-conventions.md`

- **2026-11-10** — Created, so the skill can run from the repository without the Claude Project's
  instructions. Content taken from the Stock Deep Analysis project instructions as of this date.
  Not included: the project's pilot Step 4.5 (management evidence ledger) and its flat-folder path
  mapping, which are project-specific.

