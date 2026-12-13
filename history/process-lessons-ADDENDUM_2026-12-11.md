# process-lessons ADDENDUM 2026-12-11 — Earnings-quality gate: a fixed definition of "material"

> **Status: ADOPTED 2026-12-11 by Mike · MERGED 2026-12-11** into **SKILL.md Step 3.5 "Gate Condition"**,
> **SKILL.md Step 7** and **`earnings-quality-and-distortions.md`** ("Gate condition", "Score
> interpretation"), each with a 2026-12-11 change-log entry. Those files now govern; this file is kept as
> the record of the reasoning and the command-center audit.
>
> **No valuation rule changes.** Fair values are untouched. The gate decides the required margin of safety and
> the conviction cap, so it moves entry zones and can move BUY / ACCUMULATE / WATCHLIST / PASS.

---

## Why

The gate fires when "3+ distortion classes show material issues", but no file defines "material" in terms of the
1–5 class score. Analysts and the backtest's blind scorers used two readings — class score ≤3 (MSFT-2017, EL-2022,
INTC-2020) and ≤2 (NKE-2021) — so the same evidence could raise or not raise the required margin of safety.

The ≤3 reading contradicts the rubric's own bands. A company scoring 3, 3, 3, 5, 5, 5, 5, 5 = **34/40** is
"Exceptional — reported numbers trustworthy", yet under ≤3 it has three material classes and the gate fires. A 3 is
the middle of the scale ("minor normalization needed"), not a problem.

## The rule (EQ-G1 to EQ-G5)

| # | Rule |
|---|---|
| **EQ-G1 Material** | A class is **material when its score is ≤2**. A 3 is acceptable: normalize where needed, but it does not count toward the gate. |
| **EQ-G2 Fires when** | **Three or more classes score ≤2**, **or** the composite is **below 24/40** (the "Questionable" band and below), whichever comes first. The backstop catches a business that is mediocre everywhere without one glaring problem. |
| **EQ-G3 Missing evidence** | A class with no evidence in the source trail scores **3, marked "unverified"**, and is listed under Data gaps. It may not score above 3 without evidence and cannot fire the gate by itself. (The moat rubric's missing-evidence score of 2 does not carry over to earnings quality.) |
| **EQ-G4 Consequences** | When the gate fires: normalized figures throughout the valuation; flagged in the executive summary; required margin of safety **+10 points exactly** (25% → 35% for a going concern; 40% → 50% for turnarounds); conviction **≤6/10**. Replaces "10–15pp" and "typically 6". |
| **EQ-G5 No stacking** | With QUALIFIED data status (also +10 and ≤6), the larger applies, not the sum — as SKILL.md Step 7 already states ("the two do not stack beyond the larger"). Same principle as the management ledger's V4 ("with other caps, the lowest wins"). |

Unchanged: the eight classes and their /5 scoring; the /40 composite and its bands; the Stop Conditions (composite
<16 or a material Class 6 leakage → consider passing at any price; >50% MoS if proceeding); sector flags (two or
more cap conviction at 6 under §F.7).

**Reporting.** Every Earnings Quality section prints the eight class scores, marks any "unverified" class, and states
the gate in one line: *"Gate: N classes ≤2, composite X/40 → fires / does not fire."*

**Backtests.** Blind-scorer prompts use EQ-G1 to EQ-G3 from now on and no longer report the gate under two readings.

## Transition

Existing rows are **not restated now**. Each name moves to EQ-G1–G5 at its next refresh, printing the old and the new
entry zone side by side. Where the gate stops firing, the entry zone moves up to the 25% basis only through that
refresh, never by editing the row.

## Audit of the command center (75 rows, 2026-12-11)

Read from the notes in `command-center.md`. Class-level scores are not on file for every row; where they are not,
the refresh must re-score.

| Group | Rows | Effect at next refresh |
|---|---|---|
| **Gate fires under either reading** (composite <24, so EQ-G2 fires anyway) | #11 Alphabet (21–22/40), #12 Alibaba (22; classes 1, 3, 4 at 2/5), #59 Talen (21), #60 SHEIN (19), #74 Xiaomi (20) | None: +10 MoS and conviction ≤6 stay |
| **Newly fires via the composite backstop** | #41 Waterdrop (~22/40 ▲, two flags; entry ≤$1.40 ≈ 32% MoS on FV $2.05) | Entry falls to ≤$1.33 (35% MoS); conviction ≤6 (already 6) |
| **Fired with composite ≥24 — may stop firing** (depends on how many classes score ≤2) | #28 Zoom (27/40; classes 1, 3, 5 "material"), #43 Shenzhen International (25/40), #50 China Taiping (25/40; classes 1, 3, 7), #61 Becton Dickinson (26/40; classes 1, 2, 8 — Class 8 is 1/5) | If fewer than three classes are ≤2, the +10 lifts at refresh. BDX: entry ≤$98.15 → ≤$113.25 (the row's own 25% reference). China Taiping: 25% basis ≈ HK$18.38 vs HK$18.07 on file — the one row where the change could move the verdict toward ACCUMULATE; its sector flags (I-1, I-2, I-3) still cap conviction at 6 under §F.7. Zoom and Shenzhen International: conviction already ≤6; entry effect only |
| **Composite near the backstop** | #44 Chenguang (~25 ▲, "border") | None now; fires if a refresh scores it below 24 |
| **All other rows** | composite ≥24 and gate not fired, or no EQ score on file | None |

---

## Change log

- **2026-12-11** — Adopted by Mike after the 11-case compounder backtest exposed two readings of "material" among the
  blind scorers (intrinsic-value ADDENDUM 2026-12-10, change-log entries (l) and (q)).
- **2026-12-11 (b)** — Merged into SKILL.md (Step 3.5 Gate Condition, Step 7, change log) and
  `earnings-quality-and-distortions.md` (gate condition, scorecard line, change log). Project Knowledge updated; the
  `value-investment-skills` repository copy edited locally, not pushed.
