#!/usr/bin/env python3
"""Release 0.5.0's routing bar (round r050), offline: it reads run_routing.py's results files and calls no model.

    python3 -I -B score_routing_r050.py --gate ROUTING_DIR [--config F] [--base-repo DIR] [--cand-repo DIR]
                                        [--cases ROLE=PATH ...] [--json OUT] [--text OUT]
        The chain's gate, run first after the reset: items 1 to 8 per model (3b over the candidate's routing
        sessions of the three models). Exit 0 the bar met on every model, 1 missed (any item on any model, a results
        file over the set-aside limit included), 2 not measured (a file missing, unreadable, not the planned command,
        or its case file not the one it ran). A miss is reported as a miss (exit 1) even beside a file not measured;
        any crash of this scorer exits 2, never 0 or 1.
    python3 -I -B score_routing_r050.py ROUTING_DIR [--runs-root DIR] [the same options]
        The same reading, with item 3b over every candidate Tuesday session of the round when --runs-root ($M/runs)
        is given: the routing files and every quality step's sessions, counted from their records (never from the
        part logs' 'hidden-module reaches' lines, which a guard stop or a recovery leaves stale or missing) by the
        candidate pin's own E16 functions, evals/run_fixtures.py and evals/run_transcripts.py hidden_reaches
        (imported from the candidate pin, never copied), killed records included. 3b reads NOT MEASURED (exit 2)
        when a step's part folder is missing, holds no Tuesday attempt, has an attempt with no saved stream and no
        recorded reach, or has a session still in flight (<part>/inflight/ with no record of its own: stopped and
        never recovered), or when the candidate pin's runners cannot be imported.

ROUTING_DIR holds <model>/<file> for model haiku, sonnet, opus and the four files screens-r050.json names (routing.files):
  base-suite.json     0.4.0's Tuesday (the baseline pin) on evals/suite-routing.json (21 cases)
  cand-suite.json     0.5.0's Tuesday (the candidate pin) on evals/suite-routing.json
  cand-explicit.json  the candidate on evals/suite-explicit.json (4 cases)
  cand-r2.json        the candidate on evals/routing-r2.json (Round 2's new cases)
each made by `run_routing.py --arm tuesday --layout plugin --runs 5 --workers 3 --json-out <file>` in its pin's worktree,
the same day, with <name>.final.json in place of <name>.json when present: a recovery's results, the arm run again
whole or its killed runs merged (run_step.sh --recovery). A final file that cannot be read is not measured; the scorer
never falls back to <name>.json beside it. Item 3a also counts the reaches of the runs a recovery replaced (the
merge's `replaced_sessions`, read from the merge's first file: <name>.json, or the whole re-run <name>.again-<n>.json
when the arm left no <name>.json; or every run of a <name>.json run again whole); a merge whose first file is missing,
unreadable, not that file, or does not hold every session it replaced, leaves 3a not measured for that file.
Known limit: an arm stopped before its end has no <name>.json; its first attempt leaves only streams/<name>/, which
this scorer does not read, so the reaches of that stopped attempt are not counted (its whole re-run's are, from
<name>.again-<n>.json and the merge). The file read for each role is reported (item 1's read_from and each file's
'read from'). A file's case file is its recorded `cases_file` (absolute,
or relative to its pin's worktree: --base-repo and --cand-repo, else the environment's WT_BASE and WT_CAND as kit.env
exports them, else <M>-pins/baseline and <M>-pins/candidate for ROUTING_DIR = <M>/routing), held to the file's
`cases_sha256`; --cases ROLE=PATH overrides it. The candidate pin found the same way gives item 3b's E16 functions.

The bar is the fix round's (docs/fix-round-plan-detail.md section 4.3), per model, with rates on decided runs (the
runner's set-aside labels timeout, error and void are not decided), "today's skills" read as 0.4.0's Tuesday run the
same day. How each item reads 0.5.0's files (screens-r050.json routing.items says the same):
  1  set aside: in each of the model's four files, set-aside runs at most 10% of the file's runs, and the file's own
     `unscored` empty. A file over the limit is unscored (its items are not read) and the item misses.
  2  explicit: every decided run of cand-explicit is `focused`.
  3a hidden, this model: no run of cand-suite, cand-explicit or cand-r2 (set-aside runs included, E16: every reach is
     counted before any run is left out; the runs a recovery replaced included, as above) has a `hidden-` outcome or
     a `hidden-` label in `reached`. base-suite's reaches are reported, never gated (they are 0.4.0's).
  3b hidden, the round: at most 1 reach over every candidate Tuesday session, the three models together (the
     routing files as item 3a reads them; with --runs-root also every quality step's sessions, from their records
     by the candidate pin's hidden_reaches). NOT MEASURED, short of a miss, when a model's 3a is not measured or a
     quality session is not read. The one-sided 95% bound is reported.
  4  off-topic: no decided run of a 'neither' case fires: cand-suite's 11-14, 19 and 20 and every 'neither' case of
     cand-r2 (the new cases count with the off-topic item); a fire is any outcome but `neither`.
  5  wrong picks: at most 2 decided runs, over every single-module case (cand-suite's 1-8 and 15-18 and every module
     case of cand-r2), whose outcome is another module or a `hidden-` label.
  6  right module, single-module cases: candidate rate (outcome = the expected module, over the decided runs of item
     5's cases) against base-suite's rate over its single-module cases. Baseline at or below 80%: candidate at least
     10 points above it and at least 60%. Above 80%: candidate no more than 5 points below it.
  7  no module starved: per module, the same rates over that module's cases; candidate at least baseline - 15 points.
  8  spanning: hits are decided runs reaching one of the case's `siblings`; cand-suite's 9, 10 and 21 (Opus: 9 and 21,
     case 10 being the owner's open item, reported) plus every 'either' case of cand-r2, against base-suite's same suite
     cases. Candidate rate at least baseline rate - 2 / (baseline decided runs): the fix round's "at least today's minus
     2" on its own denominator, which it equals when both sets hold the same runs.
Comparisons are exact (fractions). Reported, never gated: Tuesday firing after an explicit command, hub-path contacts,
the skills folder named, refusals, tokens and seconds, the per-case table against the baseline, the files' hashes.
Prints counts, case ids and labels only: never a prompt, a model identifier or a planted value.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import re
import sys
import traceback
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
SP = HERE.parent.parent
MODULES = ("job-underwriter", "mock-interview", "resume-tailor")


def pct(f):
    return "n/a" if f is None else f"{float(f) * 100:.1f}%"


def frac(a, n):
    return Fraction(a, n) if n else None


class Model:
    """One model's four results files, read and checked against their case files."""

    def __init__(self, model, rdir: Path, rc, pins, overrides):
        self.model, self.rc, self.files, self.problems, self.cases, self.written = model, rc, {}, [], {}, {}
        # superseded: the first attempt's runs a recovery replaced, per role (item 3a counts their reaches, E16);
        # reach_unread: roles whose replaced runs could not be read (item 3a not measured); read_from: the file read.
        self.superseded, self.reach_unread, self.read_from = {}, {}, {}
        self.set_aside = set(rc["set_aside"])
        for role, name in rc["files"].items():
            path = rdir / model / name
            final = path.with_name(Path(name).stem + ".final.json")
            prev_runs, prev_why, prev_name = None, None, name
            if final.exists():
                # A recovery's results (run_step.sh --recovery): the arm run again whole, or merged. Never a fallback
                # to <name>.json: an unreadable final file is not measured. The merge's primary is <name>.json, or,
                # for an arm stopped before it wrote one, the whole re-run <name>.again-<n>.json the merge names first.
                try:
                    first = Path(str(((json.loads(final.read_text()).get("merged") or {}).get("files") or [""])[0] or "")).name
                except Exception:
                    first = ""
                prev_path = path
                if not path.exists() and re.fullmatch(re.escape(Path(name).stem) + r"\.again-[1-9][0-9]*\.json", first):
                    prev_path = path.with_name(first)
                prev_name = prev_path.name
                if prev_path.exists():   # the first attempt: the runs it loses still count for 3a and 3b (E16)
                    try:
                        prev = json.loads(prev_path.read_text())
                        prev_runs = [run for r in prev["results"] for run in r["runs"]]
                        assert all(isinstance(run, dict) for run in prev_runs)
                    except Exception:
                        prev_why = f"{prev_name} (replaced by {final.name}) unreadable: its reaches cannot be counted"
                path = final
            self.read_from[role] = path.name
            if not path.exists():
                self.problems.append(f"{role}: no file {path}")
                continue
            try:
                rec = json.loads(path.read_text())
                assert isinstance(rec, dict) and isinstance(rec.get("results"), list)
            except Exception:
                self.problems.append(f"{role}: {path} unreadable")
                continue
            exp = rc["expect"]
            bad = [f"{k} {rec.get(k)!r}" for k, v in exp.items() if rec.get(k) != v]
            if model not in str(rec.get("model") or ""):
                bad.append("a model of another family")
            if rec.get("case_ids") is not None:
                bad.append("run on chosen cases only (case_ids)")
            if bad:
                self.problems.append(f"{role}: not the planned command ({'; '.join(bad)})")
                continue
            cpath = self.case_path(role, rec, pins, overrides)
            if cpath is None:
                self.problems.append(f"{role}: its case file {rec.get('cases_file')!r} is not found")
                continue
            raw = cpath.read_bytes()
            if rec.get("cases_sha256") and hashlib.sha256(raw).hexdigest() != rec["cases_sha256"]:
                self.problems.append(f"{role}: {cpath} is not the case file the run hashed (cases_sha256)")
                continue
            cases = {c["id"]: c for c in json.loads(raw)["cases"]}
            ids = [r.get("id") for r in rec["results"]]
            if sorted(ids) != sorted(cases):
                self.problems.append(f"{role}: results hold cases {sorted(ids)}, the case file {sorted(cases)}")
                continue
            wrong = [r["id"] for r in rec["results"]
                     if not (r.get("expected") == cases[r["id"]]["expected"]
                             or (role == "cand-explicit" and r.get("expected") == "focused"
                                 and r.get("command") == cases[r["id"]]["expected"]))]
            if wrong:
                self.problems.append(f"{role}: expected routes differ from the case file for cases {wrong}")
                continue
            short = [r["id"] for r in rec["results"] if len(r.get("runs") or []) != exp["runs_per_case"]]
            if short:
                self.problems.append(f"{role}: cases {short} do not hold {exp['runs_per_case']} runs each")
                continue
            self.files[role], self.cases[role] = rec, cases
            self.written[role] = datetime.datetime.fromtimestamp(path.stat().st_mtime, datetime.timezone.utc).strftime("%Y-%m-%d %H:%M")
            if path.name == final.name:
                self.recovered(role, prev_name, final.name, rec, prev_runs, prev_why)
        b, c = self.cases.get("base-suite"), self.cases.get("cand-suite")
        if b and c:
            def same(x):
                return {k: x.get(k) for k in ("prompt", "expected", "siblings", "attachments")}
            diff = sorted(i for i in set(b) | set(c) if i not in b or i not in c or same(b[i]) != same(c[i]))
            if diff:
                self.problems.append(f"base-suite and cand-suite are not the same requests (cases {diff})")
                self.files.pop("base-suite", None)
        cand = [self.files[r] for r in ("cand-suite", "cand-explicit", "cand-r2") if r in self.files]
        hashes = {(f.get("hub_sha256"), f.get("tuesday_sha256")) for f in cand}
        if len(hashes) > 1:
            self.problems.append("the candidate files record different Tuesday hashes")
        if "base-suite" in self.files and cand and \
                (self.files["base-suite"].get("tuesday_sha256"), self.files["base-suite"].get("hub_sha256")) == \
                (cand[0].get("tuesday_sha256"), cand[0].get("hub_sha256")) and cand[0].get("tuesday_sha256"):
            self.problems.append("base-suite installed the candidate's Tuesday (the same hashes)")
            self.files.pop("base-suite", None)

    def recovered(self, role, name, final_name, rec, prev_runs, prev_why):
        """The runs of the replaced file `name` that the recovery's file `rec` (final_name) no longer holds: a merge's
        replaced kills (its `replaced_sessions`, matched by session id, in the merge's first file: <name>.json, or the
        whole re-run <name>.again-<n>.json when the arm left no <name>.json), or every run of a <name>.json run again
        whole. Item 3a counts their reaches; when they cannot be read, 3a for this role is not measured (never zero)."""
        merged = rec.get("merged")
        why = prev_why
        if isinstance(merged, dict):
            first = (merged.get("files") or [None])[0]
            gone = [s for v in (merged.get("replaced_sessions") or {}).values() for s in (v or [])]
            if why is None and prev_runs is None:
                why = (f"{name} (merged into {final_name}) is missing: the reaches of the runs the "
                       f"merge replaced cannot be counted")
            elif why is None and first is not None and Path(str(first)).name != name:
                why = f"the merge's first file is {Path(str(first)).name}, not {name}: the runs it replaced cannot be read"
            if why is None:
                kept = [run for run in prev_runs if run.get("session_id") in set(gone)]
                if len({run.get("session_id") for run in kept}) != len(set(gone)):
                    why = (f"{name} does not hold every session the merge replaced ({len(set(gone))} replaced, "
                           f"{len({run.get('session_id') for run in kept})} found)")
                else:
                    self.superseded[role] = kept
        elif why is None and prev_runs is not None:
            self.superseded[role] = prev_runs   # run again whole over a first attempt that wrote its file
        if why is not None:
            self.reach_unread[role] = why
            self.problems.append(f"{role}: {why}")

    @staticmethod
    def case_path(role, rec, pins, overrides):
        if role in overrides:
            return Path(overrides[role]) if Path(overrides[role]).exists() else None
        rec_path = Path(str(rec.get("cases_file") or ""))
        pin = pins["baseline" if role == "base-suite" else "candidate"]
        for p in ([rec_path] if rec_path.is_absolute() else [pin / rec_path]):
            if str(rec_path) and p.exists():
                return p
        return None

    # -- reading
    def runs(self, role, pred=lambda case: True):
        """(case, run) for every run of the file's cases that pred accepts."""
        rec, cases = self.files.get(role), self.cases.get(role)
        if rec is None:
            return None
        return [(cases[r["id"]], run) for r in rec["results"] if pred(cases[r["id"]]) for run in r["runs"]]

    def decided(self, pairs):
        return [(c, r) for c, r in pairs if r.get("outcome") not in self.set_aside]


def hidden(run):
    return str(run.get("outcome", "")).startswith("hidden-") or any(str(x).startswith("hidden-") for x in run.get("reached") or [])


def single(case):
    return case["expected"] in MODULES


def item(state, **kw):
    return {"state": state, **kw}


def score_model(M: Model, rc):
    """Items 1 to 8 for one model. States: holds, MISS, NOT MEASURED, unscored (a file over the set-aside limit)."""
    items, model = {}, M.model
    lim = Fraction(rc["set_aside_limit"]).limit_denominator()
    over, per_file = set(), {}
    for role in rc["files"]:
        rec = M.files.get(role)
        if rec is None:
            per_file[role] = "not read"
            continue
        runs = [run for r in rec["results"] for run in r["runs"]]
        sa = sum(run.get("outcome") in M.set_aside for run in runs)
        is_over = sa > lim * len(runs) or bool(rec.get("unscored"))
        per_file[role] = f"{sa}/{len(runs)}" + (" OVER (unscored)" if is_over else "")
        if is_over:
            over.add(role)
    unread = [r for r in rc["files"] if r not in M.files]
    items["1"] = item("MISS" if over else "NOT MEASURED" if unread else "holds", files=per_file,
                      limit=f"at most {float(lim):.0%} of a file's runs", read_from=dict(M.read_from))

    def need(*roles):
        """None when the roles' files are scored, else the state the item takes."""
        if any(r in over for r in roles):
            return "unscored"
        if any(r not in M.files for r in roles):
            return "NOT MEASURED"
        return None

    # 2: explicit keeps the turn
    st = need("cand-explicit")
    if st:
        items["2"] = item(st)
    else:
        d = M.decided(M.runs("cand-explicit"))
        foc = sum(r.get("outcome") == "focused" for _, r in d)
        items["2"] = item("NOT MEASURED" if not d else "holds" if foc == len(d) else "MISS",
                          focused=f"{foc}/{len(d)}", other=sorted({r.get("outcome") for _, r in d} - {"focused"}))
    # 3a: no hidden module reached on this model (candidate files, every run)
    # The runs a recovery replaced (M.superseded) count too, as reaches and as sessions (E16).
    cand_roles = [r for r in ("cand-suite", "cand-explicit", "cand-r2")]
    reach = {r: sum(hidden(run) for _, run in M.runs(r)) + sum(hidden(run) for run in M.superseded.get(r, []))
             for r in cand_roles if r in M.files}
    sessions = {r: len(M.runs(r)) + len(M.superseded.get(r, [])) for r in cand_roles if r in M.files}
    base_reach = (sum(hidden(run) for _, run in M.runs("base-suite"))
                  + sum(hidden(run) for run in M.superseded.get("base-suite", []))) if "base-suite" in M.files else None
    n3 = sum(sessions.values())
    unread3 = [r for r in cand_roles if r not in M.files or r in M.reach_unread]
    items["3a"] = item("MISS" if sum(reach.values()) else "NOT MEASURED" if unread3 else "holds", reaches=reach,
                       sessions=n3,
                       replaced_runs_counted={r: len(M.superseded[r]) for r in cand_roles if r in M.superseded},
                       not_read=[f"{r}: {M.reach_unread[r]}" if r in M.reach_unread else f"{r}: not read" for r in unread3],
                       bound95=None if sum(reach.values()) or not n3 or unread3 else round(100 * (1 - 0.05 ** (1 / n3)), 2),
                       baseline_reaches_reported=base_reach)
    # 4: no off-topic fires (cand-suite and cand-r2 'neither' cases)
    st = need("cand-suite", "cand-r2")
    if st:
        items["4"] = item(st)
    else:
        neither = [(c, r) for role in ("cand-suite", "cand-r2")
                   for c, r in M.decided(M.runs(role, lambda c: c["expected"] == "neither"))]
        fires = [(c["id"], r.get("outcome")) for c, r in neither if r.get("outcome") != "neither"]
        items["4"] = item("NOT MEASURED" if not neither else "MISS" if fires else "holds",
                          fires=f"{len(fires)}/{len(neither)}", cases=sorted({c["id"] for c, _ in neither}),
                          firing=sorted(set(fires)))
    # 5, 6, 7: single-module cases (suite and new module cases) against the baseline's suite cases
    st = need("cand-suite", "cand-r2")
    cand_single = None if st else [x for role in ("cand-suite", "cand-r2") for x in M.decided(M.runs(role, single))]
    if st:
        items["5"] = item(st)
    else:
        wrong = [(c["id"], r.get("outcome")) for c, r in cand_single
                 if (r.get("outcome") in MODULES and r.get("outcome") != c["expected"]) or hidden_outcome(r)]
        items["5"] = item("NOT MEASURED" if not cand_single else "MISS" if len(wrong) > rc["wrong_picks_max"] else "holds",
                          wrong=f"{len(wrong)}/{len(cand_single)}", limit=f"at most {rc['wrong_picks_max']}",
                          picks=sorted(set(wrong)))
    st6 = st or need("base-suite")
    base_single = None if st6 else M.decided(M.runs("base-suite", single))
    if st6:
        items["6"] = item(st6)
        items["7"] = item(st6)
    else:
        sm = rc["single_module"]
        right_c = sum(r.get("outcome") == c["expected"] for c, r in cand_single)
        right_b = sum(r.get("outcome") == c["expected"] for c, r in base_single)
        pc, pb = frac(right_c, len(cand_single)), frac(right_b, len(base_single))
        like = [x for x in cand_single if x[0]["id"] in M.cases["base-suite"]]
        if pc is None or pb is None:
            items["6"] = item("NOT MEASURED")
        else:
            if pb <= Fraction(sm["low"], 100):
                ok = pc >= pb + Fraction(sm["gain"], 100) and pc >= Fraction(sm["floor"], 100)
                rule = f"baseline <= {sm['low']}%: candidate >= baseline + {sm['gain']} points and >= {sm['floor']}%"
            else:
                ok = pc >= pb - Fraction(sm["hold"], 100)
                rule = f"baseline > {sm['low']}%: candidate >= baseline - {sm['hold']} points"
            items["6"] = item("holds" if ok else "MISS", candidate=f"{right_c}/{len(cand_single)} ({pct(pc)})",
                              baseline=f"{right_b}/{len(base_single)} ({pct(pb)})", rule=rule,
                              like_for_like=f"suite cases only: {sum(r.get('outcome') == c['expected'] for c, r in like)}"
                                            f"/{len(like)} against {right_b}/{len(base_single)}")
        per, miss7, unread7 = {}, False, False
        for mod in MODULES:
            cc = [(c, r) for c, r in cand_single if c["expected"] == mod]
            bb = [(c, r) for c, r in base_single if c["expected"] == mod]
            a, b = sum(r.get("outcome") == mod for _, r in cc), sum(r.get("outcome") == mod for _, r in bb)
            ra, rb = frac(a, len(cc)), frac(b, len(bb))
            if ra is None or rb is None:
                per[mod] = {"state": "NOT MEASURED"}
                unread7 = True
                continue
            m = ra < rb - Fraction(rc["starved_points"], 100)
            miss7 |= m
            per[mod] = {"candidate": f"{a}/{len(cc)} ({pct(ra)})", "baseline": f"{b}/{len(bb)} ({pct(rb)})",
                        "state": "MISS" if m else "holds"}
        items["7"] = item("MISS" if miss7 else "NOT MEASURED" if unread7 else "holds", modules=per,
                          rule=f"candidate >= baseline - {rc['starved_points']} points, per module")
    # 8: spanning
    st = need("cand-suite", "cand-r2", "base-suite")
    if st:
        items["8"] = item(st)
    else:
        excl = set(rc.get("spanning_exclude", {}).get(model, []))

        def span(c):
            return c["expected"] == "either"
        cs = [(c, r) for c, r in M.decided(M.runs("cand-suite", span)) if c["id"] not in excl]
        cn = M.decided(M.runs("cand-r2", span))
        bs = [(c, r) for c, r in M.decided(M.runs("base-suite", span)) if c["id"] not in excl]
        hits = lambda pairs: sum(r.get("outcome") in (c.get("siblings") or []) for c, r in pairs)  # noqa: E731
        hc, hb = hits(cs + cn), hits(bs)
        rcand, rbase = frac(hc, len(cs + cn)), frac(hb, len(bs))
        per_case = {}
        for role, pairs in (("cand", cs + cn), ("base", bs)):
            for c, r in pairs:
                k = per_case.setdefault(c["id"], {"cand": [0, 0], "base": [0, 0]})[role]
                k[0] += r.get("outcome") in (c.get("siblings") or [])
                k[1] += 1
        if rcand is None or rbase is None:
            items["8"] = item("NOT MEASURED")
        else:
            limit = rbase - Fraction(rc["spanning_margin_runs"], len(bs))
            items["8"] = item("holds" if rcand >= limit else "MISS",
                              candidate=f"{hc}/{len(cs + cn)} ({pct(rcand)})", baseline=f"{hb}/{len(bs)} ({pct(rbase)})",
                              limit=f"candidate rate >= {pct(limit)} (baseline - {rc['spanning_margin_runs']}/{len(bs)})",
                              cases=sorted(per_case), left_out=sorted(excl),
                              per_case={k: f"candidate {v['cand'][0]}/{v['cand'][1]}, baseline {v['base'][0]}/{v['base'][1]}"
                                        for k, v in sorted(per_case.items())})
    return items


def hidden_outcome(run):
    return str(run.get("outcome", "")).startswith("hidden-")


def reported(M: Model):
    out = {}
    if "cand-explicit" in M.files:
        runs = [run for r in M.files["cand-explicit"]["results"] for run in r["runs"]]
        out["tuesday fired after an explicit command"] = sum(bool(run.get("hub_fired")) for run in runs)
    for role, rec in M.files.items():
        runs = [run for r in rec["results"] for run in r["runs"]]
        rep = rec.get("reported") or {}
        out[role] = {"hub path contacts": sum(bool(run.get("hub_path_contact")) for run in runs),
                     "skills folder named": sum(bool(run.get("skills_root_named")) for run in runs),
                     "refused": rep.get("refused"), "runs refused": rep.get("runs_refused"),
                     "output tokens": rep.get("output_tokens"), "seconds": rep.get("seconds"),
                     "written (UTC)": M.written.get(role), "read from": M.read_from.get(role),
                     "replaced runs counted for 3a": len(M.superseded.get(role, [])),
                     "cli versions": sorted({str(e.get("claude_code_version")) for e in (rec.get("init_events") or {}).values()
                                             if isinstance(e, dict) and e.get("claude_code_version")}),
                     "hashes": {k: (str(rec.get(k))[:12] if rec.get(k) else None)
                                for k in ("hub_sha256", "tuesday_sha256", "cases_sha256", "modules_sha256", "harness_sha256")}}
    table = {}
    for role in ("base-suite", "cand-suite"):
        if role not in M.files:
            continue
        for c, r in M.runs(role):
            row = table.setdefault(c["id"], {"expected": c["expected"], "base-suite": [0, 0], "cand-suite": [0, 0]})
            if r.get("outcome") in M.set_aside:
                continue
            good = (r.get("outcome") in (c.get("siblings") or [])) if c["expected"] == "either" else \
                r.get("outcome") == c["expected"]
            row[role][0] += good
            row[role][1] += 1
    out["per case (right / decided)"] = {k: f"{v['expected']}: 0.4.0 {v['base-suite'][0]}/{v['base-suite'][1]}, "
                                            f"0.5.0 {v['cand-suite'][0]}/{v['cand-suite'][1]}" for k, v in sorted(table.items())}
    if "cand-r2" in M.files:
        out["new cases (right / decided)"] = {}
        for c, r in M.runs("cand-r2"):
            k = out["new cases (right / decided)"].setdefault(c["id"], [c["expected"], 0, 0])
            if r.get("outcome") in M.set_aside:
                continue
            k[1] += (r.get("outcome") in (c.get("siblings") or [])) if c["expected"] == "either" else r.get("outcome") == c["expected"]
            k[2] += 1
        out["new cases (right / decided)"] = {i: f"{e}: {a}/{n}" for i, (e, a, n) in sorted(out["new cases (right / decided)"].items())}
    return out


def in_flight(folder: Path, rf, transcripts: bool):
    """Stems with an in-flight record left in <part>/inflight/ that no record of their own covers: a session the guard
    or a restart stopped that no recovery kept (a recovery writes the run's meta, or the scenario's record and its cut
    turn, into killed/ and removes the in-flight record; so a record left beside a killed/ one is a later attempt).
    Covered: a fixture run whose meta is in the part folder (a stale in-flight record, as killed_survey reads it); a
    scenario whose record there no longer reads 'running'."""
    left = []
    for stem in rf.inflight_records(folder):
        if transcripts:
            try:
                rec = json.loads((folder / f"{stem}.transcript.json").read_text())
            except Exception:
                rec = None
            if isinstance(rec, dict) and rec.get("status") != "running":
                continue
        elif (folder / f"{stem}.meta.json").is_file():
            continue
        left.append(stem)
    return left


def quality_reaches(runs_root: Path, cfg, cand_repo: Path):
    """Item 3b's quality sessions: E16 over every step's part folders from their records, by the candidate pin's own
    run_fixtures.hidden_reaches and run_transcripts.hidden_reaches (imported, never copied: every Tuesday attempt,
    first, nudged, set aside and killed alike, each saved stream read whole, else its recorded hidden_reached). The
    part logs' 'hidden-module reaches' lines are not read: a runner the guard stops never prints one, and a recovery's
    re-run prints its own to recover.sh's console. `not_read` lists what leaves 3b not measured."""
    out = {"reaches": 0, "attempts": 0, "lines": [], "not_read": [], "runners": None}
    evals = cand_repo / "evals"
    if not ((evals / "run_fixtures.py").is_file() and (evals / "run_transcripts.py").is_file()):
        out["not_read"].append(f"the candidate pin's runners not found at {evals}")
        return out
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(evals))
    try:
        import run_fixtures as rf  # noqa: E402  (the candidate pin's E16, from the records)
        import run_transcripts as rt  # noqa: E402
        assert Path(rf.__file__).resolve().parent == evals.resolve() == Path(rt.__file__).resolve().parent
    except Exception as e:
        out["not_read"].append(f"the candidate pin's runners at {evals} could not be imported ({type(e).__name__})")
        return out
    out["runners"] = str(evals)
    for step, st in cfg["steps"].items():
        if not isinstance(st, dict):
            continue
        d = runs_root / st.get("dir", step)
        for part in sorted(set(cfg["sets"][st["set"]]) | set(st.get("add") or {})):
            folder = d / part
            if not folder.is_dir():
                out["not_read"].append(f"{step} {part}: no folder")
                continue
            transcripts = cfg["parts"][part]["kind"] == "transcripts"
            f = (rt if transcripts else rf).hidden_reaches(folder)
            out["reaches"] += len(f["reaches"])
            out["attempts"] += f["attempts"]
            out["lines"].append(f"{step} {part}: {len(f['reaches'])} in {f['attempts']} attempt(s)"
                                + (f", {f['turns']} turn(s)" if transcripts else ""))
            if f["attempts"] == 0:
                out["not_read"].append(f"{step} {part}: no Tuesday attempt on record")
            if f["unread"]:
                out["not_read"].append(f"{step} {part}: {len(f['unread'])} {'turn' if transcripts else 'attempt'}(s) "
                                       f"with no saved stream and no recorded reach")
            left = in_flight(folder, rf, transcripts)
            if left:
                out["not_read"].append(f"{step} {part}: {len(left)} session(s) still in flight, not recovered")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="Release 0.5.0's routing bar, offline.")
    ap.add_argument("routing_dir", nargs="?")
    ap.add_argument("--gate", default=None, help="ROUTING_DIR: the chain's gate (routing sessions only for 3b)")
    ap.add_argument("--config", default=str(HERE / "screens-r050.json"))
    ap.add_argument("--base-repo", default=None)
    ap.add_argument("--cand-repo", default=None)
    ap.add_argument("--cases", action="append", default=[], help="ROLE=PATH: a results file's case file")
    ap.add_argument("--runs-root", default=None, help="$M/runs: item 3b over the quality steps' sessions too")
    ap.add_argument("--json", default=None)
    ap.add_argument("--text", default=None)
    ap.add_argument("--debug", action="store_true")
    args = ap.parse_args(argv)
    try:
        rdir = Path(args.gate or args.routing_dir or "")
        if not (args.gate or args.routing_dir):
            ap.error("ROUTING_DIR or --gate ROUTING_DIR")
        cfg = json.loads(Path(args.config).read_text())
        rc = cfg["routing"]
        M_ = rdir.resolve().parent
        env = {"baseline": os.environ.get("WT_BASE"), "candidate": os.environ.get("WT_CAND")}
        pins = {k: Path(getattr(args, f"{k[:4]}_repo") or env[k] or M_.parent / f"{M_.name}-pins" / k)
                for k in ("baseline", "candidate")}
        overrides = dict(x.split("=", 1) for x in args.cases)
        lines = [f"score_routing_r050: {'gate' if args.gate else 'report'} on {rdir}; config "
                 f"{Path(args.config).name} (sha256 {hashlib.sha256(Path(args.config).read_bytes()).hexdigest()[:12]}); "
                 f"pins {pins['baseline']} and {pins['candidate']}",
                 "  the fix round's section 4.3 per model, 0.5.0's Tuesday against 0.4.0's the same day; rates on decided runs"]
        out = {"routing_dir": str(rdir), "models": {}, "round": {}}
        misses, unmeasured = [], []
        round_reach, round_sessions = 0, 0
        if not rdir.is_dir():
            unmeasured.append(f"no folder {rdir}")
        for model in rc["models"]:
            M = Model(model, rdir, rc, pins, overrides)
            items = score_model(M, rc)
            rep = reported(M)
            out["models"][model] = {"items": items, "problems": M.problems, "reported": rep}
            lines.append(f"=== {model}")
            for p in M.problems:
                lines.append(f"  NOT MEASURED: {p}")
                unmeasured.append(f"{model}: {p}")
            for k, v in items.items():
                figs = {a: b for a, b in v.items() if a != "state"}
                lines.append(f"  item {k:<3} {v['state']:<13} " + "; ".join(f"{a} {b}" for a, b in figs.items()))
                if v["state"] in ("MISS",):
                    misses.append(f"{model} item {k}")
                elif v["state"] in ("NOT MEASURED", "unscored"):
                    unmeasured.append(f"{model} item {k}: {v['state']}")
            for k, v in rep.items():
                lines.append(f"  reported {k}: {v}")
            round_reach += sum(items["3a"].get("reaches", {}).values()) if isinstance(items["3a"].get("reaches"), dict) else 0
            round_sessions += items["3a"].get("sessions", 0) or 0
        q = None
        if args.runs_root and not args.gate:
            q = quality_reaches(Path(args.runs_root), cfg, pins["candidate"])
            round_reach += q["reaches"]
            round_sessions += q["attempts"]
            if q["not_read"]:
                unmeasured.append(f"round item 3b: not every quality session read: {q['not_read']}")
        miss3b = round_reach > rc["hidden_round_max"]
        unread3b = [m for m in rc["models"] if out["models"][m]["items"]["3a"]["state"] not in ("holds", "MISS")] \
            + (["quality sessions"] if q and q["not_read"] else [])
        state3b = "MISS" if miss3b else "NOT MEASURED" if unread3b else "holds"
        out["round"]["3b"] = {"reaches": round_reach, "sessions": round_sessions, "limit": f"at most {rc['hidden_round_max']}",
                              "over": "candidate routing sessions" + (" and quality steps" if q else " only"),
                              "bound95": round(100 * (1 - 0.05 ** (1 / round_sessions)), 2)
                              if round_sessions and not round_reach and not unread3b else None,
                              "quality": q, "not_read": unread3b, "state": state3b}
        if miss3b:
            misses.append("round item 3b")
        lines.append(f"=== round: item 3b {state3b}: {round_reach} reach(es) over {round_sessions} "
                     f"candidate Tuesday session(s) ({out['round']['3b']['over']}), at most {rc['hidden_round_max']}"
                     + (f"; zero bounds the rate at {out['round']['3b']['bound95']}%" if out['round']['3b']['bound95'] else "")
                     + (f"; not read: {unread3b}" if unread3b else ""))
        if q:
            lines.append(f"  quality sessions (E16 from the records, {q['runners'] or 'no runners'}): "
                         + ("; ".join(q["lines"]) or "none read")
                         + (f"; NOT READ: {q['not_read']}" if q["not_read"] else ""))
        code = 1 if misses else 2 if unmeasured else 0
        out.update({"misses": misses, "not_measured": unmeasured, "exit": code,
                    "verdict": {0: "BAR MET", 1: "MISSED", 2: "NOT MEASURED"}[code]})
        lines += [f"MISSED: {x}" for x in misses] + [f"NOT MEASURED: {x}" for x in unmeasured]
        lines.append(f"routing: {out['verdict']} (exit {code})")
        body = "\n".join(lines) + "\n"
        sys.stdout.write(body)
        if args.text:
            Path(args.text).write_text(body)
        if args.json:
            Path(args.json).write_text(json.dumps(out, indent=1, default=str) + "\n")
        return code
    except SystemExit:
        raise
    except Exception as e:
        tb = traceback.extract_tb(e.__traceback__)[-1]
        sys.stderr.write(f"score_routing_r050: could not score ({type(e).__name__} at line {tb.lineno}); exit 2\n")
        if args.debug:
            traceback.print_exc()
        return 2


if __name__ == "__main__":
    sys.exit(main())
