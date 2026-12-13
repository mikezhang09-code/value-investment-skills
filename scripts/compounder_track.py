#!/usr/bin/env python3
"""Compounder track — intrinsic-value ADDENDUM 2026-12-10 (PROPOSED, shadow mode).

For a business that passes the eligibility gate (validate_inputs.py check D12), value the same
scenarios with three changes and print them BESIDE the current method:

  C1  Competitive-advantage period (CAP): the explicit forecast runs CAP years, 10-20, set by how
      many consecutive filed years organic ROIC has exceeded the hurdle + 5 points ("Lindy" rule:
      assume the advantage lasts as long ahead as it has demonstrably lasted, never beyond 20).
      Years 1-10 are the current method's; from year 11 growth fades in a straight line from g2 to
      terminal growth, and RONIC from the years 1-10 figure to the terminal RONIC, both reached in
      year CAP. Terminal growth cap, terminal RONIC cap (r + 4 for wide) and the discount rate are
      unchanged.
  C2  Fair value = the probability-weighted value (not the lower of Base and weighted), allowed only
      with Bull probability <= 20% and every g1 <= 15%.
  C3  A second buy signal: implied return at the current price (Base, CAP path) >= r + 2 points
      qualifies for ACCUMULATE. BUY still needs the full margin of safety on the track's fair value.

Everything else is the current method: operating owner earnings, stock compensation expensed, growth
charged at g / RONIC, the data gate, the currency rate table and Step 3b.

STATUS: SHADOW. Until the backtest adoption criteria (addendum §5) pass, no figure printed
here may move a verdict, conviction, fair value or entry zone. Reports print it as a cross-check.

Usage (same input file as scenario_dcf.py; copy this file into the same directory):
  python3 compounder_track.py input.json                  # validated: needs D12 eligible in the validation file
  python3 compounder_track.py input.json --illustrative   # sweeps/backtests: needs "compounder": {"cap_years": N}
"""
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenario_dcf as sd  # noqa: E402

ADDENDUM = "intrinsic-value ADDENDUM 2026-12-10 (compounder track)"
STATUS = ("SHADOW — PROPOSED 2026-12-10: printed beside the current method; may not move a verdict, "
          "conviction, fair value or entry zone until the backtest adoption criteria pass")
CAP_MIN, CAP_MAX = 10, 20
EXCESS = 0.05            # organic ROIC must beat the currency hurdle by 5 points
MOAT_MIN, TREND_MIN, EQ_MIN = 24, 3, 28
BULL_P_MAX, G1_MAX = 0.20, 0.15
RETURN_PREMIUM = 0.02    # implied return >= r + 2 points -> ACCUMULATE signal
MOS_REQUIRED = 25.0


# ---------------------------------------------------------------- valuation arithmetic

def fade_path(g1, g2, tg, ronic, tronic, cap):
    """(growth, RONIC) for years 1..cap. Years 1-5 g1, 6-10 g2 (current method); years 11..cap fade
    linearly to (tg, terminal RONIC), reached exactly in year cap."""
    if not CAP_MIN <= cap <= CAP_MAX:
        raise ValueError(f"cap {cap} outside {CAP_MIN}-{CAP_MAX}")
    path = []
    for y in range(1, cap + 1):
        if y <= 5:
            path.append((g1, ronic))
        elif y <= 10:
            path.append((g2, ronic))
        else:
            w = (y - 10) / (cap - 10)
            path.append((g2 + (tg - g2) * w, ronic + (tronic - ronic) * w))
    return path


def enterprise_parts_cap(oe, g1, g2, tg, r, ronic, tronic, cap=10):
    """PV of the explicit years and of the terminal value. cap = 10 reproduces sd.enterprise_parts."""
    if r <= tg:
        raise ValueError(f"discount rate {r} must exceed terminal growth {tg}")
    pv, cash = 0.0, oe
    for year, (g, ro) in enumerate(fade_path(g1, g2, tg, ronic, tronic, cap), start=1):
        cash *= 1 + g
        pv += cash * (1 - max(g, 0.0) / ro) / (1 + r) ** year
    terminal = cash * (1 + tg) * (1 - max(tg, 0.0) / tronic) / (r - tg) / (1 + r) ** cap
    return pv, terminal


def value_ps(oe, s, r, ronic, tronic, nd, bridge, sh, cap):
    pv, tv = enterprise_parts_cap(oe * s.get("oe_factor", 1.0), s["g1"], s["g2"], s["tg"], s.get("r", r),
                                  s.get("ronic", ronic), tronic, cap)
    return (pv + tv - nd + bridge) / sh, pv, tv


def solve_return(oe, s, px, ronic, tronic, nd, bridge, sh, cap, hi=0.60):
    """Discount rate at which the scenario's cash flows equal the price (IRR); None if outside range."""
    lo = s["tg"] + 0.002
    f = lambda r: value_ps(oe, s, r, ronic, tronic, nd, bridge, sh, cap)[0] - px
    if f(lo) < 0 or f(hi) > 0:
        return None
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


# ---------------------------------------------------------------- eligibility (used by validate_inputs D12)

def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def _date(s):
    try:
        return dt.date.fromisoformat(str(s))
    except ValueError:
        return None


def eligibility(data, usable, status):
    """Gate E1-E8. Every input is read from the inputs file; anything missing fails closed."""
    meta = data.get("meta", {})
    failed, passed = [], []
    ok = lambda cid, cond, text: (passed if cond else failed).append(f"{cid} {text}")

    # E1 moat: wide on the /30 card, not falling, scored before the valuation date
    ms, mt = meta.get("moat_score"), meta.get("moat_trend")
    # A live run scores the moat before valuing; a backtest scores it today on evidence up to as_of,
    # so the evidence cutoff, when given, is the date that must not postdate the analysis.
    scored = _date(meta.get("moat_evidence_cutoff") or meta.get("moat_scored_on"))
    adate = _date(meta.get("analysis_date"))
    ok("E1", _num(ms) and ms >= MOAT_MIN and _num(mt) and mt >= TREND_MIN and scored and adate and scored <= adate,
       f"moat {ms}/30 (need >= {MOAT_MIN}), trend {mt}/5 (need >= {TREND_MIN}), scored on evidence to "
       f"{meta.get('moat_evidence_cutoff') or meta.get('moat_scored_on')}, on or before analysis date {meta.get('analysis_date')}")

    ccy = str(meta.get("cash_flow_currency") or meta.get("currency") or "").upper()
    base_r = sd.RATE_TABLE.get(ccy, (None, None))[0]
    hurdle = None if base_r is None else base_r + EXCESS
    rates = [c["tax_rate"] for c in (data.get("owner_earnings") or {}).get("components", {}).values()
             if _num(c.get("tax_rate"))]
    t = sum(rates) / len(rates) if rates else None
    years = sorted((y for y in data.get("statements", {}).get("years", []) if y.get("fy") in usable),
                   key=lambda y: str(y.get("period_end", y.get("fy"))))
    # Operating profit on the valuation's basis: the statement line less any non-operating items booked in it
    # (statements.years[].non_operating, e.g. "other gains, net" and interest income), and, for years before stock
    # options were expensed, the pre-tax option cost (OC-2, adopted 2026-12-13): statements.years[] or the owner-
    # earnings component for that year carries option_cost_after_tax.
    comps = (data.get("owner_earnings") or {}).get("components") or {}
    def oc(y):
        at = y.get("option_cost_after_tax")
        if not _num(at):
            at = (comps.get(y.get("fy")) or {}).get("option_cost_after_tax")
        return at / (1 - t) if _num(at) and t is not None and t < 1 else 0.0
    op = lambda y: y["op_profit"] - (y.get("non_operating") or 0) - oc(y)
    rows = [y for y in years if _num(y.get("op_profit")) and _num(y.get("invested_capital_organic"))]
    # Amendment 2026-12-10 (Tencent pilot, before any valuation or outcome): organic capital at or below zero
    # means counterparties fund the operations (deferred revenue, payables). With positive NOPAT the return is
    # not meaningful but unbounded, so the year passes; it is recorded as "n/m".
    def year_roic(y):
        nopat, ic = op(y) * (1 - t), y["invested_capital_organic"]
        if nopat <= 0:
            return round(nopat / ic, 4) if ic > 0 else -1.0
        return "n/m" if ic <= 0 else round(nopat / ic, 4)
    roic = {y["fy"]: year_roic(y) for y in rows} if t is not None else {}
    meets = lambda fy: roic[fy] == "n/m" or roic[fy] >= hurdle
    last10 = rows[-10:]

    # E2 returns persistence: >= 10 years of organic capital, ROIC >= hurdle in >= 8 of the last 10
    if hurdle is None or t is None or len(last10) < 10:
        ok("E2", False, f"needs 10 usable years with invested_capital_organic (has {len(rows)}), a known cash-flow "
                        f"currency ({ccy or 'none'}) and a tax rate")
        streak = 0
    else:
        hits = sum(meets(y["fy"]) for y in last10)
        nm = sum(roic[y["fy"]] == "n/m" for y in last10)
        ok("E2", hits >= 8, f"organic ROIC >= {hurdle:.1%} ({ccy} base {base_r:.1%} + {EXCESS:.0%}) in {hits} of the last 10 years "
                            f"(need 8; {nm} with organic capital <= 0 and positive NOPAT, counted as met)")
        streak = 0
        for y in reversed(rows):
            if meets(y["fy"]):
                streak += 1
            else:
                break

    # E3 earnings stability over the last 10 years: no operating loss, at most one fall > 15%
    ops = [op(y) if _num(y.get("op_profit")) else None for y in years[-10:]]
    loss = any(not _num(o) or o <= 0 for o in ops)
    falls = sum(1 for a, b in zip(ops, ops[1:]) if _num(a) and _num(b) and a > 0 and b < a * 0.85)
    ok("E3", len(ops) >= 10 and not loss and falls <= 1,
       f"{len(ops)} years, operating loss year: {loss}, operating-profit falls > 15%: {falls} (max 1)")

    # E4 not cyclical (stated)
    ok("E4", meta.get("cyclical") is False, f"meta.cyclical = {meta.get('cyclical')} (must be stated false)")

    # E5 reinvestment proven: incremental organic ROIC over the last 10 years >= hurdle
    if hurdle is not None and t is not None and len(last10) >= 10:
        d_ic = last10[-1]["invested_capital_organic"] - last10[0]["invested_capital_organic"]
        d_nopat = (op(last10[-1]) - op(last10[0])) * (1 - t)
        if d_ic <= 0:   # profit growth that needed no net organic capital passes; no growth fails
            ok("E5", d_nopat > 0, f"incremental organic ROIC {last10[0]['fy']}-{last10[-1]['fy']}: NOPAT {d_nopat:+,.6g} "
                                  f"with organic capital {d_ic:+,.6g} — n/m; passes only if NOPAT grew")
        else:
            inc = d_nopat / d_ic
            ok("E5", inc >= hurdle, f"incremental organic ROIC {last10[0]['fy']}-{last10[-1]['fy']} = {inc:.1%} "
                                    f"(need >= {hurdle:.1%})")
    else:
        ok("E5", False, "incremental organic ROIC not computable (see E2)")

    # E6 earnings quality
    eq, fired = meta.get("eq_score"), meta.get("eq_gate_fired")
    ok("E6", _num(eq) and eq >= EQ_MIN and fired is False,
       f"EQ {eq}/40 (need >= {EQ_MIN}), Step 3.5 gate fired: {fired} (must be stated false)")

    # E7 self-funding: last 3 years free cash flow >= half of NOPAT, latest year positive
    tail = years[-3:]
    if len(tail) == 3 and t is not None and all(_num(y.get(k)) for y in tail for k in ("ocf", "capex", "op_profit")):
        fcf = sum(y["ocf"] - y["capex"] for y in tail)
        nopat = sum(op(y) * (1 - t) for y in tail)
        latest = tail[-1]["ocf"] - tail[-1]["capex"]
        ok("E7", nopat > 0 and fcf >= 0.5 * nopat and latest > 0,
           f"3-year free cash flow {fcf:,.6g} vs NOPAT {nopat:,.6g} ({fcf / nopat:.0%}, need >= 50%); latest year {latest:,.6g}"
           if nopat > 0 else "NOPAT not positive")
    else:
        ok("E7", False, "needs ocf, capex and op_profit for the last 3 years")

    # E8 data verified
    ok("E8", status == "VERIFIED", f"data status {status} (must be VERIFIED)")

    eligible = not failed
    cap = min(CAP_MAX, max(CAP_MIN, streak)) if eligible else None
    return {"eligible": eligible, "cap_years": cap, "roic_streak_years": streak,
            "hurdle": None if hurdle is None else round(hurdle, 4), "roic_by_year": roic,
            "passed": passed, "failed": failed, "addendum": ADDENDUM}


# ---------------------------------------------------------------- runner

def stop(msg):
    sys.exit(f"STOP: {msg}")


def main(path, illustrative=False):
    with open(path, encoding="utf-8") as fh:
        cfg = json.load(fh)
    warnings = []
    if cfg.get("treasury"):
        built, _ = sd.build_net_debt(cfg["treasury"])
        cfg["net_debt"] = built
    for k in ("owner_earnings", "net_debt", "diluted_shares", "price", "scenarios", "reinvestment"):
        if cfg.get(k) is None:
            stop(f"'{k}' is missing (same input file as scenario_dcf.py)")
    oe, nd, sh, price = cfg["owner_earnings"], cfg["net_debt"], cfg["diluted_shares"], cfg["price"]

    if illustrative:
        gate = {"status": "UNVALIDATED"}
        cap = (cfg.get("compounder") or {}).get("cap_years")
        if not isinstance(cap, int) or not CAP_MIN <= cap <= CAP_MAX:
            stop(f"--illustrative needs \"compounder\": {{\"cap_years\": {CAP_MIN}-{CAP_MAX}}} — the CAP a "
                 f"validated run would read from D12")
        warnings.append("UNVALIDATED: illustrative run; figures may not enter a report or the command center")
    else:
        gate = sd.check_validation(cfg, path)
        ref = cfg["validation"]
        vpath = ref if os.path.isabs(ref) else os.path.join(os.path.dirname(os.path.abspath(path)), ref)
        with open(vpath, encoding="utf-8") as fh:
            comp = (json.load(fh).get("derived") or {}).get("compounder")
        if not comp or not comp.get("eligible"):
            stop("not eligible for the compounder track (validation D12): " +
                 ("; ".join(comp.get("failed", [])) if comp else "meta.compounder_candidate not set"))
        cap = comp["cap_years"]
        if (cfg.get("compounder") or {}).get("cap_years") not in (None, cap):
            stop(f"compounder.cap_years is set by D12 ({cap}); do not type it on a validated run")

    ratio = cfg.get("ads_ratio")
    px = price / ratio if ratio else price
    ccy = cfg.get("currency", "USD").upper()
    if ccy not in sd.RATE_TABLE:
        stop(f"currency {ccy} not in the rate table")
    base_r, max_tg = sd.RATE_TABLE[ccy]
    if cfg.get("terminal_growth_cap") is not None:
        # Backtests value at the as-of date's yields, not today's table (addendum §5 mechanical inputs).
        if not cfg.get("terminal_growth_cap_reason"):
            stop("terminal_growth_cap needs terminal_growth_cap_reason (e.g. the as-of rate build)")
        max_tg = float(cfg["terminal_growth_cap"])
        warnings.append(f"terminal-growth cap {max_tg:.1%} from the input, not the {sd.RATE_TABLE_DATE} table: "
                        f"{cfg['terminal_growth_cap_reason']}")
    adj, parts = sd.risk_adjustment(cfg["risk"]) if cfg.get("risk") else (0.0, {})
    r = cfg.get("discount_rate", base_r + adj)
    if abs(r - (base_r + adj)) > 1e-9 and not cfg.get("discount_rate_reason"):
        warnings.append(f"discount_rate {r:.2%} is not the rule rate {base_r + adj:.2%} and has no reason")
    rv = cfg["reinvestment"]
    ronic, tronic = float(rv["ronic"]), float(rv["terminal_ronic"])
    moat = (cfg.get("risk") or {}).get("moat")
    tcap = r + {"wide": 0.04, "narrow": 0.02, "none": 0.0}.get(moat, 0.02)
    if tronic > tcap + 1e-9:
        stop(f"terminal_ronic {tronic:.1%} above the cap {tcap:.1%}: the track does not loosen the terminal")
    bridge = sum(b["amount"] for b in cfg.get("bridge") or [])

    scen = cfg["scenarios"]
    if abs(sum(s["p"] for s in scen) - 1) > 1e-6:
        stop("probabilities do not sum to 1")
    base = next((s for s in scen if s["name"].lower().startswith("base")), None)
    if base is None:
        stop("one scenario must be named 'Base'")
    bull_p = sum(s["p"] for s in scen if s["name"].lower().startswith("bull"))
    if bull_p > BULL_P_MAX + 1e-9:
        stop(f"Bull probability {bull_p:.0%} exceeds {BULL_P_MAX:.0%}: the weighted fair value may not rest on a heavier bull case")
    for s in scen:
        if s["g1"] > G1_MAX + 1e-9:
            stop(f"scenario '{s['name']}' g1 {s['g1']:.1%} above the {G1_MAX:.0%} cap")
        if s["tg"] > max_tg + 1e-9:
            stop(f"scenario '{s['name']}' terminal growth {s['tg']:.1%} above the {ccy} cap {max_tg:.1%}")
        if "r" in s:
            stop(f"scenario '{s['name']}' overrides r: one rate across all scenarios")

    def run(c):
        rows, w = [], 0.0
        for s in scen:
            v, pv, tv = value_ps(oe, s, r, ronic, tronic, nd, bridge, sh, c)
            w += v * s["p"]
            rows.append({"name": s["name"], "p": s["p"], "value_per_share": round(v, 2), "mos_pct": sd.mos_pct(v, px),
                         "terminal_value_share_pct": round(tv / (pv + tv) * 100, 1) if pv + tv > 0 else None})
        b = next(x["value_per_share"] for x in rows if x["name"] == base["name"])
        ir = solve_return(oe, base, px, base.get("ronic", ronic), tronic, nd, bridge, sh, c)
        return rows, round(w, 2), b, ir

    c_rows, c_w, c_b, c_ir = run(10)
    t_rows, t_w, t_b, t_ir = run(cap)
    c_fv = min(c_b, c_w)
    t_lower = min(t_b, t_w)
    req = MOS_REQUIRED
    out = {
        "ticker": cfg.get("ticker"), "status": STATUS, "addendum": ADDENDUM, "data_gate": gate.get("status"),
        "price_per_share": round(px, 6), "currency": ccy, "discount_rate": r,
        "rate_build": {"currency_base": base_r, "risk": parts},
        "reinvestment": {"ronic": ronic, "terminal_ronic": tronic},
        "current_method": {"horizon_years": 10, "scenarios": c_rows, "weighted_iv": c_w, "base": c_b,
                           "fair_value": c_fv, "fair_value_basis": "lower of Base and probability-weighted",
                           "fair_value_mos_pct": sd.mos_pct(c_fv, px),
                           "implied_return_pct": None if c_ir is None else round(c_ir * 100, 2)},
        "compounder_track": {
            "cap_years": cap, "scenarios": t_rows, "weighted_iv": t_w, "base": t_b,
            "fair_value": t_w, "fair_value_basis": "probability-weighted",
            "lower_of_on_cap_path": t_lower, "fair_value_mos_pct": sd.mos_pct(t_w, px),
            "implied_return_pct": None if t_ir is None else round(t_ir * 100, 2),
            "signals": {
                "buy_by_mos": (sd.mos_pct(t_w, px) or -999) >= req,
                "accumulate_by_return": t_ir is not None and t_ir >= r + RETURN_PREMIUM,
                "required_mos_pct": req, "required_return_pct": round((r + RETURN_PREMIUM) * 100, 2),
                "current_method_buy_by_mos": (sd.mos_pct(c_fv, px) or -999) >= req},
        },
        "step_table": [
            {"step": "current method (10 years, lower-of)", "fair_value": c_fv},
            {"step": f"+ C1 advantage period {cap} years (lower-of kept)", "fair_value": t_lower,
             "change": round(t_lower - c_fv, 2)},
            {"step": "+ C2 probability-weighted fair value", "fair_value": t_w, "change": round(t_w - t_lower, 2)},
        ],
        "warnings": warnings,
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--illustrative"]
    if len(args) != 1:
        sys.exit(__doc__)
    main(args[0], illustrative="--illustrative" in sys.argv)
