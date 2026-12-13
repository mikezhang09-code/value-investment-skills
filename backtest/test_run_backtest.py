#!/usr/bin/env python3
"""Tests for run_backtest.py on a synthetic case (the inputs template). Run: python3 test_run_backtest.py"""
import copy, json, os, shutil, subprocess, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_backtest as rb  # noqa: E402

CASE = {"id": "SYN2026", "ticker": "TEST", "role": "trap", "as_of": "2026-11-10", "status": "READY"}
DCF = {"ticker": "TEST", "validation": "validation_SYN2026.json", "owner_earnings": 132.93,
       "treasury": {"cash": 816.8, "short_term_investments": 0, "term_deposits": 0, "debt": [200.0]},
       "diluted_shares": 1010, "price": 30.0, "currency": "USD",
       "risk": {"moat": "narrow", "cyclical": False, "op_profit_declines": 0},
       "reinvestment": {"ronic": 0.25, "terminal_ronic": 0.12, "basis": "synthetic"},
       "scenarios": [{"name": "Bear", "g1": 0.03, "g2": 0.02, "tg": 0.02, "p": 0.3},
                     {"name": "Base", "g1": 0.07, "g2": 0.05, "tg": 0.03, "p": 0.5},
                     {"name": "Bull", "g1": 0.10, "g2": 0.07, "tg": 0.03, "p": 0.2}]}


def inputs():
    with open(os.path.join(HERE, "inputs-template.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    d["meta"]["ticker"] = "TEST"
    d["sources"][0]["published"] = "2026-03-01"
    d["meta"].update(moat_score=22, moat_trend=3, moat_evidence_cutoff="2026-11-10", blind_scoring=True,
                     eq_score=30, eq_gate_fired=False)
    return d


class Harness(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        for f in ("validate_inputs.py", "scenario_dcf.py", "compounder_track.py", "run_backtest.py"):
            shutil.copy(os.path.join(HERE, f), self.dir)
        os.makedirs(os.path.join(self.dir, "cases", CASE["id"]))
        self.write_case(inputs())
        self.manifest = os.path.join(self.dir, "cases.json")
        json.dump({"cases_dir": "cases", "outcomes_file": "outcomes.json", "cases": [CASE]}, open(self.manifest, "w"))

    def tearDown(self):
        shutil.rmtree(self.dir)

    def write_case(self, d):
        cd = os.path.join(self.dir, "cases", CASE["id"])
        json.dump(d, open(os.path.join(cd, "inputs_SYN2026.json"), "w"), indent=1)
        json.dump(DCF, open(os.path.join(cd, "dcf_SYN2026.json"), "w"), indent=1)

    def run_stage(self, stage):
        return subprocess.run([sys.executable, os.path.join(self.dir, "run_backtest.py"), stage, self.manifest],
                              capture_output=True, text=True)

    def results(self):
        return json.load(open(os.path.join(self.dir, "cases", CASE["id"], "results_SYN2026.json")))

    def test_value_runs_and_freezes(self):
        p = self.run_stage("value")
        self.assertEqual(p.returncode, 0, p.stderr)
        r = self.results()
        self.assertNotIn("error", r, r)
        self.assertFalse(r["track"]["eligible"])          # 5 years of history, moat 22: gated out
        self.assertEqual(r["track"]["signal"], r["current"]["signal"])
        self.assertTrue(r["frozen_at"])

    def test_value_records_zero_growth_multiple(self):
        self.run_stage("value")
        z = self.results()["zero_growth"]
        self.assertGreater(z["value"], 0)
        self.assertAlmostEqual(z["multiple"], round(z["price_per_share"] / z["value"], 4), places=4)

    def test_freeze_is_never_overwritten(self):
        self.run_stage("value")
        first = self.results()["frozen_at"]
        p = self.run_stage("value")
        self.assertIn("already frozen", p.stdout)
        self.assertEqual(self.results()["frozen_at"], first)

    def run_refreeze(self, flag):
        return subprocess.run([sys.executable, os.path.join(self.dir, "run_backtest.py"), "value", self.manifest, flag],
                              capture_output=True, text=True)

    def test_bare_refreeze_is_refused(self):
        self.run_stage("value")
        first = self.results()["frozen_at"]
        p = self.run_refreeze("--refreeze")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("must name the cases", p.stderr)
        self.assertEqual(self.results()["frozen_at"], first)

    def test_named_refreeze_before_outcome_revalues(self):
        self.run_stage("value")
        first = self.results()["frozen_at"]
        import time; time.sleep(1.1)
        p = self.run_refreeze("--refreeze=SYN2026")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertNotEqual(self.results()["frozen_at"], first)

    def test_refreeze_refused_once_outcome_exists(self):
        self.run_stage("value")
        first = self.results()["frozen_at"]
        json.dump({"SYN2026": {"start_date": "2026-11-10", "end_date": "2031-11-10", "price_start": 30.0,
                               "price_end": 60.0, "entered_at": "2999-01-01T00:00:00+00:00"}},
                  open(os.path.join(self.dir, "outcomes.json"), "w"))
        p = self.run_refreeze("--refreeze=SYN2026")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("already have an outcome", p.stderr)
        self.assertEqual(self.results()["frozen_at"], first)

    def test_refreeze_of_unknown_case_is_refused(self):
        self.run_stage("value")
        p = self.run_refreeze("--refreeze=NOPE-2000")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("not READY", p.stderr)

    def test_source_after_as_of_is_rejected(self):
        d = inputs(); d["sources"][0]["published"] = "2026-12-01"
        self.write_case(d)
        self.run_stage("value")
        self.assertEqual(self.results()["error"], "point-in-time check failed")

    def test_unblinded_scoring_is_rejected(self):
        d = inputs(); d["meta"]["blind_scoring"] = False
        self.write_case(d)
        self.run_stage("value")
        self.assertIn("blind_scoring", " ".join(self.results()["details"]))

    def test_outcome_entered_before_freeze_is_rejected(self):
        self.run_stage("value")
        o = {"SYN2026": {"start_date": "2026-11-10", "end_date": "2031-11-10", "price_start": 30.0,
                         "price_end": 60.0, "entered_at": "2000-01-01T00:00:00+00:00"}}
        json.dump(o, open(os.path.join(self.dir, "outcomes.json"), "w"))
        p = self.run_stage("score")
        self.assertIn("not after the freeze", p.stdout)

    def test_score_classifies(self):
        self.run_stage("value")
        o = {"SYN2026": {"start_date": "2026-11-10", "end_date": "2031-11-10", "price_start": 30.0,
                         "price_end": 60.0, "entered_at": "2999-01-01T00:00:00+00:00"}}
        json.dump(o, open(os.path.join(self.dir, "outcomes.json"), "w"))
        p = self.run_stage("score")
        self.assertIn("| SYN2026 |", p.stdout)
        self.assertIn("DECISION (compounder track):", p.stdout)
        self.assertIn("DECISION (R1 growth rule):", p.stdout)
        self.assertIn("FAIL  A1 sample", p.stdout)        # one case is not a sample


class R1Harness(Harness):
    def setUp(self):
        super().setUp()
        d = dict(DCF, scenarios_R1=[dict(s_, g1=s_["g1"] + 0.02) for s_ in DCF["scenarios"]],
                 growth_R1={"g1": 0.09, "basis": "synthetic"})
        cd = os.path.join(self.dir, "cases", CASE["id"])
        json.dump(d, open(os.path.join(cd, "dcf_SYN2026.json"), "w"), indent=1)

    def outcome(self, entered):
        json.dump({"SYN2026": {"start_date": "2026-11-10", "end_date": "2031-11-10", "price_start": 30.0,
                               "price_end": 60.0, "entered_at": entered}}, open(os.path.join(self.dir, "outcomes.json"), "w"))

    def test_r1_valued_at_freeze_counts(self):
        self.run_stage("value")
        r = self.results()
        self.assertIn("r1", r)
        self.assertGreater(r["r1"]["fair_value"], r["current"]["fair_value"])
        self.outcome("2999-01-01T00:00:00+00:00")
        p = self.run_stage("score")
        self.assertNotIn("post-outcome", p.stdout)

    def test_r1_after_outcome_is_not_counted(self):
        self.run_stage("value")
        r = self.results(); r.pop("r1")
        json.dump(r, open(os.path.join(self.dir, "cases", CASE["id"], "results_SYN2026.json"), "w"))
        self.outcome("2000-01-01T00:00:00+00:00")             # outcome "entered" long before the R1 run below
        r["frozen_at"] = "1999-01-01T00:00:00+00:00"
        json.dump(r, open(os.path.join(self.dir, "cases", CASE["id"], "results_SYN2026.json"), "w"))
        subprocess.run([sys.executable, os.path.join(self.dir, "run_backtest.py"), "value-r1", self.manifest], capture_output=True, text=True)
        p = self.run_stage("score")
        self.assertIn("post-outcome, not counted", p.stdout)


class Logic(unittest.TestCase):
    def test_classify(self):
        self.assertEqual(rb.classify(True, 0.12, 0.10), "TP")
        self.assertEqual(rb.classify(True, 0.05, 0.10), "FP")
        self.assertEqual(rb.classify(False, 0.14, 0.10), "FN")
        self.assertEqual(rb.classify(False, 0.12, 0.10), "TN")    # inside the 3-point band: not a miss

    def test_cagr_with_dividends_and_split(self):
        c, y = rb.realized_cagr({"start_date": "2016-05-16", "end_date": "2021-05-16", "price_end": 31.25,
                                 "dividends_per_share": 0.0, "split_factor": 4.0}, 62.5)
        self.assertAlmostEqual(c, 2 ** (1 / y) - 1, places=6)

    def test_cagr_reads_price_end_equivalent(self):
        base = {"start_date": "2016-05-16", "end_date": "2021-05-16", "price_end": 30.0,
                "dividends_per_share": 2.0, "split_factor": 2.0}
        plain, y = rb.realized_cagr(dict(base), 50.0)
        self.assertAlmostEqual(plain, ((30.0 + 2.0) * 2.0 / 50.0) ** (1 / y) - 1, places=12)
        # with a spin-off: scored on price_end_equivalent, split_factor still applied
        c, _ = rb.realized_cagr(dict(base, price_end_equivalent=33.5), 50.0)
        self.assertAlmostEqual(c, ((33.5 + 2.0) * 2.0 / 50.0) ** (1 / y) - 1, places=12)
        self.assertGreater(c, plain)
        # null, non-numeric, boolean or NaN falls back to price_end exactly
        for bad in (None, "536.68", True, float("nan"), [33.5]):
            self.assertEqual(rb.realized_cagr(dict(base, price_end_equivalent=bad), 50.0)[0], plain, bad)

    def test_decide_blocks_new_false_positive(self):
        rows = [{"id": f"W{i}", "role": "winner", "non_us": i < 2, "eligible": True, "current": "FN", "track": "TP"} for i in range(6)]
        rows += [{"id": f"T{i}", "role": "trap", "non_us": False, "eligible": i == 0,
                  "current": "TN", "track": "FP" if i == 0 else "TN"} for i in range(5)]
        verdict, checks = rb.decide(rows)
        self.assertIn("DO NOT ADOPT", verdict)
        self.assertFalse(dict((c[0], c[1]) for c in checks)["A3 no new false positive"])
        rows[6]["track"] = "TN"
        self.assertIn("ADOPT (recommend", rb.decide(rows)[0])

    def test_decide_s1g_selection_and_counting(self):
        after, before = "2026-12-13T00:00:00+00:00", "2026-12-12T15:00:30+00:00"
        base = {"role": "winner", "eligible": True, "hurdle_pct": 10.0}
        rows = [dict(base, id="W1", trk_ir=7.5, cagr_pct=16.0, zg_mult=2.2, frozen_at=after),
                dict(base, id="W2", trk_ir=6.2, cagr_pct=15.0, zg_mult=2.8, frozen_at=after),
                dict(base, id="T1", role="trap", trk_ir=7.0, cagr_pct=5.0, zg_mult=3.5, frozen_at=after),
                dict(base, id="REF", trk_ir=9.9, cagr_pct=1.0, zg_mult=1.5, frozen_at=before)]
        verdict, checks, note = rb.decide_s1g(rows)
        ok = {name: passed for name, passed, _ in checks}
        self.assertFalse(ok["S1 alone k=3"])        # T1 signals without the cap: false positive
        self.assertTrue(ok["S1+G k=3 m=3.0"])       # the cap blocks T1 (3.5x)
        self.assertTrue(ok["S1+G k=4 m=3.0"])
        self.assertFalse(ok["S1+G k=2 m=3.0"])      # no winner reaches r - 2
        self.assertIn("k = 4, m = 3.0", verdict)     # largest k first, then the largest m at that k
        self.assertIn("PROVISIONAL", verdict)         # adoption bar (2026-12-13): 2 winners, 1 trap counted
        self.assertIn("winners 2/3, eligible traps 1/3", verdict)
        self.assertIn("REF", note)                   # frozen before registration: reference only
        rows[2]["zg_mult"] = 2.9                     # trap now inside every cap at m = 3.0
        self.assertIn("k = 4, m = 2.5", rb.decide_s1g(rows)[0])
        rows[0]["zg_mult"] = None                    # multiple not recorded at freeze: no signal
        self.assertIn("not recorded", rb.decide_s1g(rows)[2])


    def test_adoption_bar_needs_three_winners_and_three_traps(self):
        after = "2026-12-14T00:00:00+00:00"
        base = {"eligible": True, "hurdle_pct": 10.0, "frozen_at": after, "zg_mult": 2.0}
        rows = [dict(base, id=f"W{i}", role="winner", trk_ir=7.0, cagr_pct=16.0) for i in range(3)]
        rows += [dict(base, id=f"T{i}", role="trap", trk_ir=4.0, cagr_pct=5.0) for i in range(2)]
        self.assertIn("traps 2/3", rb.decide_s1g(rows)[0])
        self.assertIn("PROVISIONAL", rb.decide_s1g(rows)[0])
        rows.append(dict(base, id="T2", role="trap", trk_ir=4.0, cagr_pct=5.0))
        verdict = rb.decide_s1g(rows)[0]
        self.assertIn("adoption bar met", verdict)
        self.assertNotIn("PROVISIONAL", verdict)
        self.assertEqual(rb.adoption_bar([("a", "winner", "TP")] * 3 + [("b", "trap", "TN")] * 3)[0], True)


if __name__ == "__main__":
    unittest.main(verbosity=1)
