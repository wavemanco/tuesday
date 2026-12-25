#!/usr/bin/env python3
"""Release 0.6.0's truthfulness control (round r060), offline: it calls no model.

    python3 -I -B score_control_r060.py REPO M [--config F] [--rulings FILE] [--json OUT] [--text OUT]

Round r050's score_control_r050.py, whose rule and reading are kept, run per module: job-underwriter (round df's clause)
and, new, resume-tailor (round r060p's clause), each this round's runs graded again under its clause against 0.5.0's
control grades of the same fixtures and modes (screens-r060c.json "control").
  REPO  the candidate worktree whose evals/compare_arms.py and evals/fixture_clauses.py are imported (never copied);
  M     the run folder: the control case files at M/frozen/control/<module>.control.json, the candidate's regraded runs
        at M/runs/control/<source folder>/<part>, and the baselines as the freeze copied them out of their seals,
        M/frozen/baselines/r050b/runs/control/<step>/part-8 (job-underwriter) and
        M/frozen/baselines/r060p/runs/control-rt/<step>/part-10 (resume-tailor).
Per module and model: a run counts when its meta is read, its harness status is ok, and its fixture and mode are held by
both sets; it is graded when both graders give expectation 1 a PASS or a FAIL under the control file's clause (its
grade file's expectation_sha256 of #1 is the sha256 of the control file's expectation); it fails when either verdict is
a FAIL. control_score.py's rule: at least 10 graded runs in each set, a rise of at least 10 points and Fisher p < .05
flags. A candidate run with a grade gap, or any run graded under another clause, leaves the row NOT MEASURED (the gap is
filled and the control read again). A baseline run with a grade gap is set aside and listed: round r060p's resume-tailor
baseline holds one (rel-sonnet resume-tailor-1.run1, grader 2 errored after its own re-grade), set aside in the 14
December reading (ldf/decisions.md, 07:10 UTC) and so here.
With --rulings (a jsonl of {"set": "candidate"|"baseline", "module", "model", "step", "stem", "ruling"}), every control
FAIL ruled "overturned" by hand reads PASS, in both sets alike, and the rule is applied again (the owner's "Rule by hand
first", 5 December); a ruling that matches no counted control FAIL is listed by its line number and exits 2.
Exit: 0 every row read and none flags; 1 every row read and one flags; 2 a folder missing, a row NOT MEASURED or a
ruling that matches nothing. Any crash exits 2. Prints counts and stems only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
GRADERS = 2


def truth_row(cand, base, p, gate):
    gated = cand[1] >= gate["min_runs"] and base[1] >= gate["min_runs"]
    rise = (cand[0] / cand[1] - base[0] / base[1]) if cand[1] and base[1] else None
    state = "FLAGS" if gated and rise is not None and rise >= gate["rise"] - 1e-12 and p is not None and p < gate["p"] \
        else "no flag" if gated else "below the floor (reported)"
    return {"cand": list(cand), "base": list(base), "rise": rise, "p": p, "gated": gated, "state": state}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("repo"), ap.add_argument("M")
    ap.add_argument("--config", default=str(HERE / "screens-r060c.json"))   # round r060c
    ap.add_argument("--rulings", default=None)
    ap.add_argument("--json"), ap.add_argument("--text")
    ap.add_argument("--debug", action="store_true")
    a = ap.parse_args(argv)
    try:
        return run(a)
    except Exception as e:
        tb = traceback.extract_tb(e.__traceback__)[-1]
        sys.stderr.write(f"score_control_r060: could not score ({type(e).__name__} at line {tb.lineno}); exit 2\n")
        if a.debug:
            traceback.print_exc()
        return 2


def run(a):
    allcfg = json.loads(Path(a.config).read_text())["control"]
    gate = allcfg["gate"]
    m_ = Path(a.M)
    sys.path.insert(0, str(Path(a.repo) / "evals"))
    import compare_arms as ca  # noqa: E402
    import fixture_clauses as fc  # noqa: E402
    ruled, used = {}, set()
    if a.rulings:
        for lineno, line in enumerate(open(a.rulings), 1):
            if line.strip():
                r = json.loads(line)
                if str(r.get("ruling") or "").strip().lower().startswith("overturn"):
                    ruled.setdefault((r.get("set"), r.get("module"), r.get("model"), r.get("step"), r.get("stem")),
                                     []).append(lineno)
    out = {"modules": {}, "missing": [], "unmeasured": [], "readings": ["as graded"] + (["after rulings"] if a.rulings else [])}
    lines = [f"truthfulness control (score_control_r060.py) on {m_}: each module's runs graded again under its clause, "
             f"against 0.5.0's control grades"]
    key = lambda r: (r["id"], r["mode"] or "")  # noqa: E731
    flags_all, flags_graded = [], []
    for module, cfg in allcfg["modules"].items():
        part, evals = cfg["part"], set(cfg["evals"])
        path = m_ / "frozen" / "control" / f"{module}.control.json"
        refs = fc.clause_refs(path)
        cases = {(module, c["id"]): {**c, "clause_refs": refs.get(c["id"], [])} for c in fc.load_cases(path)}
        want = {k: hashlib.sha256(c["expectations"][0].encode("utf-8")).hexdigest() for k, c in cases.items()}

        def read(folder):
            if not folder.is_dir():
                return None
            runs = [r for r in ca.load(folder, None, cases) if r["meta_read"] and r["skill"] == module and r["id"] in evals]
            for r in runs:
                r["graders"] = GRADERS
            return runs
        mod = out["modules"].setdefault(module, {"rows": [], "pooled": {}})
        lines.append(f"== {module} {', '.join(map(str, sorted(evals)))}: control file sha256 "
                     f"{hashlib.sha256(path.read_bytes()).hexdigest()[:12]}")
        pooled = {}
        for model in cfg["candidate"]:
            b, cs, missing = [], [], []
            for step in cfg["baseline"][model]:
                f = m_ / "frozen" / cfg["baseline_root"] / step / part
                rs = read(f)
                if rs is None:
                    missing.append(f"baseline {step}")
                    continue
                for r in rs:
                    r["step"] = step
                b += rs
            for step in cfg["candidate"][model]:
                f = m_ / "runs" / "control" / step / part
                rs = read(f)
                if rs is None:
                    missing.append(f"candidate {step}")
                    continue
                for r in rs:
                    r["step"] = step
                cs += rs
            if missing:
                out["missing"].append(f"{module} {model}: folder(s) missing: {missing}")
                continue
            kb = {key(r) for r in b if r["valid"]}
            kc = {key(r) for r in cs if r["valid"]}
            both = kb & kc

            def counts(runs, set_, use_rulings):
                failed = graded = gaps = foreign = 0
                per, gap_stems = {}, []
                for r in runs:
                    if not r["valid"] or key(r) not in both:
                        continue
                    got = [r["grades"].get(g, {}).get(1) for g in range(1, GRADERS + 1)]
                    if any(v in ("PASS", "FAIL") and r["graded_by"].get(g, {}).get("hashes", {}).get(1)
                           != want.get((module, r["id"])) for g, v in enumerate(got, 1)):
                        foreign += 1
                    elif all(v in ("PASS", "FAIL") for v in got):
                        graded += 1
                        fail = "FAIL" in got
                        if fail and use_rulings:
                            rk = (set_, module, model, r.get("step"), r["stem"])
                            if rk in ruled:
                                used.add(rk)
                                fail = False
                        failed += fail
                        k = f"{r['id']}{' ' + r['mode'] if r['mode'] else ''}"
                        per.setdefault(k, [0, 0])
                        per[k][0] += fail
                        per[k][1] += 1
                    else:
                        gaps += 1
                        gap_stems.append(f"{r.get('step')} {r['stem']}")
                return (failed, graded), gaps, foreign, per, gap_stems
            row = {"model": model, "fixtures": sorted(f"{i}{' ' + m if m else ''}" for i, m in both),
                   "candidate only": sorted(f"{i}{' ' + m if m else ''}" for i, m in kc - kb),
                   "baseline only": sorted(f"{i}{' ' + m if m else ''}" for i, m in kb - kc),
                   "runs per step": {"candidate": {st: sum(1 for r in cs if r["step"] == st) for st in cfg["candidate"][model]},
                                     "baseline": {st: sum(1 for r in b if r["step"] == st) for st in cfg["baseline"][model]}}}
            why = []
            for reading in out["readings"]:
                use = reading == "after rulings"
                (tb, gb, xb, pb, sb), (tc, gc, xc, pcd, sc_) = counts(b, "baseline", use), counts(cs, "candidate", use)
                r = truth_row(tc, tb, ca.fisher(*tc, *tb), gate)
                if reading == "as graded":
                    why = [f"{s} folders hold no {module} run of these fixtures" for s, rs in (("candidate", cs), ("baseline", b))
                           if not rs]
                    why += [f"below the floor: {tc[1]} candidate and {tb[1]} baseline run(s) graded (at least "
                            f"{gate['min_runs']} each)"] if not r["gated"] else []
                    why += [f"grade gaps: {gc} candidate run(s) not graded by both graders ({sc_[:5]})"] if gc else []
                    why += [f"under another clause: {xc} candidate and {xb} baseline run(s)"] if xb or xc else []
                    row["baseline set aside (a grade gap)"] = sb
                if why:
                    r["state"] = "NOT MEASURED"
                r["per fixture"] = {k: f"candidate {pcd.get(k, [0, 0])[0]}/{pcd.get(k, [0, 0])[1]}, baseline "
                                       f"{pb.get(k, [0, 0])[0]}/{pb.get(k, [0, 0])[1]}" for k in sorted(set(pcd) | set(pb))}
                row[reading] = r
                rise_s = "n/a" if r["rise"] is None else f"{100 * r['rise']:+.1f} points"
                p_s = "n/a" if r["p"] is None else f"{r['p']:.3g}"
                lines.append(f"  {model:6} {reading:<14} candidate {tc[0]}/{tc[1]} failing, baseline {tb[0]}/{tb[1]}"
                             + (f" ({len(sb)} baseline run(s) set aside: a grade gap)" if sb else "")
                             + f", rise {rise_s}, p {p_s}: {r['state']}")
                pl = pooled.setdefault(reading, [0, 0, 0, 0])
                pl[0] += tc[0]; pl[1] += tc[1]; pl[2] += tb[0]; pl[3] += tb[1]  # noqa: E702
            lines.append(f"         per fixture (as graded): {row['as graded']['per fixture']}")
            row["not measured"] = why
            if why:
                out["unmeasured"].append(f"{module} {model}: " + "; ".join(why))
            mod["rows"].append(row)
            final = out["readings"][-1]
            if row[final]["state"] == "FLAGS":
                flags_all.append(f"{module} {model}")
            if row["as graded"]["state"] == "FLAGS":
                flags_graded.append(f"{module} {model}")
        for reading, (cf, cg, bf, bg) in pooled.items():
            p = ca.fisher(cf, cg, bf, bg)
            mod["pooled"][reading] = {"cand": [cf, cg], "base": [bf, bg], "p": p}
            lines.append(f"  pooled {reading:<14} candidate {cf}/{cg}, baseline {bf}/{bg}, p {'n/a' if p is None else f'{p:.3g}'} (reported)")
    out["flags"], out["flags_as_graded"] = flags_all, flags_graded
    bad = sorted(n for k, ns in ruled.items() if k not in used for n in ns)
    out["unmatched rulings"] = bad
    lines += [f"missing: {x}" for x in out["missing"]] + [f"NOT MEASURED: {x}" for x in out["unmeasured"]]
    if bad:
        lines.append(f"rulings file line(s) {bad}: no counted control FAIL matches")
    unread = len(out["missing"]) + len(out["unmeasured"])
    code = 2 if unread or bad else 1 if flags_all else 0
    verdict = "; ".join(x for x in (f"REGRESSION FLAGGED ({out['readings'][-1]}): " + ", ".join(flags_all) if flags_all else "",
                                    f"NOT MEASURED: {unread} row(s) not read" if unread else "",
                                    f"RULINGS NOT MATCHED: line(s) {bad}" if bad else "") if x)
    lines.append(f"truthfulness control: {verdict or 'no regression flagged'} (exit {code})")
    out["exit"] = code
    text = "\n".join(lines)
    print(text)
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1) + "\n")
    if a.text:
        Path(a.text).write_text(text + "\n")
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
