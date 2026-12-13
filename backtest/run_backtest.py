#!/usr/bin/env python3
"""Point-in-time backtest: current method vs compounder track (intrinsic-value ADDENDUM 2026-12-10).

Two stages, kept apart so that no outcome can leak into a valuation:

  python3 run_backtest.py value  backtest_cases.json   # values every READY case, FREEZES results_<id>.json
  python3 run_backtest.py score  backtest_cases.json   # reads outcomes (entered after the freeze), scores,
                                                      # prints the scorecard and the adoption decision

Copy into ONE directory with validate_inputs.py, scenario_dcf.py and compounder_track.py.
Each READY case has a folder  <cases_dir>/<id>/  holding:
  inputs_<id>.json   the normal inputs file, built ONLY from documents published on or before as_of
  dcf_<id>.json      the normal scenario_dcf input; "validation": "validation_<id>.json"
The outcome (price at the end date, dividends, split factor) goes in outcomes.json, entered after
`value` has frozen the results — by a different agent where possible.
"""
import datetime as dt
import hashlib
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import validate_inputs as vi  # noqa: E402

MOS_REQUIRED = 25.0
FN_MARGIN = 0.03          # a "miss": no buy signal, realized return >= hurdle + 3 points
ADOPT = {"min_cases": 10, "min_traps": 4, "min_non_us": 2, "traps_gated_share": 0.6,
         "new_false_positives_max": 0, "miss_conversion_share": 0.5}


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def sha(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def pit_check(case, data):
    """Point-in-time: nothing in the inputs file may postdate the case's as_of date."""
    as_of, bad = dt.date.fromisoformat(case["as_of"]), []
    meta = data.get("meta", {})
    if meta.get("analysis_date") != case["as_of"]:
        bad.append(f"meta.analysis_date {meta.get('analysis_date')} must equal as_of {case['as_of']}")
    for s in data.get("sources", []):
        pub = s.get("published")
        if not pub:
            bad.append(f"source {s.get('id')}: 'published' date missing")
        elif dt.date.fromisoformat(pub) > as_of:
            bad.append(f"source {s.get('id')} published {pub}, after as_of")
    pdate = (data.get("price") or {}).get("date")
    if not pdate or dt.date.fromisoformat(pdate) > as_of:
        bad.append(f"price.date {pdate} missing or after as_of")
    cut = meta.get("moat_evidence_cutoff")
    if not cut:
        bad.append("meta.moat_evidence_cutoff missing: the moat and EQ scores may cite only evidence up to as_of")
    elif dt.date.fromisoformat(cut) > as_of:
        bad.append(f"meta.moat_evidence_cutoff {cut} after as_of")
    if meta.get("blind_scoring") is not True:
        bad.append("meta.blind_scoring must be true: moat and EQ scored by an agent not shown what happened after as_of")
    return bad


def run_json(args):
    p = subprocess.run([sys.executable, *args], capture_output=True, text=True, cwd=HERE)
    if p.returncode != 0:
        return None, (p.stderr or p.stdout).strip()[-600:]
    return json.loads(p.stdout), None


def value_r1(d, dpath):
    """R1 (addendum §5b): same inputs, scenarios from the driver-based growth rule. None if the case has none."""
    with open(dpath, encoding="utf-8") as fh:
        cfg = json.load(fh)
    if not cfg.get("scenarios_R1"):
        return None
    cfg = dict(cfg, scenarios=cfg["scenarios_R1"])
    tmp = os.path.join(d, "_dcf_r1.json")
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(cfg, fh)
    out, err = run_json(["scenario_dcf.py", tmp])
    if err:
        return {"error": err}
    return {"valued_at": now(), "growth": cfg.get("growth_R1"), "fair_value": out["fair_value"],
            "mos_pct": out["fair_value_mos_pct"], "implied_return_pct": out["implied_return_pct"],
            "signal": (out["fair_value_mos_pct"] or -999) >= MOS_REQUIRED}


def value_case(case, cases_dir):
    d = os.path.join(cases_dir, case["id"])
    ipath, dpath = os.path.join(d, f"inputs_{case['id']}.json"), os.path.join(d, f"dcf_{case['id']}.json")
    with open(ipath, encoding="utf-8") as fh:
        data = json.load(fh)
    res = {"id": case["id"], "role": case["role"], "as_of": case["as_of"], "frozen_at": now(),
           "inputs_sha256": sha(ipath), "dcf_sha256": sha(dpath)}
    bad = pit_check(case, data)
    if bad:
        res.update(error="point-in-time check failed", details=bad)
        return res
    data["meta"]["compounder_candidate"] = True
    v = vi.validate(data, "final")
    v["inputs_file"], v["inputs_sha256"] = os.path.basename(ipath), sha(ipath)
    with open(os.path.join(d, f"validation_{case['id']}.json"), "w", encoding="utf-8") as fh:
        json.dump(v, fh, indent=2, ensure_ascii=False)
    res["data_status"] = v["status"]
    res["eligibility"] = v["derived"]["compounder"]
    if v["status"] == "UNRESOLVED":
        res.update(error="data UNRESOLVED", details=v["conflicts"])
        return res
    cur, err = run_json(["scenario_dcf.py", dpath])
    if err:
        res.update(error="scenario_dcf failed", details=[err])
        return res
    add = 10.0 if v["status"] == "QUALIFIED" else 0.0
    r1 = value_r1(d, dpath)
    if r1 is not None:
        if r1.get("signal") is not None:
            r1["signal"] = (r1["mos_pct"] or -999) >= MOS_REQUIRED + add
        res["r1"] = r1
    res["discount_rate"] = cur["discount_rate"]
    # Growth-premium cap G (addendum 2026-12-11 S1, registered 2026-12-12): price / zero-growth value, recorded at the
    # freeze. Zero-growth value = (owner earnings / full r - net debt + bridge) / shares, scenario_dcf's
    # zero_growth_oe_value; None when that value is not positive.
    zgv, pps = cur.get("zero_growth_oe_value"), cur.get("price_per_share")
    res["zero_growth"] = {"value": zgv, "price_per_share": pps,
                          "multiple": round(pps / zgv, 4) if zgv and zgv > 0 and pps else None}
    res["current"] = {"fair_value": cur["fair_value"], "mos_pct": cur["fair_value_mos_pct"],
                      "implied_return_pct": cur["implied_return_pct"],
                      "signal": (cur["fair_value_mos_pct"] or -999) >= MOS_REQUIRED + add}
    if res["eligibility"] and res["eligibility"]["eligible"]:
        trk, err = run_json(["compounder_track.py", dpath])
        if err:
            res.update(error="compounder_track failed", details=[err])
            return res
        t = trk["compounder_track"]
        res["track"] = {"eligible": True, "cap_years": t["cap_years"], "fair_value": t["fair_value"],
                        "mos_pct": t["fair_value_mos_pct"], "implied_return_pct": t["implied_return_pct"],
                        "signal": t["signals"]["buy_by_mos"] or t["signals"]["accumulate_by_return"],
                        "signal_kind": ("BUY" if t["signals"]["buy_by_mos"] else
                                        "ACCUMULATE" if t["signals"]["accumulate_by_return"] else None),
                        "step_table": trk["step_table"]}
    else:
        res["track"] = {"eligible": False, "signal": res["current"]["signal"],
                        "gated_by": (res["eligibility"] or {}).get("failed", [])}
    return res


def end_price(case_outcome):
    """price_end_equivalent when present and numeric, else price_end.

    price_end_equivalent = the end-date close plus, per current share, the end-date value of any
    shares distributed to holders (spin-offs, class distributions). It is on the same per-share basis
    as price_end, so split_factor still applies. Spin-off value must not also sit in dividends_per_share.
    """
    pee = case_outcome.get("price_end_equivalent")
    if isinstance(pee, (int, float)) and not isinstance(pee, bool) and pee == pee and pee not in (float("inf"), float("-inf")):
        return pee
    return case_outcome["price_end"]


def realized_cagr(case_outcome, price_as_of):
    o = case_outcome
    years = (dt.date.fromisoformat(o["end_date"]) - dt.date.fromisoformat(o["start_date"])).days / 365.25
    end_value = (end_price(o) + o.get("dividends_per_share", 0.0)) * o.get("split_factor", 1.0)
    return (end_value / price_as_of) ** (1 / years) - 1, years


def classify(signal, cagr, hurdle):
    if signal:
        return "TP" if cagr >= hurdle else "FP"
    return "FN" if cagr >= hurdle + FN_MARGIN else "TN"


def score(cases, cases_dir, outcomes):
    rows, notes = [], []
    for c in cases:
        if c.get("status") != "READY":
            continue
        rpath = os.path.join(cases_dir, c["id"], f"results_{c['id']}.json")
        if not os.path.exists(rpath):
            notes.append(f"{c['id']}: not valued (run `value` first)")
            continue
        with open(rpath, encoding="utf-8") as fh:
            res = json.load(fh)
        if res.get("error"):
            notes.append(f"{c['id']}: {res['error']}")
            continue
        o = outcomes.get(c["id"])
        if not o:
            notes.append(f"{c['id']}: no outcome entered")
            continue
        try:
            after = dt.datetime.fromisoformat(o.get("entered_at", "")) > dt.datetime.fromisoformat(res["frozen_at"])
        except ValueError:
            after = False      # unparseable time: treated as not proven to follow the freeze
        if not after:
            notes.append(f"{c['id']}: outcome entered_at {o.get('entered_at')} is not after the freeze "
                         f"{res['frozen_at']} — rejected")
            continue
        cagr, yrs = realized_cagr(o, o["price_start"])
        h = res["discount_rate"]
        r1 = res.get("r1") or {}
        r1_counted = bool(r1.get("valued_at")) and dt.datetime.fromisoformat(r1["valued_at"]) < dt.datetime.fromisoformat(o["entered_at"])
        rows.append({"id": c["id"], "role": c["role"], "non_us": c.get("non_us", False), "years": round(yrs, 1),
                     "r1": classify(r1["signal"], cagr, h) if "signal" in r1 else None, "r1_counted": r1_counted,
                     "r1_mos": r1.get("mos_pct"),
                     "cagr_pct": round(cagr * 100, 1), "hurdle_pct": round(h * 100, 1),
                     "eligible": res["track"]["eligible"],
                     "current": classify(res["current"]["signal"], cagr, h),
                     "track": classify(res["track"]["signal"], cagr, h),
                     "cur_mos": res["current"]["mos_pct"], "trk_mos": res["track"].get("mos_pct"),
                     "trk_ir": res["track"].get("implied_return_pct"), "cap": res["track"].get("cap_years"),
                     "frozen_at": res["frozen_at"], "zg_mult": (res.get("zero_growth") or {}).get("multiple")})
    return rows, notes


def decide(rows):
    traps = [r for r in rows if r["role"] == "trap"]
    checks = []
    checks.append(("A1 sample", len(rows) >= ADOPT["min_cases"] and len(traps) >= ADOPT["min_traps"]
                   and sum(r["non_us"] for r in rows) >= ADOPT["min_non_us"],
                   f"{len(rows)} scored cases (need {ADOPT['min_cases']}), {len(traps)} traps (need "
                   f"{ADOPT['min_traps']}), {sum(r['non_us'] for r in rows)} non-US (need {ADOPT['min_non_us']})"))
    gated = sum(not r["eligible"] for r in traps)
    checks.append(("A2 the gate does the work", bool(traps) and gated >= ADOPT["traps_gated_share"] * len(traps),
                   f"{gated} of {len(traps)} traps fail eligibility (need >= {ADOPT['traps_gated_share']:.0%})"))
    new_fp = [r["id"] for r in rows if r["track"] == "FP" and r["current"] != "FP"]
    checks.append(("A3 no new false positive", len(new_fp) <= ADOPT["new_false_positives_max"],
                   f"new false positives: {new_fp or 'none'}"))
    misses = [r for r in rows if r["current"] == "FN"]
    fixed = [r["id"] for r in misses if r["track"] == "TP"]
    checks.append(("A4 recovers misses", bool(misses) and len(fixed) >= ADOPT["miss_conversion_share"] * len(misses),
                   f"current-method misses {len(misses)}, recovered by the track {len(fixed)} {fixed} "
                   f"(need >= {ADOPT['miss_conversion_share']:.0%})"))
    verdict = "ADOPT (recommend to Mike)" if all(c[1] for c in checks) else "DO NOT ADOPT — revise or keep in shadow"
    return verdict, checks


def decide_r1(rows):
    """Adoption test for the R1 growth rule against R0, on cases valued under R1 BEFORE their outcome existed."""
    cnt = [r for r in rows if r["r1"] and r["r1_counted"]]
    traps = [r for r in cnt if r["role"] == "trap"]
    new_fp = [r["id"] for r in cnt if r["r1"] == "FP" and r["current"] != "FP"]
    misses = [r for r in cnt if r["current"] == "FN"]
    fixed = [r["id"] for r in misses if r["r1"] == "TP"]
    checks = [("B1 sample (R1 valued before outcome)", len(cnt) >= 8 and len(traps) >= 3,
               f"{len(cnt)} counted cases (need 8), {len(traps)} traps (need 3)"),
              ("B2 no new false positive", not new_fp, f"new false positives under R1: {new_fp or 'none'}"),
              ("B3 recovers misses", bool(misses) and len(fixed) >= 0.5 * len(misses),
               f"R0 misses among counted cases {len(misses)}, recovered by R1 {len(fixed)} {fixed}")]
    return ("ADOPT R1 (recommend to Mike)" if all(c[1] for c in checks) else "R1 NOT YET SHOWN — keep testing"), checks


S1_REGISTERED = "2026-12-11T10:59:01+00:00"   # S1 written down (addendum 2026-12-11) before any of its counted cases was frozen
S1_KS = (2, 3, 4)
# Adoption bar (Mike, 2026-12-13, before any further case was registered): a k (or k, m) chosen by the selection rule
# stays PROVISIONAL until the counted eligible cases include at least three winners and at least three traps, so one
# case cannot decide k. The selection rule itself is unchanged.
BAR_REGISTERED = "2026-12-13T02:55:44+00:00"
BAR = {"min_winners": 3, "min_traps": 3}


def adoption_bar(counted):
    """counted: (id, role, class) tuples of counted eligible cases. Returns (met, text)."""
    w = sum(1 for _, role, _ in counted if role == "winner")
    t = sum(1 for _, role, _ in counted if role == "trap")
    met = w >= BAR["min_winners"] and t >= BAR["min_traps"]
    return met, (f"adoption bar {'met' if met else 'not met'}: counted eligible winners {w}/{BAR['min_winners']}, "
                 f"eligible traps {t}/{BAR['min_traps']}")


def decide_s1(rows, cases_dir):
    """S1 starter signal: D12-eligible, VERIFIED, track implied return >= r - k. Counted only on cases frozen after
    S1_REGISTERED (V-2017 and 600519-2017 are shown as post-registration diagnostics). Selection rule fixed in advance:
    the largest k with zero false positives among counted cases and >= half of counted eligible winners signalling."""
    out, best, counted = [], None, []
    for k in S1_KS:
        cnt, diag = [], []
        for r in rows:
            if not r["eligible"] or r["trk_ir"] is None:
                continue
            with open(os.path.join(cases_dir, r["id"], f"results_{r['id']}.json"), encoding="utf-8") as fh:
                frozen = json.load(fh)["frozen_at"]
            sig = r["trk_ir"] >= r["hurdle_pct"] - k
            cls = ("TP" if r["cagr_pct"] >= r["hurdle_pct"] else "FP") if sig else (
                "FN" if r["cagr_pct"] >= r["hurdle_pct"] + FN_MARGIN * 100 else "TN")
            (cnt if dt.datetime.fromisoformat(frozen) > dt.datetime.fromisoformat(S1_REGISTERED) else diag).append((r["id"], r["role"], cls))
        fp = [i for i, _, c in cnt if c == "FP"]
        winners = [x for x in cnt if x[1] == "winner"]
        caught = [i for i, role, c in winners if c == "TP"]
        ok = not fp and bool(winners) and len(caught) >= 0.5 * len(winners)
        if ok:
            best = k
        counted = cnt
        out.append((k, ok, f"counted {len(cnt)} eligible cases: {cnt}; false positives {fp or 'none'}; winners caught "
                            f"{len(caught)}/{len(winners)}; post-registration diagnostics (not counted): {diag}"))
    met, bar = adoption_bar(counted)
    if best is None:
        verdict = "S1 NOT SHOWN — no k meets both conditions"
    elif met:
        verdict = f"S1 at k = {best} meets the selection rule and the {bar} — recommend to Mike once >= 2 further unvalued cases hold"
    else:
        verdict = f"S1 PROVISIONAL at k = {best}; {bar} (and needs >= 2 further unvalued cases to confirm)"
    return verdict, out


G_REGISTERED = "2026-12-12T17:28:49+00:00"   # growth-premium cap G written down (addendum S1 §G) before any counted case
G_MS = (2.0, 2.5, 3.0)


def s1g_signal(r, k, m):
    """S1 with the growth-premium cap: eligible, track implied return >= r - k, and price <= m x zero-growth value."""
    return (bool(r["eligible"]) and r["trk_ir"] is not None and r["trk_ir"] >= r["hurdle_pct"] - k
            and r.get("zg_mult") is not None and r["zg_mult"] <= m)


def decide_s1g(rows):
    """S1 + G on cases frozen after G_REGISTERED with the multiple recorded at the freeze. Selection rule fixed at
    registration: a pair (k, m) passes with zero false positives among counted cases and >= half of the counted
    eligible winners signalling; choose the largest k that passes with some m, then the largest m at that k.
    S1 alone (no cap) is printed on the same cases so the cap's effect can be seen."""
    cnt = [r for r in rows if r["eligible"] and r.get("frozen_at")
           and dt.datetime.fromisoformat(r["frozen_at"]) > dt.datetime.fromisoformat(G_REGISTERED)]
    ref = [(r["id"], r.get("zg_mult")) for r in rows if r["eligible"] and r not in cnt]
    missing = [r["id"] for r in cnt if r.get("zg_mult") is None]

    def cls(r, sig):
        if sig:
            return "TP" if r["cagr_pct"] >= r["hurdle_pct"] else "FP"
        return "FN" if r["cagr_pct"] >= r["hurdle_pct"] + FN_MARGIN * 100 else "TN"

    def check(sig_fn):
        res = [(r["id"], r["role"], cls(r, sig_fn(r))) for r in cnt]
        fp = [i for i, _, c in res if c == "FP"]
        winners = [x for x in res if x[1] == "winner"]
        caught = [i for i, _, c in winners if c == "TP"]
        return not fp and bool(winners) and len(caught) >= 0.5 * len(winners), res, fp, caught, winners

    out, best = [], None
    for k in S1_KS:
        ok0, res0, fp0, _, _ = check(lambda r: s1g_signal(r, k, float("inf")))
        out.append((f"S1 alone k={k}", ok0, f"{res0}; false positives {fp0 or 'none'}"))
        for m in G_MS:
            ok, res, fp, caught, winners = check(lambda r: s1g_signal(r, k, m))
            out.append((f"S1+G k={k} m={m}", ok, f"{res}; false positives {fp or 'none'}; winners caught "
                                                  f"{len(caught)}/{len(winners)}"))
            if ok and (best is None or (k, m) > best):
                best = (k, m)
    note = (f"counted {len(cnt)} eligible cases frozen after {G_REGISTERED}"
            + (f"; multiple not recorded at freeze for {missing} (no signal)" if missing else "")
            + f"; reference only, not counted (frozen before G; multiples in the addendum's G table): {ref}")
    met, bar = adoption_bar([(r["id"], r["role"], None) for r in cnt])
    if not best:
        verdict = "S1+G NOT SHOWN — no (k, m) meets both conditions"
    elif met:
        verdict = (f"S1+G at k = {best[0]}, m = {best[1]} meets the selection rule and the {bar} — recommend to Mike "
                   "once >= 2 further unvalued cases hold")
    else:
        verdict = f"S1+G PROVISIONAL at k = {best[0]}, m = {best[1]}; {bar} (and needs >= 2 further unvalued cases to confirm)"
    return verdict, out, note


def table(rows):
    out = ["| Case | Role | Yrs | Realized CAGR | Hurdle | Eligible (CAP) | Current MoS | Track MoS / IR | Current | Track | R1 MoS | R1 |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {r['id']} | {r['role']} | {r['years']} | {r['cagr_pct']}% | {r['hurdle_pct']}% | "
                   f"{'yes (' + str(r['cap']) + ')' if r['eligible'] else 'no'} | {r['cur_mos']}% | "
                   f"{'' if r['trk_mos'] is None else str(r['trk_mos']) + '% / ' + str(r['trk_ir']) + '%'} | "
                   f"{r['current']} | {r['track']} | {'' if r['r1_mos'] is None else str(r['r1_mos']) + '%'} | "
                   f"{'' if not r['r1'] else r['r1'] + ('' if r['r1_counted'] else ' (post-outcome, not counted)')} |")
    return "\n".join(out)


def load_outcomes(manifest, m):
    """The outcomes file named in the manifest; {} when none exists yet. Keys starting with '_' are metadata."""
    opath = os.path.join(os.path.dirname(manifest), m.get("outcomes_file", "outcomes.json"))
    if not os.path.exists(opath):
        return {}
    with open(opath, encoding="utf-8") as fh:
        return {k: v for k, v in json.load(fh).items() if not k.startswith("_")}


def main():
    # --refreeze must name its cases (--refreeze=JNJ-2004 or --refreeze=A,B). A bare --refreeze re-valued every case
    # on 2026-12-12 and overwrote all 19 freeze times; it is refused, and so is any named case with an outcome.
    flags = [a for a in sys.argv[1:] if a.startswith("--refreeze")]
    args = [a for a in sys.argv if not a.startswith("--refreeze")]
    refreeze_ids = set()
    for f in flags:
        if not f.startswith("--refreeze=") or not f.split("=", 1)[1].strip():
            sys.exit("--refreeze must name the cases to re-value, e.g. --refreeze=JNJ-2004 (a bare --refreeze is refused)")
        refreeze_ids |= {x.strip() for x in f.split("=", 1)[1].split(",") if x.strip()}
    if len(args) != 3 or args[1] not in ("value", "value-r1", "score") or (refreeze_ids and args[1] != "value"):
        sys.exit(__doc__)
    sys.argv = args
    manifest = os.path.abspath(sys.argv[2])
    with open(manifest, encoding="utf-8") as fh:
        m = json.load(fh)
    cases_dir = os.path.join(os.path.dirname(manifest), m.get("cases_dir", "cases"))
    ready = [c for c in m["cases"] if c.get("status") == "READY"]
    if sys.argv[1] == "value-r1":
        for c in ready:
            d = os.path.join(cases_dir, c["id"])
            rpath = os.path.join(d, f"results_{c['id']}.json")
            if not os.path.exists(rpath):
                continue
            with open(rpath, encoding="utf-8") as fh:
                res = json.load(fh)
            if res.get("r1"):
                print(f"  {c['id']}: R1 already recorded at {res['r1'].get('valued_at')} — skipped")
                continue
            r1 = value_r1(d, os.path.join(d, f"dcf_{c['id']}.json"))
            if r1 is None:
                print(f"  {c['id']}: no scenarios_R1 in the dcf file")
                continue
            res["r1"] = r1
            with open(rpath, "w", encoding="utf-8") as fh:
                json.dump(res, fh, indent=2, ensure_ascii=False)
            print(f"  {c['id']}: R1 recorded {r1.get('valued_at')} signal {r1.get('signal')}")
        return
    if sys.argv[1] == "value":
        print(f"{len(ready)} READY of {len(m['cases'])} cases")
        if refreeze_ids:
            known = {c["id"] for c in ready}
            unknown = sorted(refreeze_ids - known)
            if unknown:
                sys.exit(f"--refreeze names cases that are not READY in the manifest: {unknown}")
            have = sorted(refreeze_ids & set(load_outcomes(manifest, m)))
            if have:
                sys.exit(f"--refreeze refused: {have} already have an outcome; a freeze after its outcome is never allowed")
        for c in ready:
            rpath = os.path.join(cases_dir, c["id"], f"results_{c['id']}.json")
            if os.path.exists(rpath) and c["id"] not in refreeze_ids:
                # A freeze is never overwritten: re-valuing would move frozen_at past an outcome already entered.
                print(f"  {c['id']}: already frozen — skipped (use --refreeze=<ID> only before its outcome exists)")
                continue
            res = value_case(c, cases_dir)
            with open(os.path.join(cases_dir, c["id"], f"results_{c['id']}.json"), "w", encoding="utf-8") as fh:
                json.dump(res, fh, indent=2, ensure_ascii=False)
            print(f"  {c['id']}: " + (f"ERROR {res['error']}: {res.get('details')}" if res.get("error") else
                  f"{res['data_status']}, eligible {res['track']['eligible']}, current signal {res['current']['signal']}, "
                  f"track signal {res['track']['signal']} — frozen {res['frozen_at']}"))
        return
    outcomes = load_outcomes(manifest, m)
    rows, notes = score(m["cases"], cases_dir, outcomes)
    print(table(rows))
    for n in notes:
        print(f"- {n}")
    verdict, checks = decide(rows)
    print()
    for name, ok, text in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}: {text}")
    print(f"\nDECISION (compounder track): {verdict}")
    v1, c1 = decide_r1(rows)
    print()
    for name, ok, text in c1:
        print(f"{'PASS' if ok else 'FAIL'}  {name}: {text}")
    print(f"\nDECISION (R1 growth rule): {v1}")
    v2, c2 = decide_s1(rows, cases_dir)
    print()
    for k, ok, text in c2:
        print(f"{'PASS' if ok else 'FAIL'}  S1 k={k}: {text}")
    print(f"\nDECISION (S1 starter signal): {v2}")
    v3, c3, n3 = decide_s1g(rows)
    print()
    for name, ok, text in c3:
        print(f"{'PASS' if ok else 'FAIL'}  {name}: {text}")
    print(f"- {n3}")
    print(f"\nDECISION (S1 + growth-premium cap G): {v3}")


if __name__ == "__main__":
    main()
