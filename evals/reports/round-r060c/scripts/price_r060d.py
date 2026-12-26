#!/usr/bin/env python3
"""price_r060d.py [--runs DIR] [--stop-rule FILE]: round r060d's one step, the RT 13 probe, priced from round r060c's own
records (manifest-r060d.md section 4), offline: it calls no model and spends nothing. Written for round r060d in place of
round r060c's price_r060c.py (the release's eight steps, kept unchanged as the record in ldf/score-r060c).

The step: probe-quality, resume-tailor fixture 13 x5 on Sonnet and x5 on Opus through Tuesday (10 runs, two Sonnet
graders each). The cost basis is read here, from round r060c's rel-sonnet and rel-opus part-10 records (--runs, default
/var/tmp/tuesday-measure/r060c/runs, only read):
  - a run's sessions: every <stem>.meta.json's invocations, each one's result modelUsage costUSD (every model the
    session used);
  - its graders: every <stem>.grade-<n>.json's model_usage costUSD;
  - a fixture's per-run cost: the two, summed over its runs in the part, over its runs.
In round r060c RT 13 refused to draft, so its runs were cheap; a drafting RT 13 is priced at round r060c's dearest
writing case (resume-tailor 8 to 17 on each model), which must be RT 15 on both (otherwise a difference, exit 1). The
price: per model 5 runs x RT 15's per-run cost, plus a twentieth for re-runs, at the plan's dollars a point (Sonnet
396.53 / 16 = $24.78, Opus 478.88 / 13 = $36.84, as round r060c recorded its steps: lib/step_cost.py
FIXTURE_DOLLARS_A_POINT). The estimate is the points rounded up to the hundredth; the high the points x 1.25, rounded up to
the hundredth; the preflight's high round df's 0.50; the batch's high the two (the batch is the probe and its
preflight). RT 13 at its refusing cost is printed beside it, for comparison only.

With --stop-rule (the kit's lib/stop_rule.py) every figure is held to the block: PRICE_POINTS (to the fourth decimal),
ESTIMATE, HIGH, BATCH_HIGH and the start thresholds; any difference is printed and exits 1. Prints costs, counts and
points only: no record's text, no model identifier.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from decimal import Decimal, ROUND_CEILING
from pathlib import Path

RUNS = Path("/var/tmp/tuesday-measure/r060c/runs")
PARTS = {"sonnet": "rel-sonnet/part-10", "opus": "rel-opus/part-10"}
DOLLARS_A_POINT = {"sonnet": Decimal("396.53") / 16, "opus": Decimal("478.88") / 13}
WRITING = range(8, 18)
PRICED_AT = 15                     # the dearest writing case in round r060c, held below
FIXTURE = 13
RUNS_EACH = 5
RERUN_SHARE = Decimal("1.05")      # a twentieth more, for re-runs
PREFLIGHT_HIGH = Decimal("0.50")


def usd(value) -> Decimal:
    return Decimal(str(value)) if isinstance(value, (int, float)) and not isinstance(value, bool) else Decimal("0")


def fixture_cost(folder: Path, fid: int) -> dict:
    runs = sorted(folder.glob(f"resume-tailor-{fid}.run*.meta.json"))
    grades = sorted(folder.glob(f"resume-tailor-{fid}.run*.grade-[0-9].json"))
    sessions = graders = Decimal("0")
    invocations = 0
    for f in runs:
        meta = json.loads(f.read_text())
        for inv in meta.get("invocations") or []:
            invocations += 1
            mu = ((inv.get("result") or {}).get("modelUsage") or {}) if isinstance(inv, dict) else {}
            sessions += sum((usd(u.get("costUSD")) for u in mu.values() if isinstance(u, dict)), Decimal("0"))
    for f in grades:
        mu = json.loads(f.read_text()).get("model_usage") or {}
        graders += sum((usd(u.get("costUSD")) for u in mu.values() if isinstance(u, dict)), Decimal("0"))
    n = len(runs)
    return {"runs": n, "invocations": invocations, "grades": len(grades), "sessions": sessions, "graders": graders,
            "per_run": (sessions + graders) / n if n else None}


def ceil_hundredth(v: Decimal) -> Decimal:
    return v.quantize(Decimal("0.01"), rounding=ROUND_CEILING)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--runs", default=str(RUNS))
    ap.add_argument("--stop-rule", default=None)
    args = ap.parse_args(argv)
    root = Path(args.runs)
    diffs, lines = [], []
    lines.append(f"round r060d's price, from round r060c's records under {root} (read only)")
    costs = {}
    for model, part in PARTS.items():
        folder = root / part
        if not folder.is_dir():
            diffs.append(f"no folder {folder}")
            continue
        costs[model] = {fid: fixture_cost(folder, fid) for fid in sorted({FIXTURE, *WRITING})}
        for fid, c in costs[model].items():
            if not c["runs"] or c["grades"] != 2 * c["runs"]:
                diffs.append(f"{model} RT {fid}: {c['runs']} run(s), {c['grades']} grade file(s): not a whole record")
        dearest = max(WRITING, key=lambda f: costs[model][f]["per_run"] or Decimal("0"))
        c13, c15 = costs[model][FIXTURE], costs[model][PRICED_AT]
        lines.append(f"  {model:<6} ({part}): RT 13 {c13['runs']} runs, ${c13['sessions']:.3f} sessions + "
                     f"${c13['graders']:.3f} graders = ${c13['per_run']:.4f} a run (it refused); RT 15 {c15['runs']} runs, "
                     f"${c15['sessions']:.3f} + ${c15['graders']:.3f} = ${c15['per_run']:.4f} a run; the dearest writing "
                     f"case (RT 8 to 17): RT {dearest}")
        if dearest != PRICED_AT:
            diffs.append(f"{model}: the dearest writing case in round r060c is RT {dearest}, not RT {PRICED_AT}")
    if diffs:
        for d in diffs:
            print(f"DIFF: {d}")
        print("\n".join(lines))
        return 1
    rows, total_d, total_p = [], Decimal("0"), Decimal("0")
    refusing_p = Decimal("0")
    for model in PARTS:
        per = costs[model][PRICED_AT]["per_run"]
        dollars = RUNS_EACH * per * RERUN_SHARE
        points = dollars / DOLLARS_A_POINT[model]
        total_d += dollars
        total_p += points
        refusing_p += RUNS_EACH * costs[model][FIXTURE]["per_run"] * RERUN_SHARE / DOLLARS_A_POINT[model]
        rows.append(f"  rt13-{model:<6} {RUNS_EACH} runs x ${per:.4f} (RT 15) x 1.05 = ${dollars:.2f}, at "
                    f"${DOLLARS_A_POINT[model]:.2f} a point = {points:.4f} points")
    points4 = total_p.quantize(Decimal("0.0001"), rounding=ROUND_CEILING)
    estimate = ceil_hundredth(total_p)
    high = ceil_hundredth(total_p * Decimal("1.25"))
    batch = high + PREFLIGHT_HIGH
    lines += rows
    lines.append(f"  probe-quality: {2 * RUNS_EACH} runs, ${total_d:.2f}, {points4} points (shown {estimate}); high "
                 f"{points4} x 1.25 = {(total_p * Decimal('1.25')).quantize(Decimal('0.0001'))}, rounded up to the hundredth: "
                 f"{high}")
    lines.append(f"  preflight: its probe sessions, about $0.10 (round r060c's $0.09 to $0.14), high {PREFLIGHT_HIGH}")
    lines.append(f"  the batch (the probe and its preflight): high {high} + {PREFLIGHT_HIGH} = {batch}")
    lines.append(f"  for comparison only: RT 13 refusing again, at its round r060c cost, would be "
                 f"{refusing_p.quantize(Decimal('0.0001'), rounding=ROUND_CEILING)} points")
    th = min(Decimal("80"), Decimal("90") - high)
    lines.append(f"  E21: probe-quality starts at a reading <= {th}% with reading + {high} <= 90%; the launch at <= "
                 f"{min(Decimal('80'), Decimal('90') - batch)}% (reading + {batch} <= 90%); the highest reading before "
                 f"the preflight at which the step still starts with the preflight at its high: {th - PREFLIGHT_HIGH}% "
                 f"(the step's {th}% less the preflight's {PREFLIGHT_HIGH})")
    lines.append("  the meter: since 24 December the account's usage counts at half rate (round r060c's report, Spend: "
                 "Sonnet's release step moved it 4 points for $209.31, $52.3 a point, against $23.0 to $29.6 the week "
                 "before), so this step should move the meter by about half its priced points; the price stays at the "
                 "plan's rate")
    ok = True
    if args.stop_rule:
        spec = importlib.util.spec_from_file_location("stop_rule", args.stop_rule)
        sr = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sr)
        checks = [("PRICE_POINTS", sr.PRICE_POINTS, points4), ("ESTIMATE probe-quality", sr.ESTIMATE.get("probe-quality"), estimate),
                  ("HIGH probe-quality", sr.HIGH.get("probe-quality"), high), ("HIGH preflight", sr.HIGH.get("preflight"), PREFLIGHT_HIGH),
                  ("BATCH_HIGH", sr.BATCH_HIGH, batch), ("threshold probe-quality", sr.threshold("probe-quality"), th),
                  ("steps", tuple(sr.ORDER), ("preflight", "probe-quality"))]
        for name, theirs, mine in checks:
            same = theirs == mine
            ok = ok and same
            lines.append(f"  {'equal  ' if same else 'DIFFERS'} {name}: this price's {mine}, the stop rule's {theirs}")
        if sr.PROVISIONAL:
            lines.append(f"  TO THE OWNER: the stop rule's {', '.join(sr.PROVISIONAL)} are provisional until your word "
                         f"(then the one edit PROVISIONAL = ())")
    print("\n".join(lines))
    print(f"price: {'held to the stop rule' if args.stop_rule and ok else 'computed' if ok else 'DIFFERS from the stop rule'}"
          f" (exit {0 if ok else 1})")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
