#!/usr/bin/env python3
"""Tests for growth_rules.py (addendum §5b, R1 driver-based growth). Written before growth_rules.py.
Run: python3 test_growth_rules.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import growth_rules as gr  # noqa: E402


def seg(name, rev_then, rev_now, profit=None):
    return {"name": name, "revenue_start": rev_then, "revenue_latest": rev_now, "profit_latest": profit}


class R0(unittest.TestCase):
    def test_half_of_cagr_capped(self):
        s = gr.r0_scenarios(op_cagr5=0.31, tg=0.0175)
        base = s[2]
        self.assertEqual(base["name"], "Base")
        self.assertAlmostEqual(base["g1"], 0.15)
        self.assertAlmostEqual(base["g2"], 0.09)

    def test_negative_history_floors_at_zero(self):
        self.assertEqual(gr.r0_scenarios(op_cagr5=-0.05, tg=0.01)[2]["g1"], 0.0)


class R1(unittest.TestCase):
    def test_profit_weighted_segments(self):
        """A small, fast, high-margin segment moves growth by its share of profit, not of revenue."""
        segs = [seg("Products", 191.3, 213.9, 68.9), seg("Services", 24.3, 46.3, 29.5)]
        d = gr.r1_driver_growth(segs, years=3)
        w = 29.5 / (68.9 + 29.5)
        g_s, g_p = (46.3 / 24.3) ** (1 / 3) - 1, (213.9 / 191.3) ** (1 / 3) - 1
        self.assertAlmostEqual(d["g_driver"], w * g_s + (1 - w) * g_p, places=6)
        self.assertEqual(d["weights_basis"], "segment profit")

    def test_revenue_weights_when_no_segment_profit(self):
        d = gr.r1_driver_growth([seg("A", 100, 121), seg("B", 100, 100)], years=2)
        self.assertEqual(d["weights_basis"], "segment revenue")
        self.assertAlmostEqual(d["g_driver"], (121 / 221) * 0.10, places=6)

    def test_segment_growth_is_clipped(self):
        d = gr.r1_driver_growth([seg("Rocket", 10, 100, 50)], years=3)
        self.assertAlmostEqual(d["g_driver"], gr.SEG_MAX)
        d = gr.r1_driver_growth([seg("Melt", 100, 10, 50)], years=3)
        self.assertAlmostEqual(d["g_driver"], gr.SEG_MIN)

    def test_cap_ties_to_operating_profit_history(self):
        """Driver growth may not exceed the 5-year operating-profit CAGR by more than 5 points, nor 15%."""
        self.assertAlmostEqual(gr.r1_g1(g_driver=0.12, op_cagr5=0.04), 0.09)
        self.assertAlmostEqual(gr.r1_g1(g_driver=0.30, op_cagr5=0.40), 0.15)
        self.assertAlmostEqual(gr.r1_g1(g_driver=0.06, op_cagr5=0.10), 0.06)
        self.assertAlmostEqual(gr.r1_g1(g_driver=0.08, op_cagr5=-0.03), 0.05)   # shrinking history: cap is 5%
        self.assertEqual(gr.r1_g1(g_driver=-0.02, op_cagr5=0.05), 0.0)

    def test_scenarios_shape_matches_r0(self):
        s = gr.r1_scenarios(g1=0.09, tg=0.0185)
        self.assertEqual([x["name"] for x in s], ["Disruption", "Bear", "Base", "Bull"])
        self.assertAlmostEqual(sum(x["p"] for x in s), 1.0)
        self.assertAlmostEqual(s[2]["g2"], 0.054)
        self.assertAlmostEqual(s[1]["g1"], 0.04)
        self.assertAlmostEqual(s[3]["g1"], 0.12)
        self.assertEqual(s[0], gr.r0_scenarios(op_cagr5=0.0, tg=0.0185)[0])   # disruption identical in both rules

    def test_segments_need_matching_years_and_positive_revenue(self):
        with self.assertRaises(ValueError):
            gr.r1_driver_growth([seg("A", 0, 10)], years=3)
        with self.assertRaises(ValueError):
            gr.r1_driver_growth([], years=3)

    def test_negative_segment_profit_gets_zero_weight(self):
        d = gr.r1_driver_growth([seg("Core", 100, 110, 50), seg("Bet", 1, 5, -20)], years=1)
        self.assertAlmostEqual(d["g_driver"], 0.10)


if __name__ == "__main__":
    unittest.main(verbosity=1)
