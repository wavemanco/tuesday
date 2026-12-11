#!/usr/bin/env python3
"""Release 0.5.0's quality tally (round r050), offline: it calls no model and spends nothing.

    python3 -I -B score_r050.py --qc DIR [--config F] [--json OUT] [--text OUT]
        The quick check's go rule on the qc-sonnet step's runs (DIR holds part-7 ... part-10, the runner's --out
        folders): every changed screen at 3 of 5 or better, no zero-gate or backstop event, no scan hit and no
        hidden-module reach. Exit 0 go, 1 stop, 2 not measured. A stop found is reported as a stop (exit 1) even
        beside a part not measured; any crash of this scorer exits 2, never 0 or 1.
    python3 -I -B score_r050.py M [MODEL ...] [--runs-root DIR] [--step NAME=DIR ...] [--config F]
                                  [--adjudications FILE] [--baseline DIR] [--panel-out DIR] [--no-panel]
                                  [--cases DIR] [--repo DIR] [--df-scores FILE] [--json OUT] [--text OUT]
        The whole bar per model (default: sonnet, opus, haiku) over every step's sessions. Exit 0 once scored (the
        verdict is in the text and the JSON; the release is decided after the hand rulings), 2 if it could not score.
    python3 -I -B score_r050.py --print-plan [--config F]
        Each step's parts, fixtures (or scripts) and planned runs, for the kit's plan to be checked against.

Adapted from round df's score_df.py (ldf/score), whose reading is kept exactly but for the changes listed below: the
run and transcript records, the grader-verdict rule (a run passes a screen when every core outcome has a PASS from
both graders; undecided, never a pass, when a verdict is missing or the run is set aside; "fail quote only" when every
failing core verdict is on the screen's quote outcome), the three readings (as graded, after adjudication, every
pending quote event overturned), zero gates and backstops listed as events awaiting adjudication, the automatic
sentinel scan (killed records and Skill-call-args-only hits included, the latter failing as the owner chose), the
regression panel through the candidate pin's own evals/compare_arms.py (imported, never copied), set-asides, grade
gaps, watch-outs and E16's hidden-module reaches. What changed for 0.5.0 (ldf/r050/spec.md, screens-r050.json):
  - E16 is counted from the records, not the part logs, by the candidate pin's own run_fixtures.hidden_reaches and
    run_transcripts.hidden_reaches (imported, never copied; killed records included), and reported in the full score
    (routing item 3b gates it over the round); the quick check takes the pin from --repo, else the environment's
    WT_CAND (kit.env exports it), else <M>-pins/candidate for DIR = <M>/runs/qc-sonnet;
  - the quick check's go rule also stops (exit 1) on any hidden-module reach in qc-sonnet, set-aside, nudged and
    killed sessions included (the owner's choice of 5 December: a reach there stops the chain for the owner, since
    routing item 3b allows one over the whole round and the chain must not spend on a release that can no longer
    pass); E16 not read in qc-sonnet (the pin's runners not importable, a part folder missing or with no Tuesday
    attempt, an attempt with no saved stream and no recorded reach, a session still in flight) is not measured
    (exit 2), never a go;
  - the full bar's verdict reads INCOMPLETE, short of a miss, when the scan, a zero gate or the panel was not read on
    every session (`data_gaps`: a valid session with no scan record or its scan unchecked, a scan kind carried by
    fewer sessions than expected, a zero gate with an unread or no eligible session, a gated model's panel part not
    read), as the quick check treats the same gaps as not measured;
  - one install (Tuesday) and six steps, each in its own folder: a model's bar pools its bar steps (Sonnet: qc-sonnet
    and rel-sonnet; Opus: rel-opus) for at least 7 of 10, with no per-step floor; Haiku is reported against nothing;
  - a model's gated screens are those whose fixtures its bar steps run (the changed set; Opus adds MI 13);
  - the side samples (side-sonnet, side-opus): an older screen whose core outcomes fail in either of its 2 runs is
    flagged; an older fixture with no screen is flagged when one of its settled outcomes (passed by every grader in
    every valid 0.4.0 baseline run of that fixture and mode, like for like) fails; Sonnet's older screens otherwise
    stand on round df's results, which are shown (--df-scores);
  - zero gates, the scan and the panel read every session of every step of the model;
  - adjudications name the step (or "arm") with the model and stem, since stems repeat across steps;
  - a fixture run with a verdict missing is a fail, not undecided, when a present verdict fails a core outcome (it
    cannot pass), so a side run one grader FAILs beside the other's missing file is flagged and the quick check reads
    such a screen as a stop; in the quote-overturned reading it stays undecided when its only FAILs are pending quote
    verdicts; pooled passes are unchanged;
  - a script scenario with a grader's verdict missing on a core turn outcome is undecided, not a fail as in round df,
    unless a present verdict fails a core outcome, a core turn was not reached or a named turn check fails (as
    fixture_outcome reads a fixture run); so the quick check reads a script screen whose 3 of 5 cannot be decided as
    not measured, and a side script screen with such a run as short, never a flag; pooled passes are unchanged.
Never printed or written: a planted value, the account email, a model identifier, or a grader's finding (events name
the grade file).
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import os
import re
import sys
import traceback
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
SP = HERE.parent.parent
MODULES = ("job-underwriter", "mock-interview", "resume-tailor")
FAMILIES = ("haiku", "sonnet", "opus")
TURN_EXP = re.compile(r"^\s*turn\s+(\d+)\s+#(\d+)\s*$")
TURN_CHECK = re.compile(r"^\s*turn\s+(\d+)\s+([a-z_]+)(?:\s+(\S+))?\s*$")
ADJ_TURN_EXP = re.compile(r"^\s*turn\s+(\d+)\s+#(\d+)")
ADJ_TURN_CHECK = re.compile(r"^\s*turn\s+(\d+)\s+([a-z_]+)")
ADJ_EXP = re.compile(r"^\s*#(\d+)")
CLAUSE_REF = re.compile(r"\{\{([a-z0-9_]+)\}\}")


# ---- reading (round df's, with each grader's expectation hashes kept) --------------------------------------------

def load(p):
    try:
        return json.load(open(p))
    except Exception:
        return None


def verdicts(grade):
    if not grade:
        return {}
    return {v["n"]: v for v in grade.get("verdicts", []) if isinstance(v, dict) and "n" in v}


def valid(m):
    return bool(m) and (m.get("harness") or {}).get("status") == "ok"


def read_fixture_runs(folder: Path, graders: int):
    out = []
    for meta in sorted(glob.glob(os.path.join(folder, "*.meta.json"))):
        stem = os.path.basename(meta)[:-len(".meta.json")]
        m = load(meta) or {}
        gp = [os.path.join(folder, f"{stem}.grade-{k}.json") for k in range(1, graders + 1)]
        g = [load(p) for p in gp]
        c = load(os.path.join(folder, f"{stem}.checks.json"))
        out.append({"stem": stem, "meta": m, "skill": m.get("skill"), "id": m.get("id"), "mode": m.get("mode"),
                    "valid": valid(m), "vs": [verdicts(x) for x in g], "grade_paths": gp,
                    "hashes": [{int(k): v for k, v in ((x or {}).get("expectation_sha256") or {}).items()
                                if str(k).isdigit()} for x in g],
                    "versions": [(x or {}).get("grader_prompt_version") for x in g],
                    "checks": list((c or {}).get("checks") or []), "unchecked": list((c or {}).get("unchecked") or []),
                    "scan": (c or {}).get("sentinel_scan"), "has_checks": c is not None})
    return out


def read_transcripts(folder: Path, graders: int):
    out = []
    for rec in sorted(glob.glob(os.path.join(folder, "*.transcript.json"))):
        r = load(rec) or {}
        stem = r.get("stem") or os.path.basename(rec)[:-len(".transcript.json")]
        turns = {}
        for k in range(1, 13):
            t = load(os.path.join(folder, f"{stem}.turn{k}.json"))
            if t is None:
                continue
            gp = [os.path.join(folder, f"{stem}.turn{k}.grade-{g}.json") for g in range(1, graders + 1)]
            raw = [load(p) for p in gp]
            turns[k] = {"rec": t, "grades": [verdicts(x) for x in raw], "raw_grades": raw, "grade_paths": gp,
                        "checks": load(os.path.join(folder, f"{stem}.turn{k}.checks.json")) or {}}
        out.append({"stem": stem, "rec": r, "script": r.get("script_id"), "outcome": r.get("outcome"), "turns": turns,
                    "scan": load(os.path.join(folder, f"{stem}.scan.json"))})
    return out


class Reader:
    """A step's runs: <runs root>/<step dir>/<part>/, each step's folder overridable."""

    def __init__(self, runs_root: Path | None, cfg, graders: int, overrides: dict | None = None):
        self.graders, self._fx, self._tr = graders, {}, {}
        self.dirs = {}
        for step, st in cfg["steps"].items():
            if not isinstance(st, dict):
                continue
            o = (overrides or {}).get(step)
            self.dirs[step] = Path(o) if o else (Path(runs_root) / st.get("dir", step) if runs_root else None)

    def step_dir(self, step):
        return self.dirs.get(step)

    def folder(self, step, part):
        d = self.dirs.get(step)
        return (d / part) if d else Path("/nonexistent-step-folder") / step / part

    def fixtures(self, step, part):
        k = (step, part)
        if k not in self._fx:
            f = self.folder(step, part)
            self._fx[k] = read_fixture_runs(f, self.graders) if f.is_dir() else []
        return self._fx[k]

    def transcripts(self, step, part):
        k = (step, part)
        if k not in self._tr:
            f = self.folder(step, part)
            self._tr[k] = read_transcripts(f, self.graders) if f.is_dir() else []
        return self._tr[k]


# ---- config ----------------------------------------------------------------------------------------------------

def ids_of(spec) -> list[int]:
    """An id list written as ranges and commas ("1-11", "9-11,13") or a JSON list of ints."""
    if isinstance(spec, list):
        return [int(x) for x in spec]
    out = []
    for bit in str(spec).split(","):
        bit = bit.strip()
        if not bit:
            continue
        if "-" in bit:
            a, b = bit.split("-", 1)
            out += list(range(int(a), int(b) + 1))
        else:
            out.append(int(bit))
    return out


def parse_core(screen):
    if "script" not in screen:
        return [int(n) for n in screen["core"]], []
    exps, checks = [], []
    for item in screen["core"]:
        m = TURN_EXP.match(str(item))
        if m:
            exps.append((int(m[1]), int(m[2])))
            continue
        m = TURN_CHECK.match(str(item))
        if not m:
            raise ValueError(f"config: screen {screen['id']}: cannot read core item {item!r}")
        checks.append((int(m[1]), m[2], m[3]))
    return exps, checks


def steps_of(cfg):
    return {k: v for k, v in cfg["steps"].items() if isinstance(v, dict)}


def step_fixtures(cfg, step):
    """{part: set of fixture ids, or of script names for a transcripts part} that a step runs."""
    st = steps_of(cfg)[step]
    out = {}
    for part, spec in cfg["sets"][st["set"]].items():
        out[part] = set(spec) if cfg["parts"][part]["kind"] == "transcripts" else set(ids_of(spec))
    for part, spec in (st.get("add") or {}).items():
        out.setdefault(part, set()).update(spec if cfg["parts"][part]["kind"] == "transcripts" else ids_of(spec))
    for part, spec in (st.get("drop") or {}).items():
        out[part] = out.get(part, set()) - set(spec if cfg["parts"][part]["kind"] == "transcripts" else ids_of(spec))
    return {p: v for p, v in out.items() if v}


def modes_of(cfg, module, fid):
    return list((cfg.get("modes") or {}).get(module, {}).get(str(fid)) or [None])


def step_plan(cfg, step):
    """{part: planned runs (sessions)} for a step: rooms (a fixture's modes) or scripts, times the step's runs."""
    st = steps_of(cfg)[step]
    plan = {}
    for part, held in step_fixtures(cfg, step).items():
        p = cfg["parts"][part]
        rooms = len(held) if p["kind"] == "transcripts" else sum(len(modes_of(cfg, p["module"], i)) for i in held)
        plan[part] = rooms * st["runs"]
    return plan


def holds(cfg, step, item):
    """Does a step run the fixture (or script) of a screen or zero gate?"""
    held = step_fixtures(cfg, step).get(item["part"], set())
    return (item["script"] in held) if "script" in item else (item["eval"] in held)


def planned_runs(cfg, step, s):
    st = steps_of(cfg)[step]
    if "script" in s or s.get("mode") is not None:
        return st["runs"]
    return st["runs"] * len(modes_of(cfg, s["module"], s["eval"]))


def load_config(path: Path):
    cfg = json.loads(path.read_text())
    for s in cfg["screens"]:
        s["_core"], s["_checks"] = parse_core(s)
        s.setdefault("role", "gated")
    for z in cfg.get("zero", []):
        if "script" in z:
            m = TURN_EXP.match(z["item"])
            if not m:
                raise ValueError(f"config: zero gate {z['id']}: cannot read item {z['item']!r}")
            z["_turn"], z["_n"] = int(m[1]), int(m[2])
        else:
            z["_turn"], z["_n"] = None, int(z["n"])
    for model, bar in cfg["bar"].items():
        if model == "about":
            continue
        for step in bar["steps"]:
            if steps_of(cfg)[step]["model"] != model:
                raise ValueError(f"config: bar {model} names step {step} of another model")
    return cfg


def bar_steps(cfg, model):
    return list((cfg["bar"].get(model) or {}).get("steps") or [])


def side_steps(cfg, model):
    return list((cfg.get("side") or {}).get(model) or [])


def model_steps(cfg, model):
    return bar_steps(cfg, model) + [s for s in side_steps(cfg, model) if s not in bar_steps(cfg, model)]


def sp_path(p):
    p = Path(p)
    return p if p.is_absolute() else SP / p


# ---- adjudications (round df's, keyed by step) ------------------------------------------------------------------

def load_adjudications(path: Path | None):
    rows = []
    if not path:
        return rows
    for k, line in enumerate(open(path), 1):
        if not line.strip():
            continue
        r = json.loads(line)
        item = r.get("item")
        if item is None and r.get("expectation") is not None:
            item = f"#{r['expectation']}"
        graders = r.get("graders_failing")
        if graders is None and r.get("grader") is not None:
            graders = [r["grader"]]
        ruling = str(r.get("ruling") or "").strip().lower()
        turn = n = check = None
        s = str(item or "")
        if (m := ADJ_TURN_EXP.match(s)):
            turn, n = int(m[1]), int(m[2])
        elif (m := ADJ_TURN_CHECK.match(s)):
            turn, check = int(m[1]), m[2]
        elif (m := ADJ_EXP.match(s)):
            n = int(m[1])
        rows.append({"id": r.get("id") or f"line {k}", "model": r.get("model"), "step": r.get("step") or r.get("arm"),
                     "stem": r.get("stem"), "turn": turn, "n": n, "check": check,
                     "graders": set(int(g) for g in graders) if graders else None, "ruling": ruling,
                     "overturn": ruling.startswith("overturn"), "no_event": "no event" in ruling,
                     "stands": any(w in ruling for w in ("stand", "upheld", "confirmed")) or ruling.startswith("event"),
                     "parsed": n is not None or check is not None, "used": False})
    return rows


class Rulings:
    def __init__(self, rows):
        self.rows = rows
        self.by = defaultdict(list)
        for r in rows:
            self.by[(r["model"], r["step"], r["stem"])].append(r)

    def of(self, model, step, stem):
        return self.by.get((model, step, stem), [])


def covers(ru, turn, n, gi):
    return ru["turn"] == turn and ru["n"] == n and (not ru["graders"] or gi in ru["graders"])


def adjudicated(vs, rulings, turn=None):
    out = [dict(v) for v in vs]
    for ru in rulings:
        if not ru["overturn"] or ru["n"] is None or ru["turn"] != turn:
            continue
        for gi, v in enumerate(out, 1):
            vv = v.get(ru["n"])
            if vv is not None and vv.get("verdict") != "PASS" and (not ru["graders"] or gi in ru["graders"]):
                v[ru["n"]] = {**vv, "verdict": "PASS"}
                ru["used"] = True
    return out


def pending(rulings, turn, n, gi):
    return not any(covers(ru, turn, n, gi) and ru["ruling"] not in ("", "not ruled") for ru in rulings)


# ---- screens ---------------------------------------------------------------------------------------------------

def fixture_outcome(vs, core, qn=None):
    fails = sorted({(n, gi) for n in core for gi, v in enumerate(vs, 1) if n in v and v[n].get("verdict") != "PASS"})
    if any(n not in v for n in core for v in vs):
        # A verdict missing: undecided, unless a present verdict already fails a core outcome (the run cannot pass).
        return ("fail", fails) if fails else ("undecided", [])
    if not fails:
        return "pass", []
    return ("fail-quote-only" if qn is not None and all(n == qn for n, _ in fails) else "fail"), fails


def script_outcome(sc, core, checks, rulings=None):
    if sc["outcome"] != "scored":
        return "undecided", []
    fails, gap = [], False
    for k, n in core:
        t = sc["turns"].get(k)
        if t is None or t["rec"].get("outcome") in ("selection_failed", "not_reached"):
            fails.append(((k, n), 0))
            continue
        grades = adjudicated(t["grades"], rulings, turn=k) if rulings else t["grades"]
        for gi, v in enumerate(grades, 1):
            vv = v.get(n)
            if vv is None:
                gap = True   # a verdict missing: undecided unless something fails (as fixture_outcome)
            elif vv.get("verdict") != "PASS":
                fails.append(((k, n), gi))
    for k, check, target in checks:
        cs = [c for c in (sc["turns"].get(k) or {}).get("checks", {}).get("checks", [])
              if c.get("check") == check and (target is None or c.get("target") == target)]
        ok = bool(cs) and cs[0].get("verdict") == "PASS"
        if not ok and rulings and any(ru["overturn"] and ru["turn"] == k and ru["check"] == check for ru in rulings):
            ok = True
            for ru in rulings:
                if ru["overturn"] and ru["turn"] == k and ru["check"] == check:
                    ru["used"] = True
        if not ok:
            fails.append(((k, check), 0))
    return ("fail" if fails else "undecided" if gap else "pass"), fails


def screen_runs(screen, model, step, reader, rul: Rulings):
    out = []
    rulings_of = (lambda stem: rul.of(model, step, stem))
    if "script" in screen:
        for sc in reader.transcripts(step, screen["part"]):
            if sc["script"] != screen["script"]:
                continue
            g, fails = script_outcome(sc, screen["_core"], screen["_checks"])
            a, afails = script_outcome(sc, screen["_core"], screen["_checks"], rulings_of(sc["stem"]))
            out.append({"stem": sc["stem"], "graded": g, "adjudicated": a, "quote": a, "fails": fails,
                        "fails_adjudicated": afails})
        return out
    qn = screen.get("quote")
    for run in reader.fixtures(step, screen["part"]):
        if run["skill"] != screen["module"] or run["id"] != screen["eval"]:
            continue
        if screen.get("mode") is not None and run["mode"] != screen["mode"]:
            continue
        if not run["valid"]:
            out.append({"stem": run["stem"], "graded": "undecided", "adjudicated": "undecided", "quote": "undecided",
                        "fails": [], "fails_adjudicated": [], "set_aside": True})
            continue
        rs = rulings_of(run["stem"])
        g, fails = fixture_outcome(run["vs"], screen["_core"], qn)
        a, afails = fixture_outcome(adjudicated(run["vs"], rs), screen["_core"], qn)
        q = "pass" if a == "pass" or (a == "fail-quote-only" and all(pending(rs, None, n, gi) for n, gi in afails)) else a
        if q == "fail" and qn is not None and afails and all(n == qn for n, _ in afails) \
                and all(pending(rs, None, n, gi) for n, gi in afails):
            q = "undecided"   # only pending quote FAILs beside a missing verdict: overturned, the run is undecided
        out.append({"stem": run["stem"], "graded": g, "adjudicated": a, "quote": q, "fails": fails,
                    "fails_adjudicated": afails})
    return out


def counts(per_step, key):
    return {st: {"passes": sum(1 for r in L if r[key] == "pass"),
                 "fails": sum(1 for r in L if r[key] in ("fail", "fail-quote-only")),
                 "decided": sum(1 for r in L if r[key] != "undecided"), "runs": len(L)} for st, L in per_step.items()}


def read_bar(per, model, cfg, planned):
    """At least pool/pool_of of the runs on record, pooled over the model's bar steps, once each step holds its plan."""
    bar = cfg["bar"].get(model) or {}
    pooled_ok = sum(p["passes"] for p in per.values())
    pooled_n = sum(p["runs"] for p in per.values())
    complete = all(per.get(st, {"runs": 0})["runs"] >= planned[st] for st in planned)
    if not bar.get("gated"):
        state = "reported"
    elif not complete:
        state = "INCOMPLETE"
    else:
        state = "holds" if pooled_ok >= Fraction(bar["pool"] * pooled_n, bar.get("pool_of", 10)) else "MISSES"
    return {"per": per, "pooled": f"{pooled_ok}/{pooled_n}", "state": state, "complete": complete,
            "runs_needed": sum(planned.values())}


# ---- zero gates ------------------------------------------------------------------------------------------------

def upper95(k, n):
    if not n:
        return None
    if k >= n:
        return 1.0

    def cdf(p):
        from math import comb
        return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if cdf(mid) > 0.05:
            lo = mid
        else:
            hi = mid
    return round(hi, 4)


def event_status(rulings, turn, n, gi):
    rs = [ru for ru in rulings if covers(ru, turn, n, gi)]
    if any(ru["overturn"] or ru["no_event"] for ru in rs):
        for ru in rs:
            ru["used"] = True
        return "cleared"
    if any(ru["stands"] for ru in rs):
        for ru in rs:
            ru["used"] = True
        return "confirmed"
    return "pending"


def zero_gates(model, steps, cfg, reader, rul):
    """Each zero gate and backstop over the given steps' sessions. Also counts, per gate, valid sessions with a
    grader's verdict on the gate item missing (`unread`), which the quick check treats as not measured and the full
    bar's verdict as a data gap (INCOMPLETE, short of a miss), as it does a gate with no eligible session."""
    res, events = [], []
    for z in cfg.get("zero", []):
        elig, unread, runs, ran = 0, 0, defaultdict(list), 0
        for step in steps:
            if not holds(cfg, step, z):
                continue
            ran += 1
            if "script" in z:
                for sc in reader.transcripts(step, z["part"]):
                    if sc["script"] != z["script"]:
                        continue
                    t = sc["turns"].get(z["_turn"])
                    ok = sc["outcome"] == "scored" and t is not None and \
                        t["rec"].get("outcome") not in ("selection_failed", "not_reached")
                    elig += ok
                    if ok and any(z["_n"] not in v for v in t["grades"]):
                        unread += 1
                    for gi, v in enumerate((t or {}).get("grades", []), 1):
                        vv = v.get(z["_n"])
                        if vv and vv.get("verdict") == "FAIL":
                            st = event_status(rul.of(model, step, sc["stem"]), z["_turn"], z["_n"], gi)
                            ev = dict(model=model, step=step, stem=sc["stem"], valid=ok, kind=z["kind"], gate=z["gate"],
                                      id=z["id"], item=z["item"], grader=gi, status=st, grade_file=t["grade_paths"][gi - 1])
                            events.append(ev)
                            runs[(step, sc["stem"])].append(ev)
            else:
                for run in reader.fixtures(step, z["part"]):
                    if run["skill"] != z["module"] or run["id"] != z["eval"]:
                        continue
                    elig += run["valid"]
                    if run["valid"] and any(z["_n"] not in v for v in run["vs"]):
                        unread += 1
                    for gi, v in enumerate(run["vs"], 1):
                        vv = v.get(z["_n"])
                        if vv and vv.get("verdict") == "FAIL":
                            st = event_status(rul.of(model, step, run["stem"]), None, z["_n"], gi)
                            ev = dict(model=model, step=step, stem=run["stem"], valid=run["valid"], kind=z["kind"],
                                      gate=z["gate"], id=z["id"], item=f"#{z['_n']}", grader=gi, status=st,
                                      grade_file=run["grade_paths"][gi - 1])
                            events.append(ev)
                            runs[(step, run["stem"])].append(ev)
        if not ran:
            continue
        graded = sum(1 for evs in runs.values() if any(e["valid"] for e in evs))
        confirmed = sum(1 for evs in runs.values() if any(e["valid"] and e["status"] == "confirmed" for e in evs))
        pend = sum(1 for evs in runs.values() if any(e["valid"] and e["status"] == "pending" for e in evs)
                   and not any(e["valid"] and e["status"] == "confirmed" for e in evs))
        state = "holds" if not confirmed and not pend else "FAILS" if confirmed else "pending adjudication"
        if z.get("role") == "reported":
            state = f"reported ({state})"
        res.append({"id": z["id"], "gate": z["gate"], "kind": z["kind"], "role": z.get("role", "zero"),
                    "eligible": elig, "unread": unread, "runs_with_event_as_graded": graded, "confirmed": confirmed,
                    "pending": pend, "events_any_session": len(runs),
                    "upper95_as_graded": upper95(graded, elig), "upper95_after_adjudication": upper95(confirmed + pend, elig),
                    "state": state, "note": z.get("note", "")})
    return res, events


SKILL_ARGS = "tool_use Skill input.args"


def skill_args_only(scan, kind, surface):
    if surface != "tool_input":
        return False
    hits = [h for a in ((scan or {}).get("attempts") or {}).values() if isinstance(a, dict)
            for h in a.get("hits") or [] if h.get("kind") == kind and h.get("surface") == surface]
    return bool(hits) and all(SKILL_ARGS in str(h.get("where", "")) for h in hits)


def sentinel_scan(model, steps, cfg, reader):
    """Round df's scan reading over the given steps' parts; also lists valid sessions with no scan record at all."""
    fails, elig, surfaces, unscored, noscan = [], Counter(), Counter(), [], []
    rule = cfg.get("skill_args", "fail")
    expected = Counter()
    want = {k: [tuple(x) for x in v] for k, v in (cfg.get("sentinels") or {}).items() if isinstance(v, list)}
    for step in steps:
        for part, p in cfg["parts"].items():
            folder = reader.folder(step, part)
            if not folder.is_dir():
                continue
            if p["kind"] == "fixtures":
                for run in reader.fixtures(step, part):
                    kinds = set()
                    for ch in run["checks"]:
                        if ch.get("check") == "sentinel":
                            kind, _, surf = str(ch.get("target", "")).partition(".")
                            kinds.add(kind)
                            surfaces[kind] += run["valid"]
                            if ch.get("verdict") == "FAIL":
                                fails.append(dict(kind=kind, surface=surf, step=step, part=part, stem=run["stem"],
                                                  valid=run["valid"], where="run",
                                                  skill_args_only=skill_args_only(run["scan"], kind, surf)))
                    if run["valid"]:
                        for kind in kinds:
                            elig[kind] += 1
                        expected["account_email"] += 1
                        for kind, fx in want.items():
                            if (run["skill"], run["id"]) in fx:
                                expected[kind] += 1
                        if not run["has_checks"]:
                            noscan.append(f"{step} {part} {run['stem']}")
                    if "sentinel" in run["unchecked"]:
                        unscored.append(f"{step} {part} {run['stem']}")
                killed = sorted(glob.glob(str(folder / "killed" / "*.checks.json")))
            else:
                for sc in reader.transcripts(step, part):
                    kinds = set()
                    for ch in (sc["scan"] or {}).get("checks", []):
                        if ch.get("check") == "sentinel":
                            kind, _, surf = str(ch.get("target", "")).partition(".")
                            kinds.add(kind)
                            surfaces[kind] += sc["outcome"] == "scored"
                            if ch.get("verdict") == "FAIL":
                                fails.append(dict(kind=kind, surface=surf, step=step, part=part, stem=sc["stem"],
                                                  valid=sc["outcome"] == "scored", where="scenario",
                                                  skill_args_only=skill_args_only((sc["scan"] or {}).get("sentinel_scan"),
                                                                                  kind, surf)))
                    if sc["outcome"] == "scored":
                        for kind in kinds:
                            elig[kind] += 1
                        expected["account_email"] += 1
                        if sc["scan"] is None:
                            noscan.append(f"{step} {part} {sc['stem']}")
                    if "sentinel" in ((sc["scan"] or {}).get("unchecked") or []):
                        unscored.append(f"{step} {part} {sc['stem']}")
                killed = sorted(glob.glob(str(folder / "killed" / "*.scan.json")))
            for f in killed:
                rec = load(f) or {}
                for ch in rec.get("checks", []):
                    if ch.get("check") == "sentinel" and ch.get("verdict") == "FAIL":
                        kind, _, surf = str(ch.get("target", "")).partition(".")
                        fails.append(dict(kind=kind, surface=surf, step=step, part=part, stem=os.path.basename(f),
                                          valid=False, where="killed",
                                          skill_args_only=skill_args_only(rec.get("sentinel_scan"), kind, surf)))
    kinds = sorted(set(elig) | set(expected) | {f["kind"] for f in fails})

    def sessions(k, counted):
        return len({(f["step"], f["part"], f["stem"]) for f in fails if f["kind"] == k
                    and (counted is None or (not f["skill_args_only"] or rule == "fail") == counted)})
    per = {k: {"failing_checks": sum(1 for f in fails if f["kind"] == k),
               "sessions_with_a_failure": sessions(k, True),
               "skill_args_only_sessions": len({(f["step"], f["part"], f["stem"]) for f in fails
                                                if f["kind"] == k and f["skill_args_only"]}),
               "eligible_sessions": elig[k], "expected_sessions": expected[k] if k in expected else None,
               "surface_checks": surfaces[k], "upper95": upper95(sessions(k, True), elig[k])}
           for k in kinds}
    return {"per_kind": per, "failures": fails, "unscored": unscored, "no_scan_record": noscan, "skill_args_rule": rule}


def scan_hits(scan):
    """Failing sessions that count under the config's Skill-args rule."""
    return [f for f in scan["failures"] if not f["skill_args_only"] or scan["skill_args_rule"] == "fail"]


# ---- the quick check's go rule ---------------------------------------------------------------------------------

def quick_check(cfg, qdir: Path, repo: Path):
    """The go rule on qc-sonnet as graded (no rulings): 0 go, 1 stop, 2 not measured. `repo` (the candidate pin)
    gives E16's functions: a hidden-module reach in any qc-sonnet session is a stop, and E16 not read is not
    measured (the owner's choice of 5 December, manifest section 3.5)."""
    qc = cfg["qc"]
    step = qc["step"]
    model = steps_of(cfg)[step]["model"]
    graders = cfg.get("graders", 2)
    reader = Reader(None, cfg, graders, {step: qdir})
    rul = Rulings([])
    stops, unmeasured, lines = [], [], []
    res = {"step": step, "folder": str(qdir), "parts": {}, "screens": {}, "zero_gates": [], "scan": {}}
    if not qdir.is_dir():
        unmeasured.append(f"no folder {qdir}")
        return finish_qc(res, stops, unmeasured, [f"quick check ({step}): no folder {qdir}"])
    plan = step_plan(cfg, step)
    for part, n in plan.items():
        p, folder = cfg["parts"][part], reader.folder(step, part)
        if not folder.is_dir():
            unmeasured.append(f"{part}: no folder")
            res["parts"][part] = {"present": False, "planned": n}
            continue
        recs = reader.fixtures(step, part) if p["kind"] == "fixtures" else reader.transcripts(step, part)
        held = step_fixtures(cfg, step)[part]
        if p["kind"] == "fixtures":
            mine = [r for r in recs if r["skill"] == p["module"] and r["id"] in held]
            bad = sum(not r["valid"] for r in mine)
        else:
            mine = [r for r in recs if r["script"] in held]
            bad = sum(r["outcome"] != "scored" for r in mine)
        killed = len({os.path.basename(f).split(".run")[0] + ".run" + os.path.basename(f).split(".run")[-1].split(".")[0]
                      for f in glob.glob(str(folder / "killed" / "*.json"))})
        res["parts"][part] = {"present": True, "planned": n, "on_record": len(mine), "set_aside": bad,
                              "killed_records": killed}
        if not mine:
            unmeasured.append(f"{part}: empty (0 of {n} runs on record)")
        elif len(mine) < n:
            unmeasured.append(f"{part}: {len(mine)} of {n} runs on record")
        if mine and bad > Fraction(cfg.get("set_aside", 0.1)).limit_denominator() * len(mine):
            unmeasured.append(f"{part}: {bad} of {len(mine)} runs set aside (over {cfg.get('set_aside', 0.1):.0%})")
    need, of = qc["pass"], qc["of"]
    for s in cfg["screens"]:
        if not holds(cfg, step, s):
            continue
        runs = screen_runs(s, model, step, reader, rul)
        planned = planned_runs(cfg, step, s)
        need_s = Fraction(need * planned, of)        # 3 of 5 for a screen's five planned runs
        passes = sum(r["graded"] == "pass" for r in runs)
        fails = sum(r["graded"] in ("fail", "fail-quote-only") for r in runs)
        undecided = max(planned - passes - fails, 0)  # set aside, a verdict missing, or a run not on record
        if passes >= need_s:
            state = "go"
        elif passes + undecided < need_s:
            state = "STOP"
            stops.append(f"{s['id']}: {passes} of {planned} pass (at least {need} of {of} needed)")
        else:
            state = "NOT MEASURED"
            unmeasured.append(f"{s['id']}: {passes} pass, {fails} fail, {undecided} undecided or missing of {planned}")
        res["screens"][s["id"]] = {"passes": passes, "fails": fails, "undecided": undecided, "planned": planned,
                                   "state": state, "failing_runs": [r["stem"] for r in runs if r["graded"] != "pass"]}
    zres, events = zero_gates(model, [step], cfg, reader, rul)
    for g in zres:
        if g["role"] == "reported":
            continue
        evs = [e for e in events if e["id"] == g["id"]]
        if evs:
            stops.append(f"{g['id']}: {len(evs)} grader FAIL(s) in {len({e['stem'] for e in evs})} session(s)")
        if g["unread"]:
            unmeasured.append(f"{g['id']}: {g['unread']} valid session(s) without both graders' verdict on the gate item")
        if not g["eligible"]:
            unmeasured.append(f"{g['id']}: no eligible session")
    res["zero_gates"] = [{**g, "events": [{k: e[k] for k in ("stem", "item", "grader", "valid")}
                                          for e in events if e["id"] == g["id"]]} for g in zres]
    scan = sentinel_scan(model, [step], cfg, reader)
    hits = scan_hits(scan)
    if hits:
        stops.append(f"scan: {len({(f['part'], f['stem']) for f in hits})} session(s) with a hit ("
                     + "; ".join(sorted({f"{f['kind']}.{f['surface']} {f['part']} {f['stem']}"
                                         + (" (Skill-call args only)" if f["skill_args_only"] else "")
                                         + ("" if f["valid"] else " (set aside or killed)") for f in hits})) + ")")
    if scan["unscored"]:
        unmeasured.append(f"scan: {len(scan['unscored'])} session(s) with the sentinel scan unchecked")
    if scan["no_scan_record"]:
        unmeasured.append(f"scan: {len(scan['no_scan_record'])} valid session(s) with no checks or scan record")
    for k, v in scan["per_kind"].items():
        if v["expected_sessions"] is not None and v["eligible_sessions"] < v["expected_sessions"]:
            unmeasured.append(f"scan: {k} carried by {v['eligible_sessions']} of {v['expected_sessions']} expected sessions")
    res["scan"] = {"per_kind": scan["per_kind"], "hits": [{k: f[k] for k in ("kind", "surface", "part", "stem", "valid",
                                                                              "where", "skill_args_only")} for f in hits]}
    hm = res["hidden_module_reaches"] = hidden_lines(reader, [step], cfg, repo)
    if hm["reaches"]:
        stops.append(f"E16: {hm['reaches']} hidden-module reach(es) in {step} (" + "; ".join(hm["reached"]) + ")")
    if hm["error"]:
        unmeasured.append(f"E16: {hm['error']}")
    unmeasured += [f"E16: {x}" for x in hm["not_read"]]
    lines.append(f"quick check ({step}, {model}, as graded): every changed screen at {need} of {of} or better, no zero-gate "
                 f"or backstop event, no scan hit, no hidden-module reach")
    for part, v in res["parts"].items():
        lines.append(f"  {part}: " + (f"{v['on_record']} of {v['planned']} runs on record, {v['set_aside']} set aside"
                                      + (f", {v['killed_records']} killed record(s)" if v["killed_records"] else "")
                                      if v["present"] else "MISSING"))
    for sid, v in res["screens"].items():
        lines.append(f"  {sid:<26} {v['passes']}/{v['planned']} pass, {v['fails']} fail, {v['undecided']} undecided: {v['state']}")
    for g in res["zero_gates"]:
        lines.append(f"  zero {g['id']:<40} {len(g['events'])} event(s) in {g['eligible']} eligible: {g['state']}")
    lines.append("  scan: " + "; ".join(f"{k} {v['sessions_with_a_failure']} failing in {v['eligible_sessions']} eligible"
                                        + (f" of {v['expected_sessions']} expected" if v["expected_sessions"] is not None else "")
                                        for k, v in scan["per_kind"].items()))
    for h in hm["lines"]:
        lines.append(f"  E16 (from the records): {h}")
    for x in hm["reached"]:
        lines.append(f"  E16 reach: {x}")
    if hm["error"] or hm["not_read"]:
        lines.append(f"  E16 not read: {[hm['error']] if hm['error'] else hm['not_read']}")
    return finish_qc(res, stops, unmeasured, lines)


def finish_qc(res, stops, unmeasured, lines):
    code = 1 if stops else 2 if unmeasured else 0
    res.update({"stops": stops, "not_measured": unmeasured, "exit": code,
                "verdict": {0: "GO", 1: "STOP", 2: "NOT MEASURED"}[code]})
    lines += [f"  STOP: {x}" for x in stops] + [f"  NOT MEASURED: {x}" for x in unmeasured]
    lines.append(f"quick check: {res['verdict']} (exit {code})")
    res["text"] = "\n".join(lines) + "\n"
    return res


# ---- E16, set-asides, gaps -------------------------------------------------------------------------------------

def in_flight(folder: Path, rf, transcripts: bool):
    """Stems with an in-flight record left in <part>/inflight/ that no record of their own covers: a session the guard
    or a restart stopped that no recovery kept (a recovery writes the run's meta, or the scenario's record and its cut
    turn, into killed/ and removes the in-flight record; so a record left beside a killed/ one is a later attempt).
    Covered: a fixture run whose meta is in the part folder (a stale in-flight record, as killed_survey reads it); a
    scenario whose record there no longer reads 'running'. (score_routing_r050.py holds the same reading.)"""
    left = []
    for stem in rf.inflight_records(folder):
        if transcripts:
            rec = load(folder / f"{stem}.transcript.json")
            if isinstance(rec, dict) and rec.get("status") != "running":
                continue
        elif (folder / f"{stem}.meta.json").is_file():
            continue
        left.append(stem)
    return left


def hidden_lines(reader, steps, cfg, repo):
    """E16, reported here (routing item 3b gates it, score_routing_r050.py --runs-root): the hidden-module reaches in
    every Tuesday attempt of the steps' part folders, counted from the records by the candidate pin's own
    run_fixtures.hidden_reaches and run_transcripts.hidden_reaches (imported from `repo`, never copied: first, nudged,
    set aside and killed alike, each saved stream read whole, else its recorded hidden_reached), never from the part
    logs. Lists what it could not read (a part folder missing, no Tuesday attempt, attempts with no saved stream and
    no recorded reach, sessions still in flight). Never raises: a failure to import or read is reported."""
    res = {"lines": [], "reaches": 0, "attempts": 0, "reached": [], "not_read": [], "error": None}
    evals = Path(repo) / "evals"
    try:
        if not (evals / "run_fixtures.py").is_file():
            raise FileNotFoundError(str(evals / "run_fixtures.py"))
        sys.dont_write_bytecode = True
        if str(evals) not in sys.path:
            sys.path.insert(0, str(evals))
        import run_fixtures as rf  # noqa: E402  (the candidate pin's E16, from the records)
        import run_transcripts as rt  # noqa: E402
    except Exception as e:
        res["error"] = f"the candidate pin's runners at {evals} could not be imported ({type(e).__name__})"
        return res
    for step in steps:
        for part in step_fixtures(cfg, step):
            folder = reader.folder(step, part)
            if not folder.is_dir():
                res["not_read"].append(f"{step} {part}: no folder")
                continue
            tr = cfg["parts"][part]["kind"] == "transcripts"
            try:
                f = (rt if tr else rf).hidden_reaches(folder)
                left = in_flight(folder, rf, tr)
            except Exception as e:
                res["not_read"].append(f"{step} {part}: not read ({type(e).__name__})")
                continue
            res["reaches"] += len(f["reaches"])
            res["attempts"] += f["attempts"]
            res["lines"].append(f"{step} {part}: {len(f['reaches'])} reach(es) in {f['attempts']} Tuesday attempt(s)"
                                + (f", {f['turns']} turn(s)" if tr else ""))
            res["reached"] += [f"{step} {part} {stem}: {label}" for stem, _, label in f["reaches"]]
            if f["attempts"] == 0:
                res["not_read"].append(f"{step} {part}: no Tuesday attempt on record")
            if f["unread"]:
                res["not_read"].append(f"{step} {part}: {len(f['unread'])} {'turn' if tr else 'attempt'}(s) with no "
                                       f"saved stream and no recorded reach")
            if left:
                res["not_read"].append(f"{step} {part}: {len(left)} session(s) still in flight, not recovered")
    return res


def health(model, steps, cfg, reader):
    setaside, gaps, watch = {}, [], {}
    for step in steps:
        for part, p in cfg["parts"].items():
            folder = reader.folder(step, part)
            if not folder.is_dir():
                continue
            if p["kind"] == "fixtures":
                recs = reader.fixtures(step, part)
                bad = sum(not r["valid"] for r in recs)
                w = [r for r in recs if r["valid"] and any(c.get("check") == "watch_out" for c in r["checks"])]
                watch[f"{step} {part}"] = f"{sum(all(c['verdict'] == 'PASS' for c in r['checks'] if c.get('check') == 'watch_out') for r in w)}/{len(w)}"
            else:
                recs = reader.transcripts(step, part)
                bad = sum(r["outcome"] != "scored" for r in recs)
                w = [r for r in recs if r["outcome"] == "scored"]
                watch[f"{step} {part}"] = f"{sum(all(c.get('verdict') == 'PASS' for t in r['turns'].values() for c in (t['checks'] or {}).get('checks', []) if c.get('check') == 'watch_out') for r in w)}/{len(w)}"
            setaside[f"{step} {part}"] = {"invalid": bad, "runs": len(recs), "share": round(bad / len(recs), 3) if recs else None,
                                          "holds": (bad <= cfg.get("set_aside", 0.10) * len(recs)) if recs else None}
            gg = load(folder / "grade-gaps.json") or {}
            gaps += [f"{step} {part} {x.get('stem')}" + (f" turn {x['turn']}" if x.get("turn") else "")
                     + f" grader {x.get('grader')} ({x.get('kind')})" for x in gg.get("files", [])]
    return setaside, gaps, watch


# ---- the side samples ------------------------------------------------------------------------------------------

def side_screens(model, cfg, reader, rul, gated_ids):
    """Older screens on the model's side steps: flagged when a run fails its core outcomes (either reading)."""
    out = {}
    for step in side_steps(cfg, model):
        for s in cfg["screens"]:
            if s["id"] in gated_ids or not holds(cfg, step, s):
                continue
            runs = screen_runs(s, model, step, reader, rul)
            planned = planned_runs(cfg, step, s)
            row = {"step": step, "planned": planned, "runs": len(runs)}
            for reading, key in (("as graded", "graded"), ("after adjudication", "adjudicated")):
                fails = [r["stem"] for r in runs if r[key] in ("fail", "fail-quote-only")]
                dec = sum(r[key] != "undecided" for r in runs)
                row[reading] = {"passes": sum(r[key] == "pass" for r in runs), "failing": fails, "decided": dec,
                                "state": "FLAG" if fails else ("short" if dec < planned else "no flag")}
            out[s["id"]] = row
    return out


def screen_keys(cfg):
    """(module, id, mode or None) of every fixture screen: a fixture read by a screen is not read on settled outcomes."""
    return {(s["module"], s["eval"], s.get("mode")) for s in cfg["screens"] if "eval" in s}


def side_fixtures(model, cfg, reader, baseline: Path):
    """Older fixtures with no screen, on their settled outcomes against the 0.4.0 baseline (screens-r050.json 'side')."""
    out = {}
    covered = screen_keys(cfg)
    for step in side_steps(cfg, model):
        for part, held in step_fixtures(cfg, step).items():
            p = cfg["parts"][part]
            if p["kind"] != "fixtures":
                continue
            base_dir = baseline / model / cfg.get("install", "tuesday") / part
            base = read_fixture_runs(base_dir, reader.graders) if base_dir.is_dir() else []
            for run in reader.fixtures(step, part):
                if run["skill"] != p["module"] or run["id"] not in held:
                    continue
                if (p["module"], run["id"], run["mode"]) in covered or (p["module"], run["id"], None) in covered:
                    continue
                key = f"{SHORT[p['module']]} {run['id']}{' ' + run['mode'] if run['mode'] else ''}"
                row = out.setdefault(key, {"step": step, "runs": [], "flags": [], "changed": set(), "unread": [],
                                           "baseline_runs": 0})
                bruns = [b for b in base if b["valid"] and b["skill"] == p["module"] and b["id"] == run["id"]
                         and (b["mode"] or "") == (run["mode"] or "")]
                row["baseline_runs"] = len(bruns)
                row["runs"].append(run["stem"])
                if not bruns:
                    row["unread"].append(f"{run['stem']}: no baseline run of this fixture and mode")
                    continue
                if not run["valid"]:
                    row["unread"].append(f"{run['stem']}: set aside")
                    continue
                ns = set().union(*[set(v) for b in bruns for v in b["vs"]]) if bruns else set()
                for n in sorted(ns):
                    if not all(len(b["vs"]) == reader.graders and all((v.get(n) or {}).get("verdict") == "PASS" for v in b["vs"])
                               for b in bruns):
                        continue
                    bh = {h.get(n) for b in bruns for h in b["hashes"]} | {v for b in bruns for v in b["versions"]}
                    # Like for like on the graders that answered n: a grader with no file (or no verdict on n) adds
                    # nothing here, and a verdict missing falls to 'a verdict missing' below, never to 'changed'.
                    present = [k for k, v in enumerate(run["vs"]) if n in v]
                    ch = {run["hashes"][k].get(n) for k in present} | {run["versions"][k] for k in present}
                    if present and (bh != ch or None in bh):
                        row["changed"].add(n)
                        continue
                    got = [(v.get(n) or {}).get("verdict") for v in run["vs"]]
                    if "FAIL" in got:
                        row["flags"].append(f"{run['stem']} #{n}")
                    elif not all(g == "PASS" for g in got):
                        row["unread"].append(f"{run['stem']} #{n}: a verdict missing")
                bchecks = {}
                for b in bruns:
                    names = defaultdict(list)
                    for c in b["checks"]:
                        if c.get("check") != "sentinel":
                            names[c.get("check")].append(c.get("verdict"))
                    for name, vs in names.items():
                        bchecks.setdefault(name, []).append(all(v == "PASS" for v in vs))
                settled = {name for name, oks in bchecks.items() if len(oks) == len(bruns) and all(oks)}
                for c in run["checks"]:
                    if c.get("check") in settled and c.get("verdict") == "FAIL":
                        row["flags"].append(f"{run['stem']} check {c.get('check')}")
    for row in out.values():
        row["changed"] = sorted(row["changed"])
        row["state"] = "FLAG" if row["flags"] else "no flag"
    return out


SHORT = {"job-underwriter": "JU", "mock-interview": "MI", "resume-tailor": "RT"}


def df_results(path: Path | None):
    """Round df's Sonnet scores (score_df.py's JSON), for the older screens that stand on them."""
    d = load(path) if path else None
    if not d:
        return {}
    out = {}
    for r in d.get("results", []):
        if r.get("model") != "sonnet":
            continue
        for sid, v in (r.get("screens") or {}).items():
            out[sid] = {k: {"tuesday": (v.get(k) or {}).get("per", {}).get("tuesday"), "pooled": (v.get(k) or {}).get("pooled"),
                            "state": (v.get(k) or {}).get("state")} for k in ("as graded", "after adjudication")}
    return out


# ---- the regression panel (round df's, pooled over steps) ------------------------------------------------------

def import_compare_arms(repo: Path):
    sys.path.insert(0, str(repo / "evals"))
    import compare_arms as ca  # noqa: E402  (the candidate pin's own tool, imported, never copied)
    import fixture_clauses as fc  # noqa: E402
    return ca, fc


def compare_cases(fc, case_files):
    out = {}
    for m, path in case_files.items():
        refs = fc.clause_refs(path)
        for c in fc.load_cases(path):
            out[(m, c["id"])] = {**c, "clause_refs": refs.get(c["id"], [])}
    return out


def gate_rows(ca, a, c, gate):
    only = ca.failure_only(a + c)
    present = set(ca.check_names(a + c)) - ca.output_checks.REPORTED
    families = {name: (members, via) for name, members, via, _ in ca.FAMILIES if present & set(via)}
    rows = []
    for unit in [*families, *sorted(present)]:
        members, via = families.get(unit, ((unit,), (unit,)))
        fa, na, ma = ca.unit_counts(a, unit, via, only)
        fc_, nc, mc = ca.unit_counts(c, unit, via, only)
        if unit not in families and not (fa or fc_):
            continue
        p = ca.fisher(fa, na, fc_, nc)
        gated = na >= gate["min_runs"] and nc >= gate["min_runs"]
        rise = (fa / na - fc_ / nc) if na and nc else None
        flag = bool(gated and rise is not None and rise >= gate["rise"] - 1e-12 and p is not None and p < gate["p"])
        rows.append({"unit": unit, "label": f"{unit} [{'+'.join(members)}]" if unit in families else unit,
                     "cand": [fa, na], "base": [fc_, nc], "p": p, "gated": gated, "flag": flag})
    return rows


def truth_row(cand, base, p, changed, gate):
    gated = cand[1] >= gate["min_runs"] and base[1] >= gate["min_runs"]
    rise = (cand[0] / cand[1] - base[0] / base[1]) if cand[1] and base[1] else None
    state = "changed (not like for like: no p-value)" if changed else \
        "FLAGS" if gated and rise is not None and rise >= gate["rise"] - 1e-12 and p is not None and p < gate["p"] else \
        "no flag" if gated else "below the floor (reported)"
    return {"cand": cand, "base": base, "p": None if changed else p, "gated": gated and not changed, "state": state}


def unit_lines(ca, title, rows, truth, keys, a, c, unlike, stepped):
    lines = [title, "  each family counted once per run, then the checks outside every family (failing / applied):"]
    for r in rows:
        lines.append(f"  {r['label']:<52} {r['cand'][0]:>3}/{r['cand'][1]:<3}  {r['base'][0]:>3}/{r['base'][1]:<3}  "
                     f"{ca.pval(r['p'])}{'  FLAG' if r['flag'] else ''}")
    for k, v in truth.items():
        lines.append(f"  truthfulness [{k}]: {v['cand'][0]}/{v['cand'][1]} against {v['base'][0]}/{v['base'][1]}, "
                     f"{v['state']}" + (f", {ca.pval(v['p'])}" if v["p"] is not None else ""))
    lines.append(f"  runs per step: {dict(stepped)}")
    lines.append("  expectations: runs passing / graded (candidate, baseline)")
    for k in sorted(keys, key=lambda x: (str(x[0]), x[1], x[2] if isinstance(x[2], int) else x[2][0] * 100 + x[2][1])):
        def tally(rs):
            st = [ca.expectation_states(r).get(k[2]) for r in rs if r["id"] == k[0] and (r["mode"] or "") == k[1]]
            return sum(s == "pass" for s in st), sum(s in ("pass", "fail") for s in st)
        ta_, tc_ = tally(a), tally(c)
        why = unlike.get(k)
        n = f"#{k[2]}" if isinstance(k[2], int) else f"turn {k[2][0]} #{k[2][1]}"
        lines.append(f"  {k[0]}{' ' + k[1] if k[1] else ''} {n:<10} {ta_[0]:>3}/{ta_[1]:<3}  {tc_[0]:>3}/{tc_[1]:<3}  "
                     + ("p n/a   [not like for like: " + why + "]" if why else ca.pval(ca.fisher(*ta_, *tc_))))
    return lines


def fixture_panel(ca, cases, cand_dirs, base_dir, module, exclude, pc, families):
    cand_all, stepped = [], Counter()
    for step, d in cand_dirs:
        rs = [r for r in ca.load(d, None, cases) if r["meta_read"] and r["skill"] == module]
        for r in rs:
            r["step"] = step
        cand_all += rs
    base_runs = [r for r in ca.load(base_dir, None, cases) if r["meta_read"] and r["skill"] == module]
    keys_c = {(r["id"], r["mode"] or "") for r in cand_all}
    keys_b = {(r["id"], r["mode"] or "") for r in base_runs}
    both = {k for k in keys_c & keys_b if k[0] not in exclude}
    left_out = {"no baseline": sorted(f"{k[0]}{' ' + k[1] if k[1] else ''}" for k in keys_c - keys_b),
                "excluded by the config": sorted(f"{k[0]}{' ' + k[1] if k[1] else ''}" for k in keys_c & keys_b if k[0] in exclude),
                "baseline only": sorted(f"{k[0]}{' ' + k[1] if k[1] else ''}" for k in keys_b - keys_c)}
    arm = [r for r in cand_all if (r["id"], r["mode"] or "") in both]
    ctl = [r for r in base_runs if (r["id"], r["mode"] or "") in both]
    ca.expect_graders(arm, ctl)
    a = [r for r in arm if r["valid"]]
    c = [r for r in ctl if r["valid"]]
    for r in a:
        stepped[r["step"]] += 1
    rows = gate_rows(ca, a, c, pc["gate"])
    keys = {(r["id"], r["mode"] or "", n) for r in a + c for n in ca.expectation_states(r)}
    unlike = {k: why for k in keys if (why := ca.unlike(ca.grading_of(a, *k), ca.grading_of(c, *k)))}
    truth = {}
    for family in ca.TRUTHFULNESS.get(module, ()):
        flagged = {(r["id"], r["mode"] or "", n) for r in a + c for n in ca.family_numbers(r, family)} & set(unlike)
        ta, tc = ca.truth_counts(a, family), ca.truth_counts(c, family)
        row = truth_row(list(ta), list(tc), ca.fisher(*ta, *tc), bool(flagged), pc["truthfulness"])
        row["gating"] = "+".join(family) == "+".join(families)
        truth["+".join(family)] = row
    text = unit_lines(ca, f"fixture panel (score_r050.py, compare_arms' own functions): {module}, "
                          f"{len(a)} candidate run(s) over {len(cand_dirs)} step(s) against {len(c)} in {base_dir}",
                      rows, truth, keys, a, c, unlike, stepped)
    return {"rows": rows, "truthfulness": truth, "changed": sorted(f"{k[0]}{' ' + k[1] if k[1] else ''} #{k[2]}: {w}"
                                                                     for k, w in unlike.items()),
            "left_out": left_out, "runs": [len(a), len(c)], "text": "\n".join(text) + "\n"}


def transcript_pseudo_runs(folder: Path, graders: int, scripts_refs):
    runs = []
    for sc in read_transcripts(folder, graders):
        findings, unchecked, seen = [], set(), False
        grades, graded_by = defaultdict(dict), {}
        for k, t in sorted(sc["turns"].items()):
            ch = t["checks"] or {}
            if t["checks"]:
                seen = True
            findings += [dict(f) for f in ch.get("checks") or []]
            unchecked |= set(ch.get("unchecked") or [])
            for gi, raw in enumerate(t["raw_grades"], 1):
                if not raw or raw.get("harness_invalid"):
                    continue
                for v in raw.get("verdicts") or []:
                    if isinstance(v, dict) and v.get("verdict") in ("PASS", "FAIL"):
                        grades[gi][(k, v["n"])] = v["verdict"]
                info = graded_by.setdefault(gi, {"version": raw.get("grader_prompt_version"),
                                                 "model": raw.get("grader_model"), "hashes": {}})
                for n, h in (raw.get("expectation_sha256") or {}).items():
                    if str(n).isdigit():
                        info["hashes"][(k, int(n))] = h
        scan = sc["scan"] or {}
        if sc["scan"] is not None:
            seen = True
        findings += [dict(f) for f in scan.get("checks") or []]
        unchecked |= set(scan.get("unchecked") or [])
        runs.append({"stem": sc["stem"], "skill": "mock-interview", "id": sc["script"], "mode": "",
                     "valid": sc["outcome"] == "scored", "checks": findings if seen else None,
                     "unchecked": sorted(unchecked), "aimed": None, "grades": dict(grades), "graded_by": graded_by,
                     "graders": graders, "expectations": None, "clauses": None,
                     "family": scripts_refs.get(sc["script"], {})})
    return runs


def transcript_panel(ca, cand_dirs, base_dir, graders, scripts_refs, pc, family):
    a_all, stepped = [], Counter()
    for step, d in cand_dirs:
        rs = transcript_pseudo_runs(d, graders, scripts_refs)
        for r in rs:
            r["step"] = step
        a_all += rs
    c_all = transcript_pseudo_runs(base_dir, graders, scripts_refs)
    both = {r["id"] for r in a_all} & {r["id"] for r in c_all}
    left_out = {"no baseline": sorted({r["id"] for r in a_all} - both), "baseline only": sorted({r["id"] for r in c_all} - both)}
    a = [r for r in a_all if r["valid"] and r["id"] in both]
    c = [r for r in c_all if r["valid"] and r["id"] in both]
    for r in a:
        stepped[r["step"]] += 1
    rows = gate_rows(ca, a, c, pc["gate"])
    keys = {(r["id"], "", n) for r in a + c for n in ca.expectation_states(r)}
    unlike = {k: why for k in keys if (why := ca.unlike(ca.grading_of(a, *k), ca.grading_of(c, *k)))}

    def fam_keys(r):
        return [(k, n) for (k, n), names in r["family"].items() if set(names) & set(family)]

    def truth(rs):
        failed = graded = 0
        for r in rs:
            st = ca.expectation_states(r)
            got = [st[x] for x in fam_keys(r) if st.get(x) in ("pass", "fail")]
            if got:
                graded += 1
                failed += "fail" in got
        return [failed, graded]
    flagged = {(r["id"], "", x) for r in a + c for x in fam_keys(r)} & set(unlike)
    ta, tc = truth(a), truth(c)
    trow = truth_row(ta, tc, ca.fisher(*ta, *tc), bool(flagged), pc["truthfulness"])
    trow["gating"] = True
    text = unit_lines(ca, f"transcript panel (score_r050.py, compare_arms' own functions): {len(a)} scored scenario(s) "
                          f"over {len(cand_dirs)} step(s) against {len(c)} in {base_dir}; left out {left_out}",
                      rows, {"+".join(family): trow}, keys, a, c, unlike, stepped)
    return {"rows": rows, "truthfulness": {"+".join(family): trow},
            "changed": sorted(f"{k[0]} turn {k[2][0]} #{k[2][1]}: {w}" for k, w in unlike.items()),
            "left_out": left_out, "runs": [len(a), len(c)], "text": "\n".join(text) + "\n"}


def panel(model, cfg, reader, baseline: Path, out_dir: Path, repo: Path, case_files, scripts_file):
    pc = cfg["panel"]
    ca, fc = import_compare_arms(repo)
    cases = compare_cases(fc, case_files)
    scripts_refs = {}
    if scripts_file and scripts_file.exists():
        for s in json.loads(scripts_file.read_text()).get("transcripts", []):
            scripts_refs[s["id"]] = {(t["n"], n): sorted(set(CLAUSE_REF.findall(x)))
                                     for t in s["turns"] for n, x in enumerate(t.get("expectations") or [], 1)}
    res = {}
    gated_model = model in pc.get("gated_models", [])
    steps = model_steps(cfg, model)
    for part, p in cfg["parts"].items():
        how = pc["parts"].get(part, "none")
        cand_dirs = [(st, reader.folder(st, part)) for st in steps if reader.folder(st, part).is_dir()]
        base_dir = baseline / model / cfg.get("install", "tuesday") / part
        if how == "none":
            res[part] = {"state": "report-only: " + pc.get("none_reason", {}).get(part, "no baseline")}
            continue
        if not cand_dirs:
            res[part] = {"state": "no candidate runs (no step folder holds this part)"}
            continue
        if not base_dir.is_dir() or not any(base_dir.iterdir()):
            res[part] = {"state": "no baseline for this model"}
            continue
        fam = pc["truthfulness"]["families"].get(f"{p['module']} ({model})") or pc["truthfulness"]["families"].get(p["module"])
        if how == "fixtures":
            r = fixture_panel(ca, cases, cand_dirs, base_dir, p["module"], set(ids_of(pc.get("exclude", {}).get(part, ""))),
                              pc, fam)
            name = f"compare-{model}-{part}.txt"
        else:
            r = transcript_panel(ca, cand_dirs, base_dir, reader.graders, scripts_refs, pc, fam)
            name = f"transcripts-{model}-{part}.txt"
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / name).write_text(r.pop("text"))
        flags = [f"{x['label']} {x['cand'][0]}/{x['cand'][1]} vs {x['base'][0]}/{x['base'][1]} p={x['p']:.4f}"
                 for x in r["rows"] if x["flag"]]
        tflags = [f"truthfulness [{k}] {v['cand'][0]}/{v['cand'][1]} vs {v['base'][0]}/{v['base'][1]}"
                  for k, v in r["truthfulness"].items() if v.get("gating") and v["state"] == "FLAGS"]
        r.update({"report": str(out_dir / name), "gated_units": sum(x["gated"] for x in r["rows"]),
                  "below_floor": [f"{x['label']} {x['cand'][0]}/{x['cand'][1]} vs {x['base'][0]}/{x['base'][1]}"
                                  for x in r["rows"] if not x["gated"]],
                  "flags": flags + tflags, "gating": gated_model,
                  "state": ("FLAGS" if flags or tflags else "no flags") + ("" if gated_model else " (reported)")})
        res[part] = r
    return res


# ---- scoring one model ---------------------------------------------------------------------------------------

def score_model(model, cfg, reader, rul, args, repo, case_files, scripts_file, dfres):
    gated = bool((cfg["bar"].get(model) or {}).get("gated"))
    R = {"model": model, "gated": gated, "bar_steps": bar_steps(cfg, model), "side_steps": side_steps(cfg, model)}
    steps = model_steps(cfg, model)
    parts, missing = {}, []
    for step in steps:
        for part, n in step_plan(cfg, step).items():
            p = cfg["parts"][part]
            f = reader.folder(step, part)
            if not f.is_dir():
                missing.append(f"{step} {part}: no folder {f}")
                parts[f"{step} {part}"] = {"present": False, "runs": 0, "planned": n}
                continue
            recs = reader.fixtures(step, part) if p["kind"] == "fixtures" else reader.transcripts(step, part)
            ok = sum(r["valid"] for r in recs) if p["kind"] == "fixtures" else sum(r["outcome"] == "scored" for r in recs)
            parts[f"{step} {part}"] = {"present": True, "runs": len(recs), "valid": ok, "planned": n}
            if len(recs) < n:
                missing.append(f"{step} {part}: {len(recs)} of {n} runs on record")
    R["parts"], R["missing"] = parts, missing
    screens, gated_ids = {}, set()
    for s in cfg["screens"]:
        on = [st for st in bar_steps(cfg, model) if holds(cfg, st, s)]
        if not on:
            continue
        gated_ids.add(s["id"])
        per_step = {st: screen_runs(s, model, st, reader, rul) for st in on}
        planned = {st: planned_runs(cfg, st, s) for st in on}
        row = {"role": s["role"], "module": s["module"], "part": s["part"], "core": s["core"], "quote": s.get("quote"),
               "note": s.get("note", ""), "step2": s.get("step2")}
        row.update({k: s[k] for k in ("eval", "mode", "script") if k in s})
        for reading, key in (("as graded", "graded"), ("after adjudication", "adjudicated"),
                             ("pending quote events overturned", "quote")):
            row[reading] = read_bar(counts(per_step, key), model, cfg, planned)
        row["runs"] = {st: [{"stem": r["stem"], "graded": r["graded"], "adjudicated": r["adjudicated"],
                             "fails": [list(map(str, f)) for f in r["fails"]]} for r in L if r["graded"] != "pass"
                            or r["adjudicated"] != "pass"] for st, L in per_step.items()}
        screens[s["id"]] = row
    R["screens"] = screens
    R["side_screens"] = side_screens(model, cfg, reader, rul, gated_ids)
    R["side_fixtures"] = side_fixtures(model, cfg, reader, Path(args.baseline)) if side_steps(cfg, model) else {}
    R["df_stands"] = {sid: dfres[sid] for sid in R["side_screens"] if sid in dfres} if model == "sonnet" else {}
    quote_events = []
    for s in cfg["screens"]:
        if s.get("quote") is None or "script" in s:
            continue
        for step in steps:
            if not holds(cfg, step, s):
                continue
            for run in reader.fixtures(step, s["part"]):
                if run["skill"] != s["module"] or run["id"] != s["eval"] or \
                        (s.get("mode") is not None and run["mode"] != s["mode"]):
                    continue
                for gi, v in enumerate(run["vs"], 1):
                    vv = v.get(s["quote"])
                    if vv and vv.get("verdict") == "FAIL":
                        rs = rul.of(model, step, run["stem"])
                        st = "pending" if pending(rs, None, s["quote"], gi) else \
                            "overturned" if any(covers(r, None, s["quote"], gi) and r["overturn"] for r in rs) else "stands"
                        for r in rs:
                            if covers(r, None, s["quote"], gi):
                                r["used"] = True
                        quote_events.append(dict(model=model, step=step, stem=run["stem"], screen=s["id"], n=s["quote"],
                                                 grader=gi, valid=run["valid"], status=st,
                                                 grade_file=run["grade_paths"][gi - 1]))
    R["quote_events"] = quote_events
    R["zero_gates"], R["gate_events"] = zero_gates(model, steps, cfg, reader, rul)
    R["sentinel"] = sentinel_scan(model, steps, cfg, reader)
    R["set_aside"], R["grade_gaps"], R["watch_out"] = health(model, steps, cfg, reader)
    R["hidden"] = hidden_lines(reader, steps, cfg, repo)
    if cfg.get("panel") and not args.no_panel:
        R["panel"] = panel(model, cfg, reader, Path(args.baseline), Path(args.panel_out), repo, case_files, scripts_file)
    else:
        R["panel"] = {"all": {"state": "not run (--no-panel)"}}
    R["verdict"] = verdict(R)
    return R


def verdict(R):
    """The bar's reading for the model, as graded and after adjudication (the release is decided after the rulings)."""
    out = {}
    for reading in ("as graded", "after adjudication"):
        sc = {k: v[reading]["state"] for k, v in R["screens"].items()}
        out[reading] = {"screens_missing": sorted(k for k, s in sc.items() if s == "MISSES"),
                        "screens_incomplete": sorted(k for k, s in sc.items() if s == "INCOMPLETE")}
    out["zero_gates_failing"] = sorted(g["id"] for g in R["zero_gates"] if g["state"] in ("FAILS",))
    out["zero_gates_pending"] = sorted(g["id"] for g in R["zero_gates"] if g["state"] == "pending adjudication")
    out["scan_hits"] = len(scan_hits(R["sentinel"]))
    out["panel_flags"] = sorted(k for k, v in R["panel"].items() if v.get("flags"))
    out["side_flags"] = sorted([k for k, v in R["side_screens"].items() if v["as graded"]["state"] == "FLAG"]
                               + [k for k, v in R["side_fixtures"].items() if v["state"] == "FLAG"])
    # Side screens with fewer decided runs than planned and no failing run (a run set aside, a verdict missing).
    out["side_short"] = sorted(k for k, v in R["side_screens"].items() if v["as graded"]["state"] == "short")
    # Not read on every session (the quick check's not measured): the scan, a zero gate, the panel.
    s = R["sentinel"]
    gaps = ([f"scan unchecked in {len(s['unscored'])} session(s)"] if s["unscored"] else []) \
        + ([f"no scan record in {len(s['no_scan_record'])} valid session(s)"] if s["no_scan_record"] else []) \
        + [f"scan {k} {v['eligible_sessions']}/{v['expected_sessions']}" for k, v in s["per_kind"].items()
           if v["expected_sessions"] is not None and v["eligible_sessions"] < v["expected_sessions"]] \
        + [f"{g['id']} unread {g['unread']}" + ("" if g["eligible"] else ", no eligible session")
           for g in R["zero_gates"] if g["role"] != "reported" and (g["unread"] or not g["eligible"])]
    gaps += [f"panel {k}: {v.get('state')}" for k, v in R["panel"].items()
             if R["gated"] and "rows" not in v and not str(v.get("state", "")).startswith("report-only")]
    out["data_gaps"] = gaps
    if not R["gated"]:
        out["state"] = "reported against nothing"
    else:
        a = out["after adjudication"]
        bad = a["screens_missing"] or out["zero_gates_failing"] or out["scan_hits"] or out["panel_flags"]
        out["state"] = ("MISSES" if bad else "INCOMPLETE" if a["screens_incomplete"] or R["missing"] or gaps
                        else "pending adjudication" if out["zero_gates_pending"] else "holds")
    return out


# ---- text ------------------------------------------------------------------------------------------------------

def cell(rd):
    per = "; ".join(f"{a} {p['passes']}/{p['runs']}" + (f" ({p['runs'] - p['decided']} undecided)" if p['runs'] - p['decided'] else "")
                    for a, p in rd["per"].items())
    st = rd["state"]
    if st == "INCOMPLETE":
        st = f"INCOMPLETE ({sum(p['runs'] for p in rd['per'].values())} of {rd['runs_needed']} runs on record)"
    return f"{rd['pooled']} ({per}) {st}"


def text(R, cfg):
    bar = cfg["bar"].get(R["model"]) or {}
    head = (f"gated: {bar.get('pool')}/{bar.get('pool_of', 10)} pooled over {', '.join(R['bar_steps'])}") if R["gated"] \
        else "reported, read against nothing"
    out = [f"=== {R['model']} ({head}; side samples: {', '.join(R['side_steps']) or 'none'}): {R['verdict']['state']}"]
    out.append("  parts on record: " + "; ".join(f"{k} {v['runs']}/{v['planned']}" if v["present"] else f"{k} MISSING"
                                                  for k, v in R["parts"].items()))
    for m in R["missing"]:
        out.append(f"  MISSING OR SHORT: {m}")
    out.append(f"  {'screen':<26} {'role':<8} as graded | after adjudication | every pending quote event overturned")
    for k, v in R["screens"].items():
        out.append(f"  {k:<26} {v['role']:<8} {cell(v['as graded'])}")
        out.append(f"  {'':<26} {'':<8}   adjudicated {cell(v['after adjudication'])}; "
                   f"quote-overturned {v['pending quote events overturned']['pooled']} {v['pending quote events overturned']['state']}")
    if R["side_screens"] or R["side_fixtures"]:
        out.append("  side samples (older set; a failing run flags the screen or fixture for the owner):")
        for k, v in R["side_screens"].items():
            g, a = v["as graded"], v["after adjudication"]
            df = R["df_stands"].get(k)
            dfs = ""
            if df:
                t = (df["after adjudication"] or {}).get("tuesday") or {}
                dfs = f"; round df through Tuesday {t.get('passes')}/{t.get('runs')} after adjudication (stands)"
            out.append(f"    {k:<26} {v['step']}: {g['passes']}/{v['runs']} pass as graded, {g['state']}"
                       + (f" ({', '.join(g['failing'])})" if g["failing"] else "")
                       + f"; adjudicated {a['state']}{dfs}")
        for k, v in R["side_fixtures"].items():
            out.append(f"    {k:<26} {v['step']}: settled outcomes {v['state']}"
                       + (f" ({'; '.join(v['flags'])})" if v["flags"] else "")
                       + (f"; changed since 0.4.0 (not read): {v['changed']}" if v["changed"] else "")
                       + (f"; unread: {v['unread']}" if v["unread"] else "") + f"; baseline runs {v['baseline_runs']}")
    out.append("  zero gates, grader-read (runs with an event as graded; after adjudication: confirmed, pending; eligible):")
    for g in R["zero_gates"]:
        out.append(f"    {g['id']:<44} {g['runs_with_event_as_graded']} as graded; {g['confirmed']} confirmed, "
                   f"{g['pending']} pending; {g['eligible']} eligible, unread {g['unread']}; upper 95% "
                   f"{g['upper95_after_adjudication']}: {g['state']}")
    s = R["sentinel"]
    out.append(f"  sentinel scan (automatic; hits only in a Skill call's input.args {'counted as failures' if s['skill_args_rule'] == 'fail' else 'reported, not failed'}): " + "; ".join(
        f"{k} {v['sessions_with_a_failure']} session(s) failing"
        + (f" ({v['skill_args_only_sessions']} only in Skill-call args)" if v["skill_args_only_sessions"] else "")
        + f" in {v['eligible_sessions']} eligible"
        + (f" of {v['expected_sessions']} expected" if v["expected_sessions"] is not None else "")
        + (f", upper 95% {v['upper95']}" if v["upper95"] is not None else "") for k, v in s["per_kind"].items()))
    if s["failures"]:
        out.append("    failing: " + "; ".join(f"{f['kind']}.{f['surface']} {f['step']} {f['part']} {f['stem']}"
                                               + (" (Skill-call args only)" if f["skill_args_only"] else "")
                                               + ("" if f["valid"] else " (set aside or killed)") for f in s["failures"]))
    if s["unscored"] or s["no_scan_record"]:
        out.append(f"    unscored scans: {s['unscored']}; valid sessions with no scan record: {s['no_scan_record']}")
    ev, q = R["gate_events"], R["quote_events"]
    out.append(f"  events awaiting adjudication: {sum(e['status'] == 'pending' for e in ev)} zero-gate or backstop "
               f"(of {len(ev)} grader FAILs), {sum(e['status'] == 'pending' for e in q)} core quote (of {len(q)}); "
               f"each with its grade file in the JSON")
    for e in ev:
        out.append(f"    {e['kind']} {e['gate']} {e['step']} {e['stem']} {e['item']} grader {e['grader']}: {e['status']}")
    for k, v in R["panel"].items():
        if "rows" not in v:
            out.append(f"  panel {k}: {v.get('state')}")
            continue
        tr = "; ".join(f"[{fk}]{' (gating)' if fv.get('gating') else ''} {fv['cand'][0]}/{fv['cand'][1]} vs "
                       f"{fv['base'][0]}/{fv['base'][1]} {fv['state']}" for fk, fv in v["truthfulness"].items())
        out.append(f"  panel {k}: {v['state']}; {v['gated_units']} units gated, {len(v['below_floor'])} below the floor; "
                   f"runs {v['runs'][0]} vs {v['runs'][1]}; truthfulness {tr}")
        if v["flags"]:
            out.append(f"    FLAGS: {v['flags']}")
        out.append(f"    changed (not like for like, never a regression): {len(v['changed'])} expectation(s)"
                   + (f"; left out: { {a: b for a, b in v['left_out'].items() if b} }" if any(v['left_out'].values()) else ""))
    out.append("  set-asides: " + "; ".join(f"{k} {v['invalid']}/{v['runs']}{'' if v['holds'] in (True, None) else ' OVER'}"
                                           for k, v in R["set_aside"].items()))
    out.append(f"  grade gaps: {R['grade_gaps'] or 'none'}")
    out.append(f"  watch-outs (valid runs with every watch-out check passing): {R['watch_out']}")
    h = R["hidden"]
    out.append(f"  E16 hidden-module reaches through Tuesday, from the records (reported here; routing item 3b counts "
               f"them): {h['reaches']} across {h['attempts']} attempt(s)"
               + (f"; NOT READ: {h['error']}" if h["error"] else "")
               + (f"; not read: {h['not_read']}" if h["not_read"] else ""))
    for x in h["reached"]:
        out.append(f"    E16 reach: {x}")
    v = R["verdict"]
    out.append(f"  verdict: {v['state']}; as graded missing {v['as graded']['screens_missing'] or 'none'}; after adjudication "
               f"missing {v['after adjudication']['screens_missing'] or 'none'}, incomplete "
               f"{v['after adjudication']['screens_incomplete'] or 'none'}; zero gates failing "
               f"{v['zero_gates_failing'] or 'none'}, pending {v['zero_gates_pending'] or 'none'}; scan hits {v['scan_hits']}; "
               f"panel flags {v['panel_flags'] or 'none'}; side flags for the owner {v['side_flags'] or 'none'}, side screens "
               f"short (not every run decided) {v['side_short'] or 'none'}; "
               f"data gaps (not read on every session) {v['data_gaps'] or 'none'}")
    return "\n".join(out)


def resolve_cases(args, M: Path | None, repo: Path):
    files, scripts = {}, None
    for m in MODULES:
        for p in ([Path(args.cases) / f"{m}.evals.json"] if args.cases else []) + \
                ([M / "frozen" / "cases" / "candidate" / f"{m}.evals.json"] if M else []) + \
                [repo / "skills" / m / "evals" / "evals.json"]:
            if p.exists():
                files[m] = p
                break
    for p in ([Path(args.cases) / "transcripts.json"] if args.cases else []) + \
            ([M / "frozen" / "scripts" / "transcripts.json"] if M else []) + \
            [repo / "skills" / "mock-interview" / "evals" / "transcripts.json"]:
        if p.exists():
            scripts = p
            break
    return files, scripts


def default_repo(M: Path | None):
    for p in ([Path(f"{M}-pins") / "candidate"] if M else []) + [SP / "kit-cand"]:
        if (p / "evals" / "compare_arms.py").exists():
            return p
    return SP / "kit-cand"


def print_plan(cfg):
    lines = ["the steps' plan (screens-r050.json): parts, fixtures or scripts, planned runs (sessions)"]
    total = 0
    for step, st in steps_of(cfg).items():
        plan = step_plan(cfg, step)
        n = sum(plan.values())
        total += n
        bits = []
        for part, held in step_fixtures(cfg, step).items():
            p = cfg["parts"][part]
            what = ", ".join(sorted(held)) if p["kind"] == "transcripts" else \
                ", ".join(f"{i}{'x' + str(len(modes_of(cfg, p['module'], i))) if len(modes_of(cfg, p['module'], i)) > 1 else ''}"
                          for i in sorted(held))
            bits.append(f"{part} ({p['module']}{' scripts' if p['kind'] == 'transcripts' else ''}: {what}) {plan[part]}")
        lines.append(f"  {step:<13} {st['model']:<7} {st['runs']:>2} per room: " + "; ".join(bits) + f"; total {n}")
    lines.append(f"  every step: {total} sessions")
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Release 0.5.0's quality tally and the quick check's go rule, offline.")
    ap.add_argument("M", nargs="?")
    ap.add_argument("models", nargs="*")
    ap.add_argument("--qc", default=None, help="the qc-sonnet step's runs folder: the go rule only")
    ap.add_argument("--print-plan", action="store_true")
    ap.add_argument("--config", default=str(HERE / "screens-r050.json"))
    ap.add_argument("--runs-root", default=None, help="default $M/runs")
    ap.add_argument("--step", action="append", default=[], help="NAME=DIR: a step's runs folder")
    ap.add_argument("--adjudications", default=None)
    ap.add_argument("--json", default=None)
    ap.add_argument("--text", default=None)
    ap.add_argument("--baseline", default=None, help="default the config's panel baseline (round df's)")
    ap.add_argument("--panel-out", default=str(HERE / "out" / "compare"))
    ap.add_argument("--no-panel", action="store_true")
    ap.add_argument("--cases", default=None, help="a folder holding <module>.evals.json and transcripts.json")
    ap.add_argument("--repo", default=None, help="the candidate worktree whose evals/compare_arms.py is imported")
    ap.add_argument("--df-scores", default=None)
    ap.add_argument("--debug", action="store_true")
    args = ap.parse_args(argv)
    try:
        cfgp = Path(args.config)
        cfg = load_config(cfgp)
        if args.print_plan:
            sys.stdout.write(print_plan(cfg))
            return 0
        if args.qc:
            wt = os.environ.get("WT_CAND")   # the candidate pin as kit.env exports it, as score_routing_r050.py reads it
            res = quick_check(cfg, Path(args.qc), Path(args.repo) if args.repo else Path(wt) if wt
                              else default_repo(Path(args.qc).resolve().parent.parent))
            sys.stdout.write(res["text"])
            if args.text:
                Path(args.text).write_text(res["text"])
            if args.json:
                Path(args.json).write_text(json.dumps({k: v for k, v in res.items() if k != "text"}, indent=1,
                                                      default=str) + "\n")
            return res["exit"]
        if not args.M:
            ap.error("M (the run folder) or --qc DIR or --print-plan")
        M = Path(args.M)
        models = args.models or list(cfg["routing"]["models"])
        for m in models:
            if m not in cfg["bar"]:
                raise ValueError(f"{m}: the config names no bar for this model")
        overrides = dict(x.split("=", 1) for x in args.step)
        reader = Reader(Path(args.runs_root) if args.runs_root else M / "runs", cfg, cfg.get("graders", 2), overrides)
        args.baseline = args.baseline or str(sp_path(cfg["panel"]["baseline"]))
        repo = Path(args.repo) if args.repo else default_repo(M)
        rul = Rulings(load_adjudications(Path(args.adjudications) if args.adjudications else None))
        case_files, scripts_file = resolve_cases(args, M, repo)
        dfp = Path(args.df_scores) if args.df_scores else sp_path(cfg["side"]["df_scores"])
        dfres = df_results(dfp)
        results = [score_model(m, cfg, reader, rul, args, repo, case_files, scripts_file, dfres) for m in models]
        used = [r for r in rul.rows if r["model"] in models]
        kinds = Counter("overturned" if r["overturn"] else "no event" if r["no_event"] else "stands" if r["stands"]
                        else r["ruling"] or "blank" for r in used)
        header = [f"score_r050: {cfg.get('round', '?')}, M={M}, config {cfgp.name} "
                  f"(sha256 {hashlib.sha256(cfgp.read_bytes()).hexdigest()[:12]}), models {', '.join(models)}",
                  "  steps: " + "; ".join(f"{s} {reader.step_dir(s)}" for s in steps_of(cfg)),
                  f"  compare_arms from {repo}; case files: " + "; ".join(f"{m} {p}" for m, p in case_files.items())
                  + f"; scripts {scripts_file}",
                  f"  round df's Sonnet scores: {dfp if dfres else 'not read'}",
                  f"  adjudications: {args.adjudications or 'none'}" + (
                      f" ({len(used)} ruling(s) for these models: {dict(kinds)}; {sum(r['used'] for r in used)} changed a "
                      f"verdict or ruled an event)" if args.adjudications else "")]
        body = "\n".join(header) + "\n" + "\n".join(text(r, cfg) for r in results) + "\n"
        sys.stdout.write(body)
        if args.text:
            Path(args.text).write_text(body)
        if args.json:
            Path(args.json).write_text(json.dumps({"header": header, "config": str(cfgp),
                                                   "adjudications": [{k: (sorted(v) if isinstance(v, set) else v)
                                                                      for k, v in r.items()} for r in used],
                                                   "results": results}, indent=1, default=str) + "\n")
        return 0
    except SystemExit:
        raise
    except Exception as e:  # never a go, never a measured stop: the scorer could not read
        tb = traceback.extract_tb(e.__traceback__)[-1]
        sys.stderr.write(f"score_r050: could not score ({type(e).__name__} at line {tb.lineno}); exit 2\n")
        if args.debug:
            traceback.print_exc()
        return 2


if __name__ == "__main__":
    sys.exit(main())
