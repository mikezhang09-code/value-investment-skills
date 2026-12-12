#!/usr/bin/env python3
"""Tests for the compounder track (intrinsic-value ADDENDUM 2026-12-10). Run: python3 test_compounder_track.py

Written before compounder_track.py. Each test names the rule it pins down."""
import copy
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import scenario_dcf as sd            # noqa: E402
import compounder_track as ct        # noqa: E402
import validate_inputs as vi         # noqa: E402


def year(fy, op, ic, rev=None, ocf=None, capex=None):
    return {"fy": f"FY{fy}", "period_end": f"{fy}-12-31", "basis": "filed", "op_profit": op,
            "invested_capital_organic": ic, "revenue": rev or op * 4,
            "ocf": op if ocf is None else ocf, "capex": op * 0.3 if capex is None else capex}


def compounder_data(n=12, roic=0.30, growth=0.08, **meta):
    """A clean compounder: organic ROIC `roic` after 25% tax every year, growing `growth`."""
    years, op, ic = [], 100.0, None
    for i in range(n):
        ic = op * 0.75 / roic
        years.append(year(2014 + i, round(op, 4), round(ic, 4)))
        op *= 1 + growth
    m = {"currency": "USD", "cyclical": False, "analysis_date": "2026-12-01", "moat_score": 26,
         "moat_trend": 3, "moat_scored_on": "2026-11-30", "eq_score": 32, "eq_gate_fired": False}
    m.update(meta)
    return {"meta": m, "statements": {"years": years},
            "owner_earnings": {"components": {"FY2025": {"tax_rate": 0.25}}}}


class Fade(unittest.TestCase):
    ARGS = dict(oe=1000.0, g1=0.10, g2=0.07, tg=0.03, r=0.10, ronic=0.30, tronic=0.14)

    def test_cap_10_equals_current_method(self):
        """CAP = 10 must reproduce scenario_dcf.enterprise_parts exactly: the track only adds years."""
        a = sd.enterprise_parts(**self.ARGS)
        b = ct.enterprise_parts_cap(**self.ARGS, cap=10)
        self.assertAlmostEqual(a[0], b[0], places=6)
        self.assertAlmostEqual(a[1], b[1], places=6)

    def test_longer_advantage_is_worth_more_when_returns_exceed_r(self):
        v10 = sum(ct.enterprise_parts_cap(**self.ARGS, cap=10))
        v15 = sum(ct.enterprise_parts_cap(**self.ARGS, cap=15))
        v20 = sum(ct.enterprise_parts_cap(**self.ARGS, cap=20))
        self.assertLess(v10, v15)
        self.assertLess(v15, v20)

    def test_longer_advantage_adds_little_when_returns_equal_r(self):
        """Duration is only worth paying for if new capital earns more than r (Step 2b logic)."""
        args = dict(self.ARGS, ronic=0.10, tronic=0.10)
        v10 = sum(ct.enterprise_parts_cap(**args, cap=10))
        v20 = sum(ct.enterprise_parts_cap(**args, cap=20))
        self.assertLess(abs(v20 / v10 - 1), 0.02)

    def test_fade_reaches_terminal_values_in_cap_year(self):
        path = ct.fade_path(g1=0.10, g2=0.07, tg=0.03, ronic=0.30, tronic=0.14, cap=20)
        self.assertEqual(len(path), 20)
        self.assertEqual(path[4], (0.10, 0.30))
        self.assertEqual(path[9], (0.07, 0.30))
        g, ro = path[19]
        self.assertAlmostEqual(g, 0.03)
        self.assertAlmostEqual(ro, 0.14)
        gs = [p[0] for p in path[10:]]
        self.assertTrue(all(a >= b for a, b in zip(gs, gs[1:])))

    def test_cap_bounds(self):
        with self.assertRaises(ValueError):
            ct.enterprise_parts_cap(**self.ARGS, cap=9)
        with self.assertRaises(ValueError):
            ct.enterprise_parts_cap(**self.ARGS, cap=21)


class Eligibility(unittest.TestCase):
    def run_gate(self, data, status="VERIFIED"):
        usable = [y["fy"] for y in data["statements"]["years"]]
        return ct.eligibility(data, usable, status)

    def test_clean_compounder_is_eligible_with_lindy_cap(self):
        e = self.run_gate(compounder_data(n=14))
        self.assertTrue(e["eligible"], e["failed"])
        self.assertEqual(e["cap_years"], 14)          # as long as the record, no longer

    def test_cap_never_below_10_or_above_20(self):
        self.assertEqual(self.run_gate(compounder_data(n=22))["cap_years"], 20)
        self.assertEqual(self.run_gate(compounder_data(n=10))["cap_years"], 10)

    def test_needs_ten_years_of_organic_capital(self):
        e = self.run_gate(compounder_data(n=9))
        self.assertFalse(e["eligible"])
        self.assertIn("E2", " ".join(e["failed"]))

    def test_moat_below_24_fails(self):
        e = self.run_gate(compounder_data(moat_score=23))
        self.assertFalse(e["eligible"])
        self.assertIn("E1", " ".join(e["failed"]))

    def test_falling_moat_trend_fails(self):
        """Alphabet 2026-10-30: moat 25/30 but trend 2 — not a compounder while the trend falls."""
        e = self.run_gate(compounder_data(moat_trend=2))
        self.assertFalse(e["eligible"])
        self.assertIn("E1", " ".join(e["failed"]))

    def test_moat_scored_after_analysis_date_fails(self):
        e = self.run_gate(compounder_data(moat_scored_on="2026-12-05"))
        self.assertFalse(e["eligible"])

    def test_returns_too_close_to_r_fail(self):
        e = self.run_gate(compounder_data(roic=0.13))   # USD r 10% + 5 = 15% needed
        self.assertFalse(e["eligible"])
        self.assertIn("E2", " ".join(e["failed"]))

    def test_rmb_uses_rmb_hurdle(self):
        e = self.run_gate(compounder_data(roic=0.14, currency="RMB"))   # 8% + 5 = 13%
        self.assertTrue(e["eligible"], e["failed"])

    def test_cyclical_fails(self):
        e = self.run_gate(compounder_data(cyclical=True))
        self.assertFalse(e["eligible"])
        self.assertIn("E4", " ".join(e["failed"]))

    def test_operating_loss_year_fails(self):
        d = compounder_data()
        d["statements"]["years"][3]["op_profit"] = -5
        e = self.run_gate(d)
        self.assertFalse(e["eligible"])
        self.assertIn("E3", " ".join(e["failed"]))

    def test_two_sharp_profit_declines_fail(self):
        d = compounder_data()
        ys = d["statements"]["years"]
        for i in (5, 8):
            ys[i]["op_profit"] = ys[i - 1]["op_profit"] * 0.8
            ys[i]["invested_capital_organic"] = ys[i]["op_profit"] * 0.75 / 0.30
        e = self.run_gate(d)
        self.assertFalse(e["eligible"])
        self.assertIn("E3", " ".join(e["failed"]))

    def test_weak_earnings_quality_fails(self):
        e = self.run_gate(compounder_data(eq_score=27))
        self.assertFalse(e["eligible"])
        e = self.run_gate(compounder_data(eq_gate_fired=True))
        self.assertFalse(e["eligible"])

    def test_not_self_funding_fails(self):
        """Alphabet 2026: capex surge — free cash flow no longer covers half of operating profit after tax."""
        d = compounder_data()
        for y in d["statements"]["years"][-3:]:
            y["capex"] = y["ocf"] * 0.9
        e = self.run_gate(d)
        self.assertFalse(e["eligible"])
        self.assertIn("E7", " ".join(e["failed"]))

    def test_customer_funded_capital_counts_as_met(self):
        """Tencent pilot: organic capital <= 0 with positive NOPAT is n/m, not a failure."""
        d = compounder_data(n=12)
        for y in d["statements"]["years"]:
            y["invested_capital_organic"] = -abs(y["invested_capital_organic"])
        e = self.run_gate(d)
        self.assertTrue(e["eligible"], e["failed"])
        self.assertEqual(e["cap_years"], 12)
        self.assertEqual(set(e["roic_by_year"].values()), {"n/m"})

    def test_negative_capital_without_profit_growth_fails_e5(self):
        d = compounder_data(n=12, growth=0.0)
        for y in d["statements"]["years"]:
            y["invested_capital_organic"] = -100.0
        e = self.run_gate(d)
        self.assertIn("E5", " ".join(e["failed"]))

    def test_non_operating_items_are_removed(self):
        """Gains booked inside operating profit must not create or hide a profit fall (E3)."""
        d = compounder_data(n=12, growth=0.05)
        ys = d["statements"]["years"]
        ys[6]["op_profit"] *= 1.6
        ys[6]["non_operating"] = ys[6]["op_profit"] - ys[6]["op_profit"] / 1.6   # a one-off gain
        self.assertTrue(self.run_gate(d)["eligible"], self.run_gate(d)["failed"])
        del ys[6]["non_operating"]                                               # left in, it makes year 7 a >15% fall
        e = self.run_gate(d)
        self.assertNotIn("E3", " ".join(e["failed"]))   # one fall is allowed
        ys[9]["op_profit"] *= 0.7
        self.assertIn("E3", " ".join(self.run_gate(d)["failed"]))

    def test_qualified_data_fails(self):
        e = self.run_gate(compounder_data(), status="QUALIFIED")
        self.assertFalse(e["eligible"])
        self.assertIn("E8", " ".join(e["failed"]))

    def test_missing_fields_fail_closed(self):
        d = compounder_data()
        del d["meta"]["moat_score"]
        self.assertFalse(self.run_gate(d)["eligible"])


class ValidatorIntegration(unittest.TestCase):
    def test_template_status_unchanged_and_d12_skipped(self):
        """D12 is informational: it never changes VERIFIED / QUALIFIED / UNRESOLVED."""
        with open(os.path.join(HERE, "inputs-template.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        res = vi.validate(copy.deepcopy(data))
        d12 = [r for r in res["checks"] if r["id"].startswith("D12")]
        self.assertEqual(len(d12), 1)
        self.assertEqual(d12[0]["status"], "SKIP")
        self.assertIsNone(res["derived"]["compounder"])

    def test_candidate_flagged_not_gapped(self):
        with open(os.path.join(HERE, "inputs-template.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        before = vi.validate(copy.deepcopy(data))["status"]
        data["meta"]["compounder_candidate"] = True
        res = vi.validate(data)
        self.assertEqual(res["status"], before)
        d12 = [r for r in res["checks"] if r["id"].startswith("D12")][0]
        self.assertEqual(d12["status"], "FLAG")
        self.assertFalse(res["derived"]["compounder"]["eligible"])


class PublishedCapOnAnotherDay(unittest.TestCase):
    def test_cap_struck_at_other_price_tests_share_count(self):
        with open(os.path.join(HERE, "inputs-template.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        base = vi.validate(copy.deepcopy(data))["status"]
        data["shares"]["published_market_caps"] = [{"source": "broker note", "value": 1000 * 33.0, "currency": "USD",
                                                     "struck_at_price": 33.0, "struck_on": "2026-11-05"}]
        res = vi.validate(copy.deepcopy(data))
        row = [r for r in res["checks"] if r["id"] == "D3.mcap"][0]
        self.assertEqual(row["status"], "PASS", row)
        self.assertEqual(res["status"], base)
        data["shares"]["published_market_caps"][0]["value"] = 1100 * 33.0      # a wrong share count still conflicts
        row = [r for r in vi.validate(data)["checks"] if r["id"] == "D3.mcap"][0]
        self.assertEqual(row["status"], "CONFLICT")


class Runner(unittest.TestCase):
    CFG = {"ticker": "SYN", "owner_earnings": 1000, "net_debt": -500, "diluted_shares": 100, "price": 180,
           "currency": "USD", "risk": {"moat": "wide", "cyclical": False},
           "reinvestment": {"ronic": 0.30, "terminal_ronic": 0.14, "basis": "synthetic"},
           "compounder": {"cap_years": 18},
           "scenarios": [{"name": "Disruption", "g1": 0.0, "g2": -0.02, "tg": 0.0, "p": 0.10},
                         {"name": "Bear", "g1": 0.05, "g2": 0.04, "tg": 0.02, "p": 0.25},
                         {"name": "Base", "g1": 0.10, "g2": 0.07, "tg": 0.03, "p": 0.45},
                         {"name": "Bull", "g1": 0.14, "g2": 0.10, "tg": 0.03, "p": 0.20}]}

    def run_cfg(self, cfg, *flags):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            json.dump(cfg, fh)
        p = subprocess.run([sys.executable, os.path.join(HERE, "compounder_track.py"), fh.name, *flags],
                           capture_output=True, text=True)
        os.unlink(fh.name)
        return p

    def test_illustrative_run_prints_both_methods(self):
        p = self.run_cfg(self.CFG, "--illustrative")
        self.assertEqual(p.returncode, 0, p.stderr)
        out = json.loads(p.stdout)
        cur, trk = out["current_method"], out["compounder_track"]
        self.assertEqual(trk["cap_years"], 18)
        self.assertGreater(trk["fair_value"], cur["fair_value"])
        self.assertEqual(trk["fair_value_basis"], "probability-weighted")
        self.assertIn("SHADOW", out["status"])
        self.assertIn("implied_return_pct", trk)
        self.assertIn("accumulate_by_return", trk["signals"])

    def test_bull_probability_above_20pct_stops(self):
        cfg = copy.deepcopy(self.CFG)
        cfg["scenarios"][1]["p"], cfg["scenarios"][3]["p"] = 0.20, 0.25
        p = self.run_cfg(cfg, "--illustrative")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Bull", p.stderr + p.stdout)

    def test_near_term_growth_above_15pct_stops(self):
        cfg = copy.deepcopy(self.CFG)
        cfg["scenarios"][3]["g1"] = 0.18
        p = self.run_cfg(cfg, "--illustrative")
        self.assertNotEqual(p.returncode, 0)

    def test_validated_run_requires_eligibility(self):
        cfg = copy.deepcopy(self.CFG)
        cfg["validation"] = "nonexistent.json"
        p = self.run_cfg(cfg)
        self.assertNotEqual(p.returncode, 0)


if __name__ == "__main__":
    unittest.main(verbosity=1)
