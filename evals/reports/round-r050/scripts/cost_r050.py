#!/usr/bin/env python3
"""Round r050's cost from the records (calls no model): round df's reader (cost_df.py) for r050's layout, per step
and part, with totals per step. Dollars are API-price equivalents, as evals/spend.md defines them.

    python3 -I -B cost_r050.py M [--json OUT]

Sessions: every result event's total_cost_usd in each saved stream (runs/<step>/part-*/streams/*.jsonl, a cut
stream's .partial.jsonl included, and a killed run's cut stream, moved to killed/streams/, which has no result event and
so no cost: it is counted under 'without a result'), and for the routing steps routing/<model>/streams/<suite>/*.jsonl (no graders).
Graders: each grade file's model_usage costUSD (part-*/*.grade-N.json, transcript turns' included, and killed/ ones);
the control step's under runs/control/<source step>/part-8 (graders only). Runs: the part's *.meta.json (fixture runs)
and *.transcript.json (scripted scenarios), killed ones apart. A stream with no result event is counted apart.
"""
from __future__ import annotations

import glob
import json
import sys
from collections import defaultdict
from pathlib import Path


def stream_cost(f):
    got, c = False, 0.0
    for line in open(f, errors="replace"):
        if '"type":"result"' in line or '"type": "result"' in line:
            try:
                c += float(json.loads(line).get("total_cost_usd") or 0)
                got = True
            except (ValueError, AttributeError):
                pass
    return c, got


def grade_cost(f):
    try:
        usage = json.load(open(f)).get("model_usage") or {}
    except (OSError, ValueError):
        usage = {}
    return sum(float(u.get("costUSD") or 0) for u in usage.values() if isinstance(u, dict))


def main(argv):
    out_json = None
    if "--json" in argv:
        i = argv.index("--json")
        out_json = argv[i + 1]
        del argv[i:i + 2]
    M = Path(argv[0])
    rows = []
    for mdir in sorted((M / "routing").glob("*")) if (M / "routing").is_dir() else []:
        s, n, nores = 0.0, 0, 0
        for f in sorted(glob.glob(str(mdir / "streams" / "*" / "*.jsonl"))):
            c, got = stream_cost(f)
            s, n, nores = s + c, n + 1, nores + (not got)
        rows.append({"step": f"routing-{mdir.name}", "part": "all", "sessions": s, "graders": 0.0, "streams": n,
                     "streams_without_a_result": nores, "grade_files": 0, "fixture_runs": n, "scenarios": 0,
                     "killed_runs": 0})
    for part in sorted(glob.glob(str(M / "runs" / "*" / "part-*")) + glob.glob(str(M / "runs" / "control" / "*" / "part-*"))):
        p = Path(part)
        if not p.is_dir():
            continue
        rel = p.relative_to(M / "runs").parts
        if rel[0] == "control" and len(rel) == 2:
            continue
        step = "/".join(rel[:-1])
        s, n, nores = 0.0, 0, 0
        for f in sorted(glob.glob(str(p / "streams" / "*.jsonl")) + glob.glob(str(p / "killed" / "streams" / "*.jsonl"))):
            c, got = stream_cost(f)
            s, n, nores = s + c, n + 1, nores + (not got)
        g, ng = 0.0, 0
        for pat in ("*.grade-[0-9].json", "killed/*.grade-[0-9].json", "killed/*/*.grade-[0-9].json"):
            for f in sorted(glob.glob(str(p / pat))):
                g, ng = g + grade_cost(f), ng + 1
        runs = len(glob.glob(str(p / "*.meta.json")))
        scen = len(glob.glob(str(p / "*.transcript.json")))
        killed = len(glob.glob(str(p / "killed" / "*.meta.json"))) + len(glob.glob(str(p / "killed" / "*" / "*.meta.json")))
        rows.append({"step": step, "part": rel[-1], "sessions": s, "graders": g, "streams": n,
                     "streams_without_a_result": nores, "grade_files": ng, "fixture_runs": runs, "scenarios": scen,
                     "killed_runs": killed})
    by_step = defaultdict(lambda: defaultdict(float))
    for r in rows:
        print(f"{r['step'] + ' ' + r['part']:28} sessions ${r['sessions']:8.2f}  graders ${r['graders']:7.2f}  "
              f"streams {r['streams']:4} ({r['streams_without_a_result']} without a result)  grade files "
              f"{r['grade_files']:4}  runs {r['fixture_runs']:3}  scenarios {r['scenarios']:3}  killed {r['killed_runs']}")
        for k in ("sessions", "graders", "streams", "streams_without_a_result", "grade_files", "fixture_runs",
                  "scenarios", "killed_runs"):
            by_step[r["step"]][k] += r[k]
    print()
    tot = 0.0
    for st, v in by_step.items():
        t = v["sessions"] + v["graders"]
        tot += t
        print(f"{st:22} sessions ${v['sessions']:8.2f}  graders ${v['graders']:7.2f}  total ${t:8.2f}  "
              f"runs {int(v['fixture_runs'])} scenarios {int(v['scenarios'])} killed {int(v['killed_runs'])} "
              f"streams {int(v['streams'])} grade files {int(v['grade_files'])}")
    print(f"{'the round':22} total ${tot:8.2f}")
    if out_json:
        Path(out_json).write_text(json.dumps({"rows": [{k: (round(v, 4) if isinstance(v, float) else v)
                                                        for k, v in r.items()} for r in rows],
                                              "steps": {k: {a: round(b, 4) for a, b in v.items()}
                                                        for k, v in by_step.items()},
                                              "total": round(tot, 4)}, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
