"""reprice.py RUNS: manifest section 8, rule 6 (step 2b). The smoke's actual per-scenario writer and grader cost, per
model and script, scaled to the measured counts (5 scenarios per script per arm; Haiku one arm, Sonnet and Opus
two), with the single-turn parts priced as the manifest priced them (design/price.py's RUN rates). Each step's new
figure is converted to points at the manifest's high end ($17 a point for Haiku and Sonnet, $24 for Opus) and held
to the approved high estimate. Two scalings: the mean of the two arms' per-scenario cost, and the dearer arm's.
Reads records only.
"""
import json
import sys
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

RUNS = Path(sys.argv[1])
SCRIPTS = ("recorded", "drill", "debrief")
RUN = {"haiku": D("0.245"), "sonnet": D("1.024"), "opus": D("1.604")}
SINGLE = 50 + 25 + 10
ARMS = {"haiku": ["tuesday"], "sonnet": ["alone", "tuesday"], "opus": ["alone", "tuesday"]}
CHEAP = {"haiku": D(17), "sonnet": D(17), "opus": D(24)}
DEAR = {"haiku": D(21), "sonnet": D(21), "opus": D(29)}
APPROVED_HIGH = {"haiku": D("2.26"), "sonnet": D("16.21"), "opus": D("17.68")}
APPROVED_TRANSCRIPT_HIGH = {"haiku": D("17.55"), "sonnet": D("101.48"), "opus": D("151.73")}  # price.py, $ per step


def r2(x):
    return D(x).quantize(D("0.01"), ROUND_HALF_UP)


def rj(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def scenario_cost(out: Path, stem: str) -> tuple[D, D, int]:
    w = g = D(0)
    turns = 0
    for p in sorted(out.glob(f"{stem}.turn*.json")):
        name = p.name
        if ".grade-" in name or ".checks." in name:
            continue
        t = rj(p) or {}
        if isinstance(t.get("cost_usd"), (int, float)):
            w += D(str(t["cost_usd"]))
            turns += 1
    for p in sorted(out.glob(f"{stem}.turn*.grade-*.json")):
        gr = rj(p) or {}
        for v in (gr.get("model_usage") or {}).values():
            c = (v or {}).get("costUSD")
            if isinstance(c, (int, float)):
                g += D(str(c))
    return w, g, turns


print("smoke actual cost per scenario (writer + graders), per model, arm and script")
per = {}
for m in ("haiku", "sonnet", "opus"):
    for a in ("alone", "tuesday"):
        out = RUNS / m / a / "part-7"
        for s in SCRIPTS:
            stem = f"mock-interview-{s}.denied.run0"
            rec = rj(out / f"{stem}.transcript.json") or {}
            # Only a finished scenario in a finished, graded pass counts (its grade-gaps listing is the pass's last file).
            if not rec.get("ended") or not (out / "grade-gaps.json").exists():
                continue
            w, g, n = scenario_cost(out, stem)
            per[(m, a, s)] = (w, g)
            print(f"  {m:6} {a:7} {s:8} writer ${r2(w)} ({n} turn records) graders ${r2(g)} total ${r2(w + g)}")

print("\nrepriced measured steps (single-turn as priced; transcripts scaled from the smoke)")
over = []
for m in ("haiku", "sonnet", "opus"):
    have = [(a, s) for a in ("alone", "tuesday") for s in SCRIPTS if (m, a, s) in per]
    if len(have) < 6:
        print(f"  {m}: smoke records incomplete ({len(have)} of 6): not repriced")
        continue
    single = SINGLE * len(ARMS[m]) * RUN[m]
    for how in ("mean", "dearer arm"):
        tr = D(0)
        for s in SCRIPTS:
            costs = [per[(m, a, s)][0] + per[(m, a, s)][1] for a in ("alone", "tuesday")]
            own = [per[(m, a, s)][0] + per[(m, a, s)][1] for a in ARMS[m]]   # the measured step's arms
            unit = sum(own) / len(own) if how == "mean" else max(costs)
            tr += unit * 5 * len(ARMS[m])
        tot = single + tr
        lo_pts, hi_pts = tot / DEAR[m], tot / CHEAP[m]
        flag = "OVER the approved high" if hi_pts > APPROVED_HIGH[m] else "within the approved high"
        if hi_pts > APPROVED_HIGH[m]:
            over.append(f"{m} ({how}): {r2(hi_pts)} > {APPROVED_HIGH[m]}")
        print(f"  {m:6} {how:10} single ${r2(single)} + transcripts ${r2(tr)} (approved high ${APPROVED_TRANSCRIPT_HIGH[m]}) "
              f"= ${r2(tot)}; points {r2(lo_pts)}-{r2(hi_pts)} against approved high {APPROVED_HIGH[m]}: {flag}")
print("\nverdict:", "every step within its approved high estimate" if not over else "BACK TO THE OWNER: " + "; ".join(over))
