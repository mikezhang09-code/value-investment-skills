#!/usr/bin/env python3
"""Mechanical growth rules for the backtest (intrinsic-value ADDENDUM §5 and §5b).

R0 (§5, the original backtest rule): Base g1 = min(15%, half the 5-year operating-profit CAGR), floor 0.
R1 (§5b, adopted for testing 2026-12-10 after the AAPL-2019 miss, BEFORE any further case was valued):
    a mechanical version of intrinsic-value.md Step 2 ("built from drivers ... checked against the last
    five-year growth of operating profit; cap at 15%").
      g_driver = sum over filed segments of  weight_s x clip(3-year revenue CAGR_s, -10%, +25%)
                 weight_s = segment operating profit share if filed, else gross-profit share,
                 else revenue share; a segment with negative profit gets weight 0
      g1       = clip(g_driver, 0, min(15%, max(5-year operating-profit CAGR, 0) + 5 points))
    No halving. Everything else is as R0: g2 = 0.6 x g1, Bear g1 - 5, Bull g1 + 3 (cap 15%),
    Disruption g1 0 / g2 -2% / tg 0 / owner earnings x 0.8, probabilities 10/25/50/15.

Buybacks are deliberately NOT added to growth: the DCF already values all cash to current owners, so
per-share growth from repurchases would count the same cash twice.
"""
SEG_MIN, SEG_MAX = -0.10, 0.25
G1_CAP, HISTORY_SPREAD = 0.15, 0.05
PROBS = {"Disruption": 0.10, "Bear": 0.25, "Base": 0.50, "Bull": 0.15}


def _scenarios(g1, tg):
    bear = max(0.0, g1 - 0.05)
    bull = min(G1_CAP, g1 + 0.03)
    return [{"name": "Disruption", "g1": 0.0, "g2": -0.02, "tg": 0.0, "p": PROBS["Disruption"],
             "oe_factor": 0.8, "oe_factor_reason": "addendum §5"},
            {"name": "Bear", "g1": round(bear, 4), "g2": round(bear * 0.6, 4), "tg": round(max(0.0, tg - 0.01), 4), "p": PROBS["Bear"]},
            {"name": "Base", "g1": round(g1, 4), "g2": round(g1 * 0.6, 4), "tg": tg, "p": PROBS["Base"]},
            {"name": "Bull", "g1": round(bull, 4), "g2": round(bull * 0.6, 4), "tg": tg, "p": PROBS["Bull"]}]


def r0_scenarios(op_cagr5, tg):
    return _scenarios(min(G1_CAP, max(0.0, op_cagr5 / 2)), tg)


def r1_driver_growth(segments, years):
    """segments: [{name, revenue_start, revenue_latest, profit_latest (optional)}], revenue_start being
    `years` years before the latest full year."""
    if not segments:
        raise ValueError("R1 needs at least one filed segment")
    for s in segments:
        if not (s.get("revenue_start") or 0) > 0 or not (s.get("revenue_latest") or 0) > 0:
            raise ValueError(f"segment {s.get('name')}: revenue_start and revenue_latest must be positive")
    profits = [s.get("profit_latest") for s in segments]
    if all(p is not None for p in profits) and sum(max(p, 0) for p in profits) > 0:
        raw, basis = [max(p, 0) for p in profits], "segment profit"
    else:
        raw, basis = [s["revenue_latest"] for s in segments], "segment revenue"
    total = sum(raw)
    rows, g = [], 0.0
    for s, w_raw in zip(segments, raw):
        cagr = (s["revenue_latest"] / s["revenue_start"]) ** (1 / years) - 1
        clipped = min(SEG_MAX, max(SEG_MIN, cagr))
        w = w_raw / total
        g += w * clipped
        rows.append({"name": s["name"], "weight": round(w, 4), "cagr": round(cagr, 4), "cagr_used": round(clipped, 4)})
    return {"g_driver": g, "weights_basis": basis, "segments": rows, "years": years}


def r1_g1(g_driver, op_cagr5):
    cap = min(G1_CAP, max(op_cagr5, 0.0) + HISTORY_SPREAD)
    return min(cap, max(0.0, g_driver))


def r1_scenarios(g1, tg):
    return _scenarios(g1, tg)
