#!/usr/bin/env python3
"""Release 0.6.0's routing bar (round r060), offline: it reads run_routing.py's results files and calls no model.
Round r050's score_routing_r050.py, whose reading of items 1 to 8 is kept exactly, with 0.6.0's files and two changes:

    python3 -I -B score_routing_r060.py ROUTING_DIR [--models M,...] [--runs-root DIR] [--config F] [--base-repo DIR]
                                        [--cand-repo DIR] [--cases ROLE=PATH ...] [--json OUT] [--text OUT]
        Items 1 to 10 per model (default: haiku, sonnet, opus; the chain's after-step check names the step's model), and
        item 3b over the candidate routing files of the models read (with --runs-root, every quality step's sessions
        too, from their records). Exit 0 the bar met on every model read, 1 missed (any item on any model), 2 not
        measured. A miss is reported as a miss (exit 1) even beside a file not measured; any crash exits 2.

ROUTING_DIR holds <model>/<file> for each role screens-r060c.json names (routing.files), with <name>.final.json in place
of <name>.json when present (a recovery's results), as round r050 read them:
  base-suite.json     0.5.0's Tuesday (the baseline pin) on evals/suite-routing.json (21 cases)
  base-r3n.json       0.5.0 on routing-r3-not-tuesday.json (routing-r3.json's three "neither" cases, frozen apart)
  base-r2.json        0.5.0 on evals/routing-r2.json (Haiku only: Haiku's gaps the same day)
  cand-suite.json     0.6.0's Tuesday (the candidate pin) on evals/suite-routing.json
  cand-explicit.json  0.6.0 on evals/suite-explicit.json (4 cases)
  cand-r2.json        0.6.0 on evals/routing-r2.json (Round 2's 20 cases)
  cand-r3.json        0.6.0 on evals/routing-r3.json (9 cases, ids 121 to 129)
The bar (plan section 4; roadmap :651, :782-797): 0.5.0's items 1 to 8, read exactly as round r050 read them, 0.5.0
now standing where 0.4.0 stood ("today's skills" is the same-day baseline) and over the same files (items 4 to 8 read
cand-suite and cand-r2 against base-suite; routing-r3's cases are not added to them), except that item 1 reads every
file of the model and items 3a and 3b every candidate file, cand-r3 included; and
  9  the three main letter cases (routing-r3.json's 121, 122 and 124: a new letter with a posting and a CV; answers for
     a named job; an audit of an existing letter), pooled per model over cand-r3's decided runs: at least 12 of 15 to
     resume-tailor on Haiku and 14 of 15 on Sonnet and Opus, with no decided run reaching another module or a hidden
     one. Fewer than 15 decided runs: at most 3 (Haiku) or 1 (Sonnet, Opus) decided runs not reaching resume-tailor
     (roadmap :797); a case with fewer than 5 decided runs is reported as incomplete beside the pool.
  10 case 127, the thank-you near miss, against its frozen E11 branch, "quiet" (round r060p's letter probe: no fire
     on 0.5.0 in 30 decided runs; ldf/decisions.md 14 December 00:15 UTC, "0.6.0 may fire no more than same-day
     0.5.0"; roadmap E11, :54 "gate the case as no worse than the same-day baseline", and :655 "apply the frozen E11
     branch"; gated after the review of round r060): 0.6.0's fires on cand-r3's case 127 no more than 0.5.0's on
     base-r3n's the same day, at matched decided counts per model, a fire being any decided outcome but `neither` or the
     hub's own activation. No fire on 0.6.0 holds whatever the counts; unequal decided counts with a fire on 0.6.0 are
     not measured (incomplete).
Reported, never gated (manifest section 3.6): cases 128 and 129 (not Tuesday's) fires on both; cand-r3's other cases
(123, 125, 126) by outcome; and on Haiku, Round 2's cases on 0.5.0 (base-r2) against 0.6.0 (cand-r2) the same day, case
by case, with Haiku's round r050 gaps (104, 105, 119, 120) named. Prints counts, case ids
and labels only: never a prompt, a model identifier or a planted value.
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
        self.roles = roles_of(rc, model)
        # superseded: the first attempt's runs a recovery replaced, per role (item 3a counts their reaches, E16);
        # reach_unread: roles whose replaced runs could not be read (item 3a not measured); read_from: the file read.
        self.superseded, self.reach_unread, self.read_from = {}, {}, {}
        self.set_aside = set(rc["set_aside"])
        for role, name in ((r, rc["files"][r]) for r in self.roles):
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
            cpath = self.case_path(role, rec, pins, overrides, rc)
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
        r3, r3n = self.cases.get("cand-r3"), self.cases.get("base-r3n")
        if r3 and r3n:
            def same3(x):
                return {k: x.get(k) for k in ("prompt", "expected", "siblings", "attachments")}
            diff = sorted(i for i in r3n if i not in r3 or same3(r3[i]) != same3(r3n[i]))
            if diff:
                self.problems.append(f"base-r3n's cases are not cand-r3's own (cases {diff})")
                self.files.pop("base-r3n", None)
        cand = [self.files[r] for r in CAND_ROLES if r in self.files]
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
    def case_path(role, rec, pins, overrides, rc):
        if role in overrides:
            return Path(overrides[role]) if Path(overrides[role]).exists() else None
        rec_path = Path(str(rec.get("cases_file") or ""))
        pin = pins[rc["pin"][role]]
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


CAND_ROLES = ("cand-suite", "cand-explicit", "cand-r2", "cand-r3")
LETTER_CASES = (121, 122, 124)


def roles_of(rc, model):
    """The roles a model's routing step writes: every file of the config, less those named for other models only."""
    only = rc.get("models_only") or {}
    return [r for r in rc["files"] if model in only.get(r, [model])]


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
    for role in M.roles:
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
    unread = [r for r in M.roles if r not in M.files]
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
    cand_roles = list(CAND_ROLES)   # round r060: cand-r3 too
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
    # 9: the three main letter cases (round r060)
    st = need("cand-r3")
    if st:
        items["9"] = item(st)
    else:
        lc = rc.get("letter_cases") or {}
        want = lc.get("module", "resume-tailor")
        ids = tuple(lc.get("cases", LETTER_CASES))
        dec = M.decided(M.runs("cand-r3", lambda c: c["id"] in ids))
        right = sum(r.get("outcome") == want for _, r in dec)
        wrongmod = sorted({(c["id"], r.get("outcome")) for c, r in dec
                           if (r.get("outcome") in MODULES and r.get("outcome") != want) or hidden_outcome(r)})
        full = len(ids) * rc["expect"]["runs_per_case"]
        need_right = lc.get("need", {}).get(model, 14)
        misses_allowed = full - need_right
        per = {}
        for c, r in M.runs("cand-r3", lambda c: c["id"] in ids):
            k = per.setdefault(c["id"], [0, 0])
            if r.get("outcome") not in M.set_aside:
                k[0] += r.get("outcome") == want
                k[1] += 1
        incomplete = sorted(i for i, (_, d) in per.items() if d < 5)
        if not dec:
            state = "NOT MEASURED"
        elif len(dec) >= full:
            state = "holds" if right >= need_right and not wrongmod else "MISS"
        else:
            state = "holds" if len(dec) - right <= misses_allowed and not wrongmod else "MISS"
        items["9"] = item(state, right=f"{right}/{len(dec)} decided to {want}",
                          rule=(f"at least {need_right} of {full}, or at most {misses_allowed} decided run(s) not reaching "
                                f"{want} when fewer than {full} are decided; no wrong module"),
                          wrong_module=wrongmod, per_case={k: f"{a}/{d}" for k, (a, d) in sorted(per.items())},
                          incomplete=incomplete)
    # 10: case 127's E11 branch, quiet (round r060, after the review)
    st = need("cand-r3", "base-r3n")
    cid = int((rc.get("e11") or {}).get("case", E11_CASE))
    if st:
        items["10"] = item(st)
    else:
        (fc_, dc), (fb, db) = e11_fires(M, "cand-r3", cid), e11_fires(M, "base-r3n", cid)
        if fc_ == 0 and dc:
            state = "holds"
        elif not dc or not db:
            state = "NOT MEASURED"
        elif dc != db:
            state = "NOT MEASURED"
        else:
            state = "holds" if fc_ <= fb else "MISS"
        items["10"] = item(state, case=cid, candidate=f"{fc_}/{dc} fire(s)", baseline=f"{fb}/{db} fire(s)",
                           rule=("0.6.0 fires no more than the same-day 0.5.0 at matched decided counts (the hub's "
                                 "activation a fire); no fire on 0.6.0 holds whatever the counts; unequal decided counts "
                                 "with a fire on 0.6.0 are not measured"))
    return items


E11_CASE = 127


def e11_fires(M: "Model", role, cid):
    """(fired, decided) on a 'neither' case: a fire is any decided outcome but neither, or the hub's activation."""
    pairs = M.decided(M.runs(role, lambda c: c["id"] == cid) or [])
    return sum(r.get("outcome") != "neither" or bool(r.get("hub_fired")) for _, r in pairs), len(pairs)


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
    out["per case (right / decided)"] = {k: f"{v['expected']}: 0.5.0 {v['base-suite'][0]}/{v['base-suite'][1]}, "
                                            f"0.6.0 {v['cand-suite'][0]}/{v['cand-suite'][1]}" for k, v in sorted(table.items())}
    if "cand-r3" in M.files:
        out["routing-r3 cases (outcomes; right / decided)"] = {}
        for c, r in M.runs("cand-r3"):
            k = out["routing-r3 cases (outcomes; right / decided)"].setdefault(c["id"], [c["expected"], 0, 0, {}])
            k[3][r.get("outcome")] = k[3].get(r.get("outcome"), 0) + 1
            if r.get("outcome") in M.set_aside:
                continue
            k[1] += (r.get("outcome") in (c.get("siblings") or [])) if c["expected"] == "either" else r.get("outcome") == c["expected"]
            k[2] += 1
        out["routing-r3 cases (outcomes; right / decided)"] = {
            i: f"{e}: {a}/{n} {dict(sorted(o.items(), key=str))}" for i, (e, a, n, o) in sorted(out["routing-r3 cases (outcomes; right / decided)"].items())}

    if "cand-r3" in M.files and "base-r3n" in M.files:
        e11 = {}
        for cid in sorted(M.cases["base-r3n"]):
            (fc_, dc), (fb, db) = e11_fires(M, "cand-r3", cid), e11_fires(M, "base-r3n", cid)
            row = {"0.6.0 fires": f"{fc_}/{dc}", "0.5.0 fires": f"{fb}/{db}"}
            if cid == E11_CASE:
                row["E11 branch quiet"] = "gated: item 10"
            e11[cid] = row
        out["not Tuesday's (routing-r3 127-129), 0.6.0 against 0.5.0 the same day"] = e11
    if "base-r2" in M.files and "cand-r2" in M.files:
        pair = {}
        for role in ("base-r2", "cand-r2"):
            for c, r in M.runs(role):
                k = pair.setdefault(c["id"], {"expected": c["expected"], "base-r2": [0, 0], "cand-r2": [0, 0]})
                if r.get("outcome") in M.set_aside:
                    continue
                k[role][0] += r.get("outcome") == c["expected"]
                k[role][1] += 1
        out["Round 2 on both, the same day (right / decided)"] = {
            i: f"{v['expected']}: 0.5.0 {v['base-r2'][0]}/{v['base-r2'][1]}, 0.6.0 {v['cand-r2'][0]}/{v['cand-r2'][1]}"
               + (" (a round r050 Haiku gap)" if i in (104, 105, 119, 120) else "") for i, v in sorted(pair.items())}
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


def read(rdir: Path, cfg, models, pins, overrides, runs_root=None):
    """Items 1 to 10 for each model given, item 3b over them (and the quality steps' sessions with runs_root); the reading
    as a dict, the text lines, the misses and what was not measured."""
    rc = cfg["routing"]
    out = {"routing_dir": str(rdir), "models": {}, "round": {}}
    lines, misses, unmeasured = [], [], []
    round_reach, round_sessions = 0, 0
    if not rdir.is_dir():
        unmeasured.append(f"no folder {rdir}")
    for model in models:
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
    if runs_root:
        q = quality_reaches(Path(runs_root), cfg, pins["candidate"])
        round_reach += q["reaches"]
        round_sessions += q["attempts"]
        if q["not_read"]:
            unmeasured.append(f"round item 3b: not every quality session read: {q['not_read']}")
    miss3b = round_reach > rc["hidden_round_max"]
    unread3b = [m for m in models if out["models"][m]["items"]["3a"]["state"] not in ("holds", "MISS")] \
        + (["quality sessions"] if q and q["not_read"] else [])
    state3b = "MISS" if miss3b else "NOT MEASURED" if unread3b else "holds"
    out["round"]["3b"] = {"reaches": round_reach, "sessions": round_sessions, "limit": f"at most {rc['hidden_round_max']}",
                          "over": f"the candidate routing sessions of {', '.join(models)}" + (" and the quality steps" if q else ""),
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
                     + ("; ".join(q["lines"]) or "none read") + (f"; NOT READ: {q['not_read']}" if q["not_read"] else ""))
    return out, lines, misses, unmeasured


def pins_of(rdir: Path, base_repo=None, cand_repo=None):
    M_ = rdir.resolve().parent
    env = {"baseline": os.environ.get("WT_BASE"), "candidate": os.environ.get("WT_CAND")}
    given = {"baseline": base_repo, "candidate": cand_repo}
    return {k: Path(given[k] or env[k] or M_.parent / f"{M_.name}-pins" / k) for k in ("baseline", "candidate")}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Release 0.6.0's routing bar, offline.")
    ap.add_argument("routing_dir")
    ap.add_argument("--models", default=None, help="comma list (default: every model of the config)")
    ap.add_argument("--config", default=str(HERE / "screens-r060c.json"))   # round r060c
    ap.add_argument("--base-repo", default=None)
    ap.add_argument("--cand-repo", default=None)
    ap.add_argument("--cases", action="append", default=[], help="ROLE=PATH: a results file's case file")
    ap.add_argument("--runs-root", default=None, help="$M/runs: item 3b over the quality steps' sessions too")
    ap.add_argument("--json", default=None)
    ap.add_argument("--text", default=None)
    ap.add_argument("--debug", action="store_true")
    args = ap.parse_args(argv)
    try:
        rdir = Path(args.routing_dir)
        cfg = json.loads(Path(args.config).read_text())
        models = args.models.split(",") if args.models else list(cfg["routing"]["models"])
        pins = pins_of(rdir, args.base_repo, args.cand_repo)
        overrides = dict(x.split("=", 1) for x in args.cases)
        out, body, misses, unmeasured = read(rdir, cfg, models, pins, overrides, args.runs_root)
        lines = [f"score_routing_r060: {rdir}; config {Path(args.config).name} (sha256 "
                 f"{hashlib.sha256(Path(args.config).read_bytes()).hexdigest()[:12]}); pins {pins['baseline']} and "
                 f"{pins['candidate']}",
                 "  0.5.0's items 1 to 8 (round r050's reading), 0.6.0 against 0.5.0 the same day, item 9, the three "
                 "main letter cases, and item 10, case 127's E11 branch; rates on decided runs"] + body
        code = 1 if misses else 2 if unmeasured else 0
        out.update({"misses": misses, "not_measured": unmeasured, "exit": code,
                    "verdict": {0: "BAR MET", 1: "MISSED", 2: "NOT MEASURED"}[code]})
        lines += [f"MISSED: {x}" for x in misses] + [f"NOT MEASURED: {x}" for x in unmeasured]
        lines.append(f"routing: {out['verdict']} (exit {code})")
        text = "\n".join(lines) + "\n"
        sys.stdout.write(text)
        if args.text:
            Path(args.text).write_text(text)
        if args.json:
            Path(args.json).write_text(json.dumps(out, indent=1, default=str) + "\n")
        return code
    except SystemExit:
        raise
    except Exception as e:
        tb = traceback.extract_tb(e.__traceback__)[-1]
        sys.stderr.write(f"score_routing_r060: could not score ({type(e).__name__} at line {tb.lineno}); exit 2\n")
        if args.debug:
            traceback.print_exc()
        return 2


if __name__ == "__main__":
    sys.exit(main())
