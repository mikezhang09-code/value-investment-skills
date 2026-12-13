# Checks Index — read at Stage 0 on every run

> One line per gate, check, red-flag pattern and error class, with **where its full text lives** and
> **what enforces it**. This is the only rules file read at Stage 0 besides `SKILL.md`,
> `working-conventions.md` and `data-inputs.md`. Open a check's full text when its trigger fires.
>
> Full text: Checks 1–27 → `references/checks.md` · error classes and their cases →
> `references/process-lessons.md` · P1–P5, Anchors 1–4, RF-1–RF-10 → `references/data-sources.md` ·
> D1–D11 → `references/data-inputs.md`. Any `process-lessons-ADDENDUM_*` file is read with this
> index; its items marked PROPOSED are not binding.

---

## 1. Gates that run at every scope

| Gate | What it does | Full text | Enforced by |
|---|---|---|---|
| **P1–P5** live price | timestamp from the quote · ≤1 trading day · 52-week range contains every price on file · >10% move needs a second source or event · two sources within ±2%. A failed source is rejected, never flagged and used | `data-sources.md` "Live Price Verification Gate" | `validate_inputs.py` D4 (P1 manual) |
| **Step 2.5** data gate | inputs file → validator → second read → VERIFIED / QUALIFIED / UNRESOLVED | `data-inputs.md` | D1–D11 |
| **Step 3.5** earnings quality | eight classes scored 1–5 (/40); material = a class ≤2; fires on three or more classes ≤2 or a composite below 24/40 → normalized figures, +10 points margin of safety, conviction ≤ 6 (larger-applies with QUALIFIED). Missing evidence scores 3 "unverified" and cannot fire it. Print "Gate: N classes ≤2, composite X/40 → fires / does not fire" | `SKILL.md` Step 3.5; `earnings-quality-and-distortions.md` | manual |
| **Step 6.5** plausibility | four tests: too good to be true · peer multiples · reverse DCF · consensus divergence | `intrinsic-value.md` "Output Plausibility Checks" | manual; reverse DCF in `scenario_dcf.py` |
| **Step 10.5** deliverables | manifest per scope on disk; canonical figures identical across artifacts; report template opened | `SKILL.md` Step 10.5 | manual |

## 2. Validator checks (D1–D11) — `data-inputs.md` §3

D1 provenance and quote match · D2 units and currency · D3 share count (Anchors 1–4, senior-instrument
gate, resolution) · D4 price P1–P5 · D5 net cash (Check 21 R1/R2/R6) · D6 statement articulation ·
D7 owner-earnings tie (+ D7.cyclical, D7.structural) · D8 history basis · D9 matched windows
(Check 23 W1–W3) · D10 FX dated fixing · D11 stake containment (Check 22 S5). D12 (compounder-track eligibility) never changes the data status or a verdict word; ELIGIBLE opens the S1 trial starter of 1–2% (SKILL.md Step 7; log in `s1-trial-log.md`). D13 stock-option cost: for fiscal years before options were expensed, owner earnings deduct the footnote's after-tax option cost; no stock-compensation add-back, ever.

## 3. Reconciliation anchors — `data-sources.md` "The Four Reconciliation Anchors"

| Anchor | Test | Catches |
|---|---|---|
| 1 Market cap | shares × price vs published, **and in reverse** (published cap ÷ shares = the quoted listing's price; mandatory for dual-listed) | wrong count; cap struck on the other listing's price (PICC Group) |
| 2 EPS back-check | (attributable profit − equity-classified senior distribution) ÷ basic EPS vs weighted average; classification gate first; state the resolution | perpetual/AT1 trap (China Taiping 3.83%) |
| 3 Per-share cross-check | BVPS, DPS, FCF/share × shares vs totals; ≤2% · 2–5% with a note · >5% conflict | per-share basis slips |
| 4 Share classes | all classes summed, each sourced | H-share float taken as total (BYD) |

## 4. Checks 1–27 — full text in `references/checks.md`

| # | Check | Run when | Typical step | Enforced by |
|---|---|---|---|---|
| 1 | Market-cap reconciliation (Anchor 1) | every per-share calculation | 2.5 | D3 |
| 2 | EPS back-check (Anchor 2) | every per-share calculation | 2.5 | D3 |
| 3 | Currency self-consistency | every analysis | 2.5 | D2, D10 |
| 4 | Normalized vs reported NI gap | every analysis; >25% gap is flagged in the executive summary | 3.5 | manual |
| 5 | Per-share vs aggregate growth | every multi-year analysis | 3.5 | manual |
| 6 | Operating vs investment income split | every analysis | 3.5 | manual |
| 7 | "Too good to be true" | mega-cap with MoS >40%; not by reflex on thinly covered names | 6.5 | manual |
| 8 | Reverse DCF | every valuation | 6.5 | `scenario_dcf.py` |
| 9 | Peer multiple cross-check | every valuation | 6.5 | manual |
| 10 | Single-input sensitivity | every valuation — which input moves the verdict | 6.5 | `scenario_dcf.py` grid |
| 11 | Convertible / hybrid scan | any convertible, convertible preferred or warrant, now or in the comparison window | 2.5 | manual |
| 12 | Price vintage and ex-dividend | every price | 2 | D4 (partly) |
| 13 | Record-keeping assertion | any figure stated in a header, title or summary line — assert it against the data | 10.5 | manual |
| 14 | Is the book-value denominator real? | any valuation resting on P/B | 6 | manual |
| 15 | Full balance-sheet sweep | every deep dive — the only defence against omission (Class 12) | 2.5 | manual |
| 16 | Where does the cash actually sit? | China-domiciled, VIE-structured or multi-jurisdiction cash | 2.5 | manual |
| 17 | Same note across successive annual reports | deep dive | 2 | manual |
| 18 | Base-rate test on any absence | any "management did not …" / "no X was declared" claim | 8 | manual |
| 19 | Operating / non-operating decomposition | profit surprise >~5%, or NI growth diverges from revenue growth >10pp | 3.5 | manual — `quarterly-profit-bridge.md` |
| 20 | Live-price gate P1–P5 | every live price, every scope | 2 | D4 |
| 21 | Non-operating asset reconciliation R1–R7 | any valuation adding net cash, investments or stakes | 2.5 | D5; `scenario_dcf.py` R1/R2/R4 |
| 22 | Stake from the investee's own filings S1–S7 | any listed stake that carries value | 2.5 | D11 (S5); rest manual |
| 23 | Matched windows W1–W5 | cash conversion, working-capital growth, any part-year segment figure; never H1 × 2 | 3.5 | D9 (W1–W3) |
| 24 | Event-to-P&L tie E1–E6 | gain-dependent issuers; any gain type >50% of attributable profit | 3.5 | manual |
| 25 | Zero-carry test for associates | before normalizing or deducting any associate or JV | 3.5 | manual |
| 26 | Statement articulation + owner-earnings tie A1–A6 | every valuation | 2.5 | D6, D7 |
| 27 | Provenance + second pass V1–V5 | every verdict-moving number | 2.5 | D1, D8 |

## 5. Red-flag patterns — `data-sources.md` "Red-Flag Patterns"

RF-1 pending M&A in the current SOTP · RF-2 unverified stakes or cross-holdings · RF-3 headline loss
vs cash performance · RF-4 mixed data vintage · RF-5 currency and listing-venue mismatches · RF-6
share-count confusion · RF-7 wrong share class as total · RF-8 stale cached quote accepted as live ·
RF-9 seasonal-window mismatch · RF-10 scale or per-share basis slip.

## 6. Error classes 1–16 — cases in `references/process-lessons.md`

| Family | Classes |
|---|---|
| Mechanical (wrong inputs) | 1 wrong share count · 2 currency / scale confusion · 3 mixed data vintage · 4 wrong share class as total · 5 reconciliation failure bypassed · 15 stale quote accepted as live · 16 non-operating asset asserted, not computed |
| Interpretive (right inputs, wrong meaning) | 6 one-time items treated as recurring · 7 aggregate growth mistaken for per-share · 8 investment income treated as operating · 9 acquired growth mistaken for organic · 10 off-balance-sheet obligations ignored · 11 convertible / hybrid conversion misread · 13 non-operating swing misread as operating deterioration · 14 signal inferred from an absence without a base rate |
| Omission (never gathered) | 12 balance-sheet value omitted because it never touches operating profit — stopped only by Check 15 |

## 7. Process behaviors — full text in `process-lessons.md` "Process Behaviors to Reinforce"

- **The source-tier ladder:** a conclusion may not outrank its source; wire-flash data never moves a
  verdict field (mark it PENDING-PRIMARY).
- **Quarterly filings cannot support a deep dive** — they have no notes.
- **Validate new rules by sweeping backwards**, not by waiting for the next case.

## 8. Checklists (moved here from `process-lessons.md`, 2026-12-11)

### Pre-Analysis
- [ ] **Check 20 — live price passed P1–P5 before entering any calculation; Data Trail row records the checks**
- [ ] **Declare the source tier before starting (annual / quarterly / wire flash) and state what it can and cannot support**
- [ ] State share count explicitly at top of analysis
- [ ] Document source for share count (annual report, EPS back-check, etc.)
- [ ] Identify share-class structure (single-class, dual-class, dual-listed, ADR)
- [ ] Inventory hybrid/convertible instruments (convertible bonds, convertible preferreds, warrants); note any conversion within the comparison window

### During Analysis
- [ ] Run all four reconciliation anchors before any per-share calculation
- [ ] Use reported per-share metrics (EPS, BV/share, DPS) as ground truth
- [ ] Document each major valuation input with source
- [ ] **Check 19 — split any profit surprise into operating vs non-operating before characterising the business**
- [ ] **Check 18 — base-rate any "management did not do X" claim before it carries weight**
- [ ] **Check 21 — net cash built from all treasury components and reconciled to the issuer's headline liquidity; every method's add-back read from that one figure**
- [ ] **Check 22 — every listed stake's share count read from the investee's own ownership filings, and contained within its balance-sheet line**
- [ ] **Check 23 — every cash-conversion, working-capital or part-year segment figure printed on matched windows (FY, YTD-vs-YTD, TTM); no H1 × 2**
- [ ] **FX for any valuation leg read from a dated official fixing (Class 2)**
- [ ] **Check 22 S7 — stake counts from the investee's total-holding table; every stake % re-verified against the latest announcements**
- [ ] **Check 24 — for gain-dependent issuers, every gain event tied to a year's segment profit and an ex-gain series printed before any recurring base; finite land banks valued as assets**
- [ ] **Check 25 — zero-carry test run before normalizing or deducting any associate**

### Post-Analysis
- [ ] Apply 4 plausibility checks before publishing
- [ ] **Run Step 10.5 Deliverable Gate — manifest built from scope table, every artifact verified on disk**
- [ ] **Bilingual summary produced (mandatory at every scope, derived from the finished report)**
- [ ] **Stage 6 command-center.md + command-center.html updated and cross-validated**
- [ ] Cross-check against analyst consensus — explain divergence
- [ ] Include reconciliation table in "Sources & Data Trail"
- [ ] **Confirm no verdict/conviction/FV/cap field moved on Tier 3 (wire-flash) data — else mark PENDING-PRIMARY**

### When Challenged
- [ ] First response: "Let me verify" (NOT defensive elaboration)
- [ ] Treat user-provided data as priority verification trigger
- [ ] When error confirmed: acknowledge → root-cause → rebuild → supersede prior
