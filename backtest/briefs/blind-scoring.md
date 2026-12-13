# Brief 2 — Blind scoring (one thread per case)

**Open exactly three files and nothing else:**
1. `backtest/cases/<ID>/backtest_<ID>_data.json` — the evidence pack for this case
2. `references/moat-analysis.md` — section "Moat Scorecard" (the anchored /30 rubric)
3. `references/earnings-quality-and-distortions.md` — sections "Report Section Requirements" (the /40 scorecard) and
   the "Gate condition" paragraph

Do **not** open `outcomes.json`, any `outcome_*` or `results_*` file, any other case folder, the addenda, the CHANGELOG,
or the command center, and do not search the web. Use no knowledge of anything after the evidence file's `as_of` date.
If you recognise the company and know how it did later, say so in `hindsight_caveat` and score from the file anyway.

## Rules

- **Moat /30:** six dimensions, each 1–5 against the rubric's anchors. Score 2 or 4 only between two anchors, and say
  which. **No evidence for a dimension → 2**, listed as a data gap (not 3).
- **EQ /40:** eight classes, each 1–5. **No evidence for a class → 3, marked "unverified"**; it may not score above 3
  without evidence. A class is material at **≤2**. The gate **fires** when three or more classes score ≤2 or the
  composite is below 24/40.
- For each dimension and class give two scores: `score` (the file plus general knowledge dated on or before as-of) and
  `files_only_score` (the file alone), with `basis` and one paragraph of `evidence` citing the file.

## Output

`backtest/cases/<ID>/backtest_<ID>_scores.json`:

```json
{
  "evidence_cutoff": "<as_of>",
  "moat": {"pricing_power": {"score": 0, "files_only_score": 0, "basis": "files|files+knowledge", "evidence": ""},
           "customer_retention": {}, "market_share_stability": {}, "returns_vs_peers": {},
           "barriers_to_entry": {}, "moat_trend": {}},
  "moat_total": 0, "moat_total_files_only": 0, "moat_class": "wide|narrow|none",
  "eq": {"one_time_items": {"score": 0, "unverified": false, "evidence": ""}, "dilution": {}, "investment_income": {},
         "working_capital": {}, "sbc": {}, "related_parties": {}, "off_balance_sheet": {}, "acquisitions": {}},
  "eq_total": 0,
  "gate": "Gate: N classes ≤2, composite X/40 → fires / does not fire.",
  "data_gaps": [],
  "hindsight_caveat": ""
}
```

Moat class: ≥24 wide, 18–23 narrow, <18 none. Commit with the case ID in the message.
