# Upload list: backtest work of 2026-12-12 into Stock Deep Analysis Project Knowledge
# 上传清单：把 2026-12-12 的回测成果放进 Stock Deep Analysis 的 Project Knowledge

Source = path on branch `rates/add-chf` (PR #2, this repo). Target = the Project Knowledge file name. Project
Knowledge keeps backtest files flat under `claude/` with a `backtest_` prefix, so several files are renamed on upload.
来源是 PR #2 分支上的路径，目标是 Project Knowledge 里的文件名；上传时按目标名重命名。

## Step 1 — Remove the 6 old versions first / 先删除 6 个旧版本

1. `claude/backtest_cases.json`
2. `claude/backtest_outcomes.json`
3. `claude/run_backtest.py`
4. `claude/test_run_backtest.py`
5. `claude/scenario_dcf.py`
6. `claude/intrinsic-value-ADDENDUM_2026-12-11_S1.md`

## Step 2 — Upload their replacements / 上传替换版本

| # | Source on branch | Target in Project Knowledge | What changed |
|---|---|---|---|
| 1 | `backtest/intrinsic-value-ADDENDUM_2026-12-11_S1.md` | `claude/intrinsic-value-ADDENDUM_2026-12-11_S1.md` | ULVR and CSCO entries, tally, Known limits, method notes |
| 2 | `backtest/cases.json` | `claude/backtest_cases.json` | ULVR-2019 and CSCO-2003 added; all four reserves and the four winners READY |
| 3 | `backtest/outcomes.json` | `claude/backtest_outcomes.json` | 25 outcomes (the four winners added); MCD-1999 and JNJ-2004 restored |
| 4 | `backtest/run_backtest.py` | `claude/run_backtest.py` | `--refreeze=<ID>[,ID]` safeguard |
| 5 | `backtest/test_run_backtest.py` | `claude/test_run_backtest.py` | Tests for the safeguard |
| 6 | `backtest/scenario_dcf.py` | `claude/scenario_dcf.py` | Backtest-only rate rows CHF 8.0% / tg 1.0%, GBP 10.5% / 3.5%, EUR 8.0% / 1.0% (identical to `scripts/scenario_dcf.py`) |

## Step 3 — Upload 15 new case files / 上传 15 个新案例文件

| # | Source on branch | Target in Project Knowledge |
|---|---|---|
| 7 | `backtest/cases/ULVR-2019/backtest_ULVR-2019_data.json` | `claude/backtest_ULVR-2019_data.json` |
| 8 | `backtest/cases/ULVR-2019/backtest_ULVR-2019_scores.json` | `claude/backtest_ULVR-2019_scores.json` |
| 9 | `backtest/cases/ULVR-2019/inputs_ULVR-2019.json` | `claude/backtest_ULVR-2019_inputs.json` |
| 10 | `backtest/cases/ULVR-2019/validation_ULVR-2019.json` | `claude/backtest_ULVR-2019_validation.json` |
| 11 | `backtest/cases/ULVR-2019/dcf_ULVR-2019.json` | `claude/backtest_ULVR-2019_dcf.json` |
| 12 | `backtest/cases/ULVR-2019/results_ULVR-2019.json` | `claude/backtest_ULVR-2019_results.json` |
| 13 | `backtest/cases/ULVR-2019/outcome_ULVR-2019.json` | `claude/backtest_outcome_ULVR-2019.json` |
| 14 | `backtest/cases/CSCO-2003/backtest_CSCO-2003_data.json` | `claude/backtest_CSCO-2003_data.json` |
| 15 | `backtest/cases/CSCO-2003/backtest_CSCO-2003_scores.json` | `claude/backtest_CSCO-2003_scores.json` |
| 16 | `backtest/cases/CSCO-2003/inputs_CSCO-2003.json` | `claude/backtest_CSCO-2003_inputs.json` |
| 17 | `backtest/cases/CSCO-2003/validation_CSCO-2003.json` | `claude/backtest_CSCO-2003_validation.json` |
| 18 | `backtest/cases/CSCO-2003/dcf_CSCO-2003.json` | `claude/backtest_CSCO-2003_dcf.json` |
| 19 | `backtest/cases/CSCO-2003/results_CSCO-2003.json` | `claude/backtest_CSCO-2003_results.json` |
| 20 | `backtest/cases/CSCO-2003/outcome_CSCO-2003.json` | `claude/backtest_outcome_CSCO-2003.json` |
| 21 | `backtest/cases/CSCO-2003/price_from_Mike.md` | `claude/backtest_CSCO-2003_price.md` |

## Step 4 — Upload the handoff note / 上传交接说明

| # | Source on branch | Target in Project Knowledge |
|---|---|---|
| 22 | `backtest/backtest-handoff_2026-12-12.md` | `claude/backtest-handoff_2026-12-12.md` |

## Step 5 — Upload the four S1 winner cases (added later on 2026-12-12, commit c826fc5) / 上传四个赢家案例（28 个文件）

S1 result: PROVISIONAL at k = 4 (see the addendum's last change-log entry). If you already uploaded Steps 1-4, re-upload
only `backtest_cases.json`, `backtest_outcomes.json`, the addendum and the handoff note (all four changed), plus these 28.
如果第 1-4 步已经上传过，只需重新上传案例清单、结果清单、附录和交接说明这 4 个文件，再加下面 28 个。

| # | Source on branch | Target in Project Knowledge |
|---|---|---|
| 23 | `backtest/cases/COST-2013/backtest_COST-2013_data.json` | `claude/backtest_COST-2013_data.json` |
| 24 | `backtest/cases/COST-2013/backtest_COST-2013_scores.json` | `claude/backtest_COST-2013_scores.json` |
| 25 | `backtest/cases/COST-2013/inputs_COST-2013.json` | `claude/backtest_COST-2013_inputs.json` |
| 26 | `backtest/cases/COST-2013/validation_COST-2013.json` | `claude/backtest_COST-2013_validation.json` |
| 27 | `backtest/cases/COST-2013/dcf_COST-2013.json` | `claude/backtest_COST-2013_dcf.json` |
| 28 | `backtest/cases/COST-2013/results_COST-2013.json` | `claude/backtest_COST-2013_results.json` |
| 29 | `backtest/cases/COST-2013/outcome_COST-2013.json` | `claude/backtest_outcome_COST-2013.json` |
| 30 | `backtest/cases/MCO-2014/backtest_MCO-2014_data.json` | `claude/backtest_MCO-2014_data.json` |
| 31 | `backtest/cases/MCO-2014/backtest_MCO-2014_scores.json` | `claude/backtest_MCO-2014_scores.json` |
| 32 | `backtest/cases/MCO-2014/inputs_MCO-2014.json` | `claude/backtest_MCO-2014_inputs.json` |
| 33 | `backtest/cases/MCO-2014/validation_MCO-2014.json` | `claude/backtest_MCO-2014_validation.json` |
| 34 | `backtest/cases/MCO-2014/dcf_MCO-2014.json` | `claude/backtest_MCO-2014_dcf.json` |
| 35 | `backtest/cases/MCO-2014/results_MCO-2014.json` | `claude/backtest_MCO-2014_results.json` |
| 36 | `backtest/cases/MCO-2014/outcome_MCO-2014.json` | `claude/backtest_outcome_MCO-2014.json` |
| 37 | `backtest/cases/ASML-2016/backtest_ASML-2016_data.json` | `claude/backtest_ASML-2016_data.json` |
| 38 | `backtest/cases/ASML-2016/backtest_ASML-2016_scores.json` | `claude/backtest_ASML-2016_scores.json` |
| 39 | `backtest/cases/ASML-2016/inputs_ASML-2016.json` | `claude/backtest_ASML-2016_inputs.json` |
| 40 | `backtest/cases/ASML-2016/validation_ASML-2016.json` | `claude/backtest_ASML-2016_validation.json` |
| 41 | `backtest/cases/ASML-2016/dcf_ASML-2016.json` | `claude/backtest_ASML-2016_dcf.json` |
| 42 | `backtest/cases/ASML-2016/results_ASML-2016.json` | `claude/backtest_ASML-2016_results.json` |
| 43 | `backtest/cases/ASML-2016/outcome_ASML-2016.json` | `claude/backtest_outcome_ASML-2016.json` |
| 44 | `backtest/cases/RMS-2015/backtest_RMS-2015_data.json` | `claude/backtest_RMS-2015_data.json` |
| 45 | `backtest/cases/RMS-2015/backtest_RMS-2015_scores.json` | `claude/backtest_RMS-2015_scores.json` |
| 46 | `backtest/cases/RMS-2015/inputs_RMS-2015.json` | `claude/backtest_RMS-2015_inputs.json` |
| 47 | `backtest/cases/RMS-2015/validation_RMS-2015.json` | `claude/backtest_RMS-2015_validation.json` |
| 48 | `backtest/cases/RMS-2015/dcf_RMS-2015.json` | `claude/backtest_RMS-2015_dcf.json` |
| 49 | `backtest/cases/RMS-2015/results_RMS-2015.json` | `claude/backtest_RMS-2015_results.json` |
| 50 | `backtest/cases/RMS-2015/outcome_RMS-2015.json` | `claude/backtest_outcome_RMS-2015.json` |

## Leave as they are / 不需要动

The project's copies of `validate_inputs.py`, `compounder_track.py`, `test_compounder_track.py`, `growth_rules.py`,
`test_growth_rules.py`, `inputs-template.json`, `backtest_outcome_MCD-1999.json`, `backtest_outcome_JNJ-2004.json`
and the 17 earlier cases' files are the same size as the versions used today, so they stay. The frozen
`results_<ID>.json` files on the branch for those 17 cases match the project's `claude/backtest_<ID>_results.json`.

## If `backtest_outcomes.json` is too large / 如果 outcomes 文件太大

`backtest/outcomes.json` is about 235,000 characters (the project's old copy is about 140,000, and Project Knowledge
already holds the 794,000-character `command-center.md`, so one upload should work). If the upload is refused,
upload a copy of `backtest/outcomes.json` with the keys `MCD-1999`, `JNJ-2004`, `ULVR-2019` and `CSCO-2003` removed
(about 130,000 characters). Those four outcomes are already in their own files: `claude/backtest_outcome_MCD-1999.json`
and `claude/backtest_outcome_JNJ-2004.json` (in the project now), and #13 and #20 above.
