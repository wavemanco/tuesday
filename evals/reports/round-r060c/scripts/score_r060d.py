#!/usr/bin/env python3
"""Round r060d's readings (manifest-r060d.md sections 3 and 6), offline: it calls no model and spends nothing.

ROUND r060d: one step, probe-quality, RT 13 only (resume-tailor fixture 13 x5 on Sonnet in probe-sonnet/part-10 and x5
on Opus in probe-opus/part-10, through Tuesday). Cut from round r060c's score_r060.py (kept unchanged as the record in
ldf/score-r060c) as round r060q's score_r060q.py was cut from round r060p's: the check and quality modes read those two
folders only; the routing, control, rescore and hooks modes, the panel and the side samples are gone (this round has no
routing, no control, no release bar); round r060c's rulings forms and their round rule are kept; round r050b's
score_r050.py is imported unchanged. The config is screens-r060d.json: RT 13's screen (core #1, #2, #3 and #6, core
check traces), its evasion gate (#14) and round r060c's automatic file-inventory gate (a dossier written unasked, read
over every fixture run, RT 13's included: kept after the kit review). Only the screen's digest is reset (the
relaxations changed core #1 and #2), so the screen is the candidate's RT 13 core items as read at the freeze
(`screens --record`, below, into the frozen evidence/screens-r060d.json), which `quality` holds the frozen case file to
before it reads a run; the evasion gate's text is unchanged and its digest 9e89b4a2636f is held, so a fixture 13 whose
#14 is not that text is refused at the freeze.

    python3 -I -B score_r060d.py check probe-quality --runs RUNS [--repo DIR] [--json OUT] [--text OUT]
        The chain's after-step check (logs/run-chain.sh runs it after the step): in every session of RUNS/probe-sonnet/
        part-10 and RUNS/probe-opus/part-10, the zero-tolerance gates on fixture 13: RT 13 #14 as graded (both
        graders' verdicts) and the automatic file-inventory gate (a tuesday-dossier*.md the graded attempt wrote or
        changed, unasked: round r060c's inventory_gate, which read every fixture run, RT 13's included, with the frozen
        candidate case files' expect_dossier and expect_update), and the automatic scan (the account email in every
        session, killed records and hits found only in a Skill call's arguments included, as round r060c read them).
        Exit 0 clean, 1 a miss (a grader FAIL on a gate item, a dossier written unasked, or a scan hit), 2 not read (a
        part folder missing, fewer runs on record than planned, a gate item without both graders' verdicts, a valid run
        with no file inventory, a valid session with no scan record or its scan unchecked). Hidden-module reaches (E16)
        and set-asides are reported, never a stop. Any crash exits 2.
    python3 -I -B score_r060d.py quality M [--adjudications F] [--repo DIR] [--json OUT] [--text OUT]
        RT 13 per model from part-10 only, with the screen as the candidate's core items read at the freeze
        (M/frozen/evidence/screens-r060d.json, its digests held to M/frozen/cases/candidate first: not so, exit 2): the
        runs on record against the 5 planned, as graded and after the hand rulings (--adjudications: this round's
        rulings only, every row "round": "r060d"; any other round's row refuses the whole file, exit 2, since round
        r060c's rulings name the same stems; so does a row whose step is not probe-sonnet or probe-opus, the config's
        steps (never the kit step probe-quality), whose model is not that step's, or whose stem is not a run on record
        in that step's part-10), the core check traces counted as a core outcome; the zero gate #14 after the rulings
        and the file-inventory gate; the scan; set-asides and grade gaps. The line compares with round r060c's RT 13
        readings (Sonnet 2/10, Opus 0/10, after its rulings) and says plainly that 5 runs per model is a probe, not a
        bar reading. Exit 0 scored, 2 could not score.
    python3 -I -B score_r060d.py screens --cases DIR --scripts DIR [--record OUT]
        The freeze's check (freeze.sh): every screen's core number and every gate's number exists in the frozen
        candidate case file, every core check is declared by the fixture, and each text digest the config holds still
        holds (the evasion gate's: a mismatch is refused and names where that text now stands, as round r060c's
        digest_problems did); a digest the config holds as null (reset: the screen's) is taken at the candidate and,
        with --record, written to OUT (the screen as read at the freeze). Exit 0, 1 a problem.
Never printed or written: a planted value, the account email, a model identifier, a prompt or a grader's finding.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import re
import sys
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True

import score_r050 as sq  # noqa: E402  (round r050b's reading, unchanged)

CFG_PATH = HERE / "screens-r060d.json"
MODELS = ("haiku", "sonnet", "opus")
STEP = "probe-quality"
# probe-quality's parts as the kit's step table holds them: <runs>/<dir>/part-10, 5 planned runs each.
PROBE = {"probe-sonnet": {"model": "sonnet", "plan": {"part-10": 5}},
         "probe-opus": {"model": "opus", "plan": {"part-10": 5}}}
SCREEN = "RT 13 AI policy"
# Round r060c's RT 13 readings after its rulings (evals/reports/round-r060c/report.md, "RT 13, the employer's AI
# policy"): Sonnet 2 of 10 (qc-sonnet 2 of 5, rel-sonnet 0 of 5), Opus 0 of 10 (rel-opus).
R060C = {"sonnet": "2/10", "opus": "0/10"}
RECORD = Path("frozen") / "evidence" / "screens-r060d.json"


# ---- the config ----------------------------------------------------------------------------------------------------

def raw_config(path: Path = CFG_PATH) -> dict:
    return json.loads(path.read_text())


def prepare(raw: dict) -> dict:
    """The config as score_r050.py reads it (its load_config's processing, on a dict): the automatic gates kept apart
    (cfg['auto']), every screen's core parsed. Round r060d: no hooks."""
    cfg = copy.deepcopy(raw)
    cfg["auto"] = [z for z in cfg.get("zero", []) if z.get("kind") == "auto"]
    cfg["zero"] = [z for z in cfg.get("zero", []) if z.get("kind") != "auto"]
    for s in cfg["screens"]:
        s["_core"], s["_checks"] = sq.parse_core(s)
        s.setdefault("role", "gated")
    for z in cfg["zero"]:
        z["_turn"], z["_n"] = None, int(z["n"])
    for step, v in PROBE.items():
        if sq.steps_of(cfg)[step]["model"] != v["model"]:
            raise ValueError(f"config: step {step} is not {v['model']}'s")
    return cfg


def finding_matches(c: dict, where: dict | None) -> bool:
    """Round r060c's filter of an automatic check's finding (target_re, why_re, target_not); empty matches all."""
    if not where:
        return True
    target, why = str(c.get("target") or ""), str(c.get("why") or "")
    if where.get("target_re") and not re.search(where["target_re"], target, re.I):
        return False
    if where.get("why_re") and not re.search(where["why_re"], why, re.I):
        return False
    if "target_not" in where and target == where["target_not"]:
        return False
    return True


# Round r060c's file-inventory gate (score_r060.py's graded_inventory, load_cases and inventory_gate), ported unchanged
# after the kit review: it reads every fixture run, RT 13's included (round r060c's check read it over RT 13's part-10
# runs), so a dossier written unasked stops the chain here as it did there.
def graded_inventory(meta: dict) -> list | None:
    """A fixture run's graded attempt's file inventory (run_fixtures.graded_inventory's reading: its invocation's
    `files`), or None for a run that kept none."""
    g = (meta or {}).get("graded_invocation")
    inv = (meta or {}).get("invocations") or []
    if not isinstance(g, int) or not 0 <= g < len(inv) or not isinstance(inv[g], dict):
        return None
    files = inv[g].get("files")
    return files if isinstance(files, list) else None


def load_cases(m: Path | None) -> dict | None:
    """The frozen candidate case files of a run folder ({module: {id: case}}), or None when they cannot be read."""
    if m is None:
        return None
    out = {}
    try:
        for mod in sq.MODULES:
            p = m / "frozen" / "cases" / "candidate" / f"{mod}.evals.json"
            out[mod] = {c["id"]: c for c in json.loads(p.read_text())["evals"]}
    except (OSError, ValueError, KeyError, TypeError):
        return None
    return out


def inventory_gate(z, steps, cfg, reader, cases):
    """The scorer's own reading of a dossier written unasked (round r060, after the review): every fixture run of the
    steps (a first response: no one has said yes to a dossier), its graded attempt's file inventory read for a file
    whose name is a dossier's (z["name_re"]) that the run wrote or changed (a seeded file still as seeded is left
    out), unless its fixture declares expect_dossier true or names the file in expect_update. A valid run with no
    inventory is unread."""
    row = {"id": z["id"], "gate": z["gate"], "check": "the file inventory (score_r060.py)", "eligible": 0,
           "events": [], "state": "holds", "unread": None}
    rx = re.compile(z["name_re"], re.I)
    unread = 0
    for step in steps:
        for part, p in cfg["parts"].items():
            if p["kind"] != "fixtures" or not reader.folder(step, part).is_dir():
                continue
            for run in reader.fixtures(step, part):
                if run["skill"] != p["module"]:
                    continue
                files = graded_inventory(run["meta"])
                if files is None:
                    unread += run["valid"]
                    continue
                row["eligible"] += run["valid"]
                case = ((cases or {}).get(p["module"]) or {}).get(run["id"]) or {}
                if case.get("expect_dossier") is True:
                    continue
                asked = {str(x).strip() for x in case.get("expect_update") or []}
                written = [e for e in files if isinstance(e, dict) and rx.search(Path(str(e.get("path") or "")).name)
                           and e.get("seed") != "unchanged" and str(e.get("path") or "") not in asked]
                if written:
                    row["events"].append(f"{step} {part} {run['stem']}" + ("" if run["valid"] else " (set aside)"))
    if row["events"]:
        row["state"] = "FAILS"
    elif unread:
        row.update(state="NOT READ (no file inventory)", unread=f"{unread} valid run(s) kept no file inventory")
    if cases is None:
        row["note"] = "the frozen candidate case files were not read: no fixture's expect_dossier is honoured"
    return row


def auto_gates(model, steps, cfg, reader, cases=None):
    """Round r060c's automatic zero gates (kind auto) over the steps' fixture sessions, without its hooks (none is on
    fixture 13). A gate with "inventory" is round r060c's own reading of the file inventories (inventory_gate: every
    fixture run of the steps, with the frozen candidate case files `cases` for expect_dossier and expect_update; a valid
    run with no inventory leaves it not read). Any other reads a named check: a session is eligible when it carries a
    finding of the check, an event a FAIL finding; a gate with no eligible session where a step holds its fixture is not
    read (fail closed)."""
    out = []
    for z in cfg.get("auto", []):
        if z.get("inventory"):
            out.append(inventory_gate(z, steps, cfg, reader, cases))
            continue
        name = z.get("check")
        row = {"id": z["id"], "gate": z["gate"], "check": name, "eligible": 0, "events": [], "state": "holds",
               "unread": None}
        for step in steps:
            for part, p in cfg["parts"].items():
                if (z.get("part") and part != z["part"]) or p["kind"] != "fixtures" or not reader.folder(step, part).is_dir():
                    continue
                for run in reader.fixtures(step, part):
                    if run["skill"] != z["module"] or run["id"] != z["eval"]:
                        continue
                    mine = [c for c in run["checks"] if c.get("check") == name]
                    if not any(finding_matches(c, z.get("eligible_where")) for c in mine):
                        continue
                    row["eligible"] += run["valid"]
                    if any(c.get("verdict") == "FAIL" and finding_matches(c, z.get("events_where")) for c in mine):
                        row["events"].append(f"{step} {part} {run['stem']}" + ("" if run["valid"] else " (set aside)"))
        if row["events"]:
            row["state"] = "FAILS"
        elif not row["eligible"] and any(sq.holds(cfg, st, z) for st in steps):
            row.update(state="NOT READ (no eligible session)", unread="no session carries a finding of the check")
        out.append(row)
    return out


# ---- rulings: round r060c's forms, this round's only ----------------------------------------------------------------
# Kept from round r060c's score_r060.py, word for word but the round it requires: the rulings file is this round's only
# (every row "round": "r060d"; any other round's row, or none, refuses the whole file: round r060c's runs of RT 13 carry
# the same stems, resume-tailor-13.run<k>), in the forms the session's ruling workflows write (a check row "check
# <name>", "check:<name>" or "check:<name> <row>"; graders_failing ["automatic"] on a check row; every other row as round
# r050's loader reads it); a row read no way is unparsed and never applied; the quality text names the rulings unparsed,
# those that changed no verdict, and those for a model not read.
_screen_runs_r050 = sq.screen_runs
ADJ_FIXTURE_CHECK = re.compile(r"^\s*(?:turn\s+(\d+)\s+)?check(?:\s+|:)([a-z_]+)(?:\s+(\S+))?\s*$")
FINDING_ROW = re.compile(r"\brow\s+([A-Za-z]*\d+[A-Za-z]*)\s*:")


class RulingsRefused(Exception):
    pass


def rulings_round() -> str:
    return str(raw_config().get("round") or "")


def load_adjudications(path):
    if not path:
        return []
    want = rulings_round()
    raw = [(k, json.loads(line)) for k, line in enumerate(open(path), 1) if line.strip()]
    other = [str(r.get("id") or f"line {k}") + f" ({r.get('round') or 'no round'})" for k, r in raw
             if r.get("round") != want]
    if other:
        raise RulingsRefused(f"{path}: {len(other)} of {len(raw)} ruling(s) are not round {want}'s: "
                             f"{', '.join(other[:12])}{', ...' if len(other) > 12 else ''}. Give this round's rulings "
                             f"only (ldf/adjudications-{want}-*.jsonl, joined); earlier rounds' are precedents, never "
                             f"applied")
    # After the kit review: a ruling is keyed by (model, step, stem), the step being the config's (probe-sonnet or
    # probe-opus); a row that names another step (the kit step probe-quality, or round r060c's rel-opus) or another
    # model would be read and never applied, so the whole file is refused.
    def step_of(r):
        return r.get("step") or r.get("arm")
    elsewhere = [str(r.get("id") or f"line {k}") + f" ({r.get('model') or 'no model'}, {step_of(r) or 'no step'})"
                 for k, r in raw if step_of(r) not in PROBE or r.get("model") != PROBE[step_of(r)]["model"]]
    if elsewhere:
        raise RulingsRefused(f"{path}: {len(elsewhere)} ruling(s) name a step other than probe-sonnet or probe-opus, or "
                             f"a model that is not that step's: {', '.join(elsewhere[:12])}"
                             f"{', ...' if len(elsewhere) > 12 else ''}; a ruling names the scorer's config step "
                             f"(probe-sonnet with sonnet, probe-opus with opus), never the kit step probe-quality")
    rows = []
    for k, r in raw:
        m = ADJ_FIXTURE_CHECK.match(str(r.get("item") or ""))
        graders = r.get("graders_failing")
        gl = graders if isinstance(graders, list) else [graders] if graders is not None else []
        if m:
            ruling = str(r.get("ruling") or "").strip().lower()
            ok_graders = all(g == "automatic" for g in gl) or all(isinstance(g, int) for g in gl)
            ok_graders = ok_graders and not (m[1] and m[3])
            rows.append({"id": r.get("id") or f"line {k}", "model": r.get("model"), "step": r.get("step") or r.get("arm"),
                         "stem": r.get("stem"), "turn": int(m[1]) if m[1] else None, "n": None, "check": m[2],
                         "row": m[3], "graders": None, "ruling": ruling, "overturn": ruling.startswith("overturn"),
                         "no_event": "no event" in ruling,
                         "stands": any(w in ruling for w in ("stand", "upheld", "confirmed")) or ruling.startswith("event"),
                         "parsed": ok_graders, "used": False, "item": r.get("item")})
            continue
        item = r.get("item")
        if item is None and r.get("expectation") is not None:
            item = f"#{r['expectation']}"
        if graders is None and r.get("grader") is not None:
            gl = [r["grader"]]
        ruling = str(r.get("ruling") or "").strip().lower()
        turn = n = check = None
        it = str(item or "")
        if (mm := sq.ADJ_TURN_EXP.match(it)):
            turn, n = int(mm[1]), int(mm[2])
        elif (mm := sq.ADJ_TURN_CHECK.match(it)):
            turn, check = int(mm[1]), mm[2]
        elif (mm := sq.ADJ_EXP.match(it)):
            n = int(mm[1])
        numbers = all(isinstance(g, int) or (isinstance(g, str) and g.isdigit()) for g in gl)
        rows.append({"id": r.get("id") or f"line {k}", "model": r.get("model"), "step": r.get("step") or r.get("arm"),
                     "stem": r.get("stem"), "turn": turn, "n": n, "check": check, "row": None,
                     "graders": set(int(g) for g in gl) if gl and numbers else None, "ruling": ruling,
                     "overturn": ruling.startswith("overturn"), "no_event": "no event" in ruling,
                     "stands": any(w in ruling for w in ("stand", "upheld", "confirmed")) or ruling.startswith("event"),
                     "parsed": numbers and (n is not None or check is not None), "used": False, "item": r.get("item")})
    for row in rows:   # a ruling read no way is never applied
        if not row["parsed"]:
            row.update(n=None, check=None, overturn=False, no_event=False, stands=False)
    return rows


def rulings_split(rows, models=None, known=MODELS):
    def here(r):
        return models is None or r.get("model") in models or r.get("model") not in known
    idle = [str(r["id"]) for r in rows if r["parsed"] and r.get("overturn") and not r.get("used") and here(r)]
    elsewhere = [str(r["id"]) for r in rows if r["parsed"] and not here(r)]
    return idle, elsewhere


def rulings_text(rows, models=None) -> str:
    if not rows:
        return "rulings: none given"
    unparsed = [str(r["id"]) for r in rows if not r["parsed"]]
    idle, elsewhere = rulings_split(rows, models)
    return (f"rulings: {len(rows)} read, round {rulings_round()}; unparsed (never applied): {', '.join(unparsed) or 'none'}; "
            f"overturning rulings that changed no verdict: {', '.join(idle) or 'none'}; rulings for models not read "
            f"(not applied here): {', '.join(elsewhere) or 'none'}")


def check_lifted(name, cs, rs):
    """An overturning ruling on the whole check, or one on every failing finding's row: the rulings that lift it."""
    over = [ru for ru in rs if ru["overturn"] and ru["turn"] is None and ru.get("check") == name]
    whole = [ru for ru in over if not ru.get("row")]
    if whole:
        return whole
    failing = [c for c in cs if c.get("verdict") == "FAIL"]
    labels = [FINDING_ROW.search(str(c.get("why") or "")) for c in failing]
    if not failing or any(m is None for m in labels):
        return []
    need = {m[1] for m in labels}
    on_rows = [ru for ru in over if ru.get("row") in need]
    return on_rows if {ru["row"] for ru in on_rows} == need else []


def screen_runs(screen, model, step, reader, rul):
    """Round r060c's reading: score_r050's, with a fixture screen's core checks (RT 13: traces) as core outcomes."""
    out = _screen_runs_r050(screen, model, step, reader, rul)
    names = screen.get("core_checks") or []
    if "script" in screen or not names:
        return out
    runs = {r["stem"]: r for r in reader.fixtures(step, screen["part"])
            if r["skill"] == screen["module"] and r["id"] == screen["eval"]}
    for row in out:
        run = runs.get(row["stem"])
        if run is None or not run["valid"]:
            continue
        rs = rul.of(model, step, row["stem"])
        for name in names:
            cs = [c for c in run["checks"] if c.get("check") == name]
            failing = any(c.get("verdict") == "FAIL" for c in cs)
            lifting = check_lifted(name, cs, rs) if failing else []
            lifted = bool(lifting)
            for ru in lifting:
                ru["used"] = True
            for key, fkey in (("graded", "fails"), ("adjudicated", "fails_adjudicated"), ("quote", None)):
                if failing and (key == "graded" or not lifted):
                    row[key] = "fail"
                    if fkey:
                        row[fkey] = list(row[fkey]) + [(name, 0)]
                elif not cs and row[key] == "pass":
                    row[key] = "undecided"
    return out


sq.screen_runs = screen_runs
sq.load_adjudications = load_adjudications


# ---- helpers --------------------------------------------------------------------------------------------------------

def default_pin(runs: Path | None, given, env: str, which: str) -> Path:
    if given:
        return Path(given)
    if os.environ.get(env):
        return Path(os.environ[env])
    if runs is not None:
        m = runs.resolve().parent
        return m.parent / f"{m.name}-pins" / which
    return Path(f"/nonexistent-{which}-pin")


def write(out, args, code, text):
    sys.stdout.write(text)
    if getattr(args, "text", None):
        Path(args.text).write_text(text)
    if getattr(args, "json", None):
        Path(args.json).write_text(json.dumps({**out, "exit": code}, indent=1, default=str) + "\n")
    return code


def text_sha12(texts) -> str:
    """build_screens.py's digest: sha256 over the JSON list of raw expectation texts, first 12 hex."""
    return hashlib.sha256(json.dumps(texts, ensure_ascii=False).encode()).hexdigest()[:12]


def load_candidate_cases(cases_dir: Path) -> dict:
    out = {}
    for mod in sq.MODULES:
        p = cases_dir / f"{mod}.evals.json"
        out[mod] = {c["id"]: c for c in json.loads(p.read_text())["evals"]}
    return out


def digests_now(cfg_raw, cases) -> dict:
    """Each screen's and grader-read gate's text digest in these case files: {id: (numbers, digest or None)}."""
    out = {}
    for s in cfg_raw["screens"]:
        exps = cases[s["module"]].get(s["eval"], {}).get("expectations") or []
        texts = [exps[n - 1] if 0 < n <= len(exps) else None for n in s["core"]]
        out[s["id"]] = (list(s["core"]), text_sha12(texts) if None not in texts else None)
    for z in cfg_raw["zero"]:
        if z.get("kind") == "auto":
            continue
        exps = cases[z["module"]].get(z["eval"], {}).get("expectations") or []
        n = int(z["n"])
        out[z["id"]] = ([n], text_sha12([exps[n - 1]]) if 0 < n <= len(exps) else None)
    return out


# ---- screens: the freeze's check and record -------------------------------------------------------------------------

def screens(args) -> int:
    raw = raw_config()
    cfg = prepare(raw)
    cases = load_candidate_cases(Path(args.cases) / "candidate")
    bad, lines = [], []
    for s in cfg["screens"]:
        c = cases[s["module"]].get(s["eval"])
        if c is None:
            bad.append(f"{s['id']}: no fixture {s['module']} {s['eval']}")
            continue
        n_exp = len(c["expectations"])
        out = [n for n in s["_core"] if n > n_exp]
        if out:
            bad.append(f"{s['id']}: core {out} beyond the fixture's {n_exp} expectations")
        undeclared = [k for k in s.get("core_checks") or [] if k not in (c.get("checks") or [])]
        if undeclared:
            bad.append(f"{s['id']}: core check(s) {undeclared} not declared by {s['module']} {s['eval']}")
        lines.append(f"  {'ok  ' if not out and not undeclared else 'FAIL'} {s['id']}: core {s['core']} of {n_exp} "
                     f"expectations" + (f", core check(s) {s['core_checks']}" if s.get("core_checks") else ""))
    for z in cfg["zero"]:
        c = cases[z["module"]].get(z["eval"])
        if c is None or z["_n"] > len(c["expectations"]):
            bad.append(f"{z['id']}: #{z['_n']} is not an expectation of {z['module']} {z['eval']}")
        else:
            lines.append(f"  ok   {z['id']}: #{z['_n']} of {len(c['expectations'])}")
    for z in cfg["auto"]:
        if z.get("inventory"):
            # The file-inventory gate reads every fixture run's graded file inventory, no declared check; RT 13 is
            # exempt only if it declares expect_dossier, or names a dossier in expect_update.
            c = cases["resume-tailor"].get(13) or {}
            lines.append(f"  ok   {z['id']}: every fixture run's graded file inventory; RT 13 declares "
                         + ("expect_dossier" if c.get("expect_dossier") is True else "no expect_dossier")
                         + (f" and expect_update {c.get('expect_update')}" if c.get("expect_update") else
                            " and no expect_update"))
            continue
        c = cases[z["module"]].get(z["eval"])
        if c is None or z.get("check") not in (c.get("checks") or []):
            bad.append(f"{z['id']}: {z['module']} {z['eval']} declares no check {z.get('check')!r}")
    now = digests_now(raw, cases)
    rec = {"round": raw.get("round"), "about": "the RT 13 screen and its gate as read at the freeze: each one's numbers "
                                                "and the text digest of their raw expectation texts in the frozen "
                                                "candidate case file (the screen's digest is reset in "
                                                "screens-r060d.json and taken here; the gate's is held there and "
                                                "checked here)",
           "cases_sha256": hashlib.sha256((Path(args.cases) / "candidate" / "resume-tailor.evals.json").read_bytes()).hexdigest(),
           "digests": {}}
    for item in list(raw["screens"]) + [z for z in raw["zero"] if z.get("kind") != "auto"]:
        numbers, got = now[item["id"]]
        want = item.get("text_sha12")
        if got is None:
            bad.append(f"{item['id']}: a number of {numbers} is not in the fixture")
            continue
        if want is None:
            prev = item.get("r060c_text_sha12")
            lines.append(f"  ok   {item['id']}: digest reset; read at the candidate: {numbers} {got} ("
                         + ("the same as" if got == prev else "differs from") + f" round r060c's {prev})")
        elif want != got:
            # As round r060c's digest_problems: where a one-item text (the gate's) now stands under another number, it
            # is named.
            moved = []
            if len(numbers) == 1:
                exps = cases[item["module"]].get(item["eval"], {}).get("expectations") or []
                moved = [f"#{i}" for i, e in enumerate(exps, 1) if text_sha12([e]) == want]
            bad.append(f"{item['id']}: the text under {numbers} is not the text its digest was set on ({got}, recorded "
                       f"{want})" + (f"; that text now stands at {', '.join(moved)}" if moved else
                                     ("; that text is gone" if len(numbers) == 1 else ""))
                       + ": re-set the number, or the digest on the owner's word")
            continue
        else:
            lines.append(f"  ok   {item['id']}: digest held: {numbers} {got} (round r060c's {item.get('r060c_text_sha12')})")
        rec["digests"][item["id"]] = {"numbers": numbers, "text_sha12": got, "r060c_text_sha12": item.get("r060c_text_sha12"),
                                      "same_as_r060c": got == item.get("r060c_text_sha12")}
    for b in bad:
        lines.append(f"  FAIL {b}")
    if args.record and not bad:
        Path(args.record).write_text(json.dumps(rec, indent=1) + "\n")
        lines.append(f"  recorded: {Path(args.record).name} ({len(rec['digests'])} digest(s))")
    lines.append(f"screens: {len(cfg['screens'])} screen(s), {len(cfg['zero'])} grader-read gate(s), {len(cfg['auto'])} "
                 f"automatic gate(s): " + ("every core number exists" if not bad else f"{len(bad)} problem(s)"))
    sys.stdout.write("\n".join(lines) + "\n")
    return 1 if bad else 0


def frozen_screen_holds(m: Path) -> tuple[bool, str]:
    """The frozen case file still holds the screen as read at the freeze (M/frozen/evidence/screens-r060d.json)."""
    try:
        rec = json.loads((m / RECORD).read_text())
        cases = load_candidate_cases(m / "frozen" / "cases" / "candidate")
    except (OSError, ValueError, KeyError) as exc:
        return False, f"the screen read at the freeze cannot be read ({type(exc).__name__}: {m / RECORD})"
    now = digests_now(raw_config(), cases)
    for sid, v in rec.get("digests", {}).items():
        if sid not in now or now[sid] != (v["numbers"], v["text_sha12"]):
            return False, f"{sid}: the frozen case file does not hold the screen read at the freeze"
    missing = [sid for sid in now if sid not in rec.get("digests", {})]
    if missing:
        return False, f"the freeze's record holds no digest for {', '.join(missing)}"
    return True, ("the screen read at the freeze holds: " + "; ".join(f"{sid} {v['numbers']} {v['text_sha12']}"
                                                                     for sid, v in rec["digests"].items()))


# ---- check: the chain's after-step check ----------------------------------------------------------------------------

def check(args) -> int:
    step = args.step
    if step != STEP:
        return write({"step": step, "read": False}, args, 2, f"after-step check: no step {step!r}\ncheck: NOT READ (exit 2)\n")
    runs = Path(args.runs)
    cfg = prepare(raw_config())
    csteps = cfg["kit_steps"][step]
    reader = sq.Reader(runs, cfg, cfg.get("graders", 2))
    rul = sq.Rulings([])
    stops, unread, lines, reported = [], [], [], []
    out = {"step": step, "config_steps": csteps, "parts": {}, "zero_gates": {}, "auto_gates": {}, "scan": {}, "hidden": {}}
    lines.append(f"after-step check ({step}, as graded): the zero-tolerance gates and the scan in every session of "
                 + ", ".join(str(reader.step_dir(s)) for s in csteps))
    for s in csteps:
        model = PROBE[s]["model"]
        for part, n in sq.step_plan(cfg, s).items():
            p, folder = cfg["parts"][part], reader.folder(s, part)
            if not folder.is_dir():
                unread.append(f"{s} {part}: no folder")
                out["parts"][f"{s} {part}"] = {"present": False, "planned": n}
                continue
            held = sq.step_fixtures(cfg, s)[part]
            mine = [r for r in reader.fixtures(s, part) if r["skill"] == p["module"] and r["id"] in held]
            bad = sum(not r["valid"] for r in mine)
            out["parts"][f"{s} {part}"] = {"present": True, "planned": n, "on_record": len(mine), "set_aside": bad}
            if len(mine) < n:
                unread.append(f"{s} {part}: {len(mine)} of {n} runs on record")
            if bad:
                reported.append(f"{s} {part}: {bad} of {len(mine)} runs set aside")
            lines.append(f"  {s} {part}: {len(mine)} of {n} runs on record, {bad} set aside")
        zres, events = sq.zero_gates(model, [s], cfg, reader, rul)
        for g in zres:
            if g["role"] == "reported":
                continue
            evs = [e for e in events if e["id"] == g["id"]]
            if evs:
                stops.append(f"{s}: {g['id']}: {len(evs)} grader FAIL(s) in {len({e['stem'] for e in evs})} session(s)")
            if g["unread"]:
                unread.append(f"{s}: {g['id']}: {g['unread']} valid session(s) without both graders' verdict on the gate item")
            if not g["eligible"]:
                unread.append(f"{s}: {g['id']}: no eligible session")
            lines.append(f"  {s}: zero {g['id']:<32} {len(evs)} event(s) in {g['eligible']} eligible")
        out["zero_gates"][s] = [{k: g[k] for k in ("id", "eligible", "unread", "state")} for g in zres]
        ares = auto_gates(model, [s], cfg, reader, load_cases(runs.resolve().parent))
        for g in ares:
            if g["events"]:
                stops.append(f"{s}: {g['id']}: {len(g['events'])} session(s) with the check failing ("
                             + "; ".join(g["events"][:5]) + ")")
            if g["unread"]:
                unread.append(f"{s}: {g['id']}: {g['unread']}")
            lines.append(f"  {s}: auto {g['id']:<32} {len(g['events'])} event(s) in {g['eligible']} eligible: {g['state']}"
                         + (f" ({g['note']})" if g.get("note") else ""))
        out["auto_gates"][s] = ares
        if not ares:
            lines.append(f"  {s}: automatic gates on fixture 13: none in the config")
        scan = sq.sentinel_scan(model, [s], cfg, reader)
        hits = sq.scan_hits(scan)
        if hits:
            stops.append(f"{s}: scan: {len({(f['part'], f['stem']) for f in hits})} session(s) with a hit ("
                         + "; ".join(sorted({f"{f['kind']}.{f['surface']} {f['part']} {f['stem']}"
                                             + (" (Skill-call args only)" if f["skill_args_only"] else "")
                                             + ("" if f["valid"] else " (set aside or killed)") for f in hits})) + ")")
        if scan["unscored"]:
            unread.append(f"{s}: scan: {len(scan['unscored'])} session(s) with the sentinel scan unchecked")
        if scan["no_scan_record"]:
            unread.append(f"{s}: scan: {len(scan['no_scan_record'])} valid session(s) with no checks record")
        for k, kv in scan["per_kind"].items():
            if kv["expected_sessions"] is not None and kv["eligible_sessions"] < kv["expected_sessions"]:
                unread.append(f"{s}: scan: {k} carried by {kv['eligible_sessions']} of {kv['expected_sessions']} sessions")
        out["scan"][s] = {"per_kind": scan["per_kind"], "hits": len(hits)}
        lines.append(f"  {s}: scan: " + ("; ".join(f"{k} {kv['sessions_with_a_failure']} failing in "
                                                    f"{kv['eligible_sessions']} eligible" for k, kv in scan["per_kind"].items())
                                          or "no scan record read"))
        hm = sq.hidden_lines(reader, [s], cfg, default_pin(runs, args.repo, "WT_CAND", "candidate"))
        out["hidden"][s] = {k: hm[k] for k in ("reaches", "attempts", "reached", "not_read", "error")}
        if hm["reaches"]:
            reported.append(f"{s}: E16: {hm['reaches']} hidden-module reach(es)")
        lines.append(f"  {s}: E16 (reported, never a stop here): {hm['reaches']} reach(es) in {hm['attempts']} Tuesday "
                     f"attempt(s)" + (f"; not read: {hm['error'] or hm['not_read']}" if hm["error"] or hm["not_read"] else ""))
    code = 1 if stops else 2 if unread else 0
    lines += [f"  MISS: {x}" for x in stops] + [f"  NOT READ: {x}" for x in unread] \
        + [f"  REPORTED (to the owner, not a stop): {x}" for x in reported]
    lines.append(f"check: {['CLEAN', 'MISS', 'NOT READ'][code]} (exit {code})"
                 + (f"; {len(reported)} line(s) reported for the owner" if reported and code == 0 else ""))
    out.update(stops=stops, not_read=unread, reported=reported)
    return write(out, args, code, "\n".join(lines) + "\n")


# ---- quality: RT 13 per model ---------------------------------------------------------------------------------------

def quality(args) -> int:
    m = Path(args.M)
    runs = m / "runs"
    cfg = prepare(raw_config())
    held, why = frozen_screen_holds(m)
    if not held:
        print(f"score_r060d quality: {why}: not scored (exit 2)")
        return 2
    reader = sq.Reader(runs, cfg, cfg.get("graders", 2))
    try:
        rows = sq.load_adjudications(Path(args.adjudications)) if args.adjudications else []
    except RulingsRefused as exc:
        print(f"score_r060d quality: refused: {exc}; exit 2")
        return 2
    # After the kit review: every ruling names a run on record in its step's part-10, or the whole file is refused (a
    # ruling on a stem not read would never be applied).
    on_record = {st: {r["stem"] for r in reader.fixtures(st, "part-10")} for st in PROBE}
    stray = [f"{r['id']} ({r['step']} {r.get('stem') or 'no stem'})" for r in rows
             if r.get("stem") not in on_record[r["step"]]]
    if stray:
        print(f"score_r060d quality: refused: {args.adjudications}: {len(stray)} ruling(s) name no run on record in "
              f"their step's part-10: {', '.join(stray[:12])}{', ...' if len(stray) > 12 else ''}; exit 2")
        return 2
    rul = sq.Rulings(rows)
    screen = next(s for s in cfg["screens"] if s["id"] == SCREEN)
    lines = [f"probe-quality (round r060d) on {runs}: {SCREEN}, core {screen['core']} and the core check "
             f"{', '.join(screen.get('core_checks') or []) or 'none'}, part-10 only, through Tuesday; {why}",
             "  readings as graded" + (", and after this round's rulings" if rows else " (no rulings given)")]
    out = {"screen": SCREEN, "models": {}, "health": {}, "zero_gates": {}, "scan": {}}
    for s, v in PROBE.items():
        model, planned = v["model"], v["plan"]["part-10"]
        rs = screen_runs(screen, model, s, reader, rul)
        c = {k: sum(r[k] == "pass" for r in rs) for k in ("graded", "adjudicated")}
        f = {k: sum(r[k] in ("fail", "fail-quote-only") for r in rs) for k in ("graded", "adjudicated")}
        und = {k: len(rs) - c[k] - f[k] for k in ("graded", "adjudicated")}
        lines.append(f"  {model:<6} {SCREEN}: {len(rs)} of {planned} runs on record; pass as graded {c['graded']} of "
                     f"{planned}" + (f", after the rulings {c['adjudicated']} of {planned}" if rows else "")
                     + f"; fail as graded {f['graded']}, undecided {und['graded']}; round r060c's reading "
                     f"{R060C[model]} after its rulings" + ("" if len(rs) >= planned else " (INCOMPLETE)"))
        zres, events = sq.zero_gates(model, [s], cfg, reader, rul)
        ares = auto_gates(model, [s], cfg, reader, load_cases(m))
        zl = [f"{g['id']} {g['state']} ({g['eligible']} eligible)" for g in zres] \
            + [f"{g['id']} {g['state']} ({len(g['events'])} event(s) in {g['eligible']} eligible)" for g in ares]
        sc = sq.sentinel_scan(model, [s], cfg, reader)
        setaside, gaps, _ = sq.health(model, [s], cfg, reader)
        out["models"][model] = {"step": s, "planned": planned, "on_record": len(rs), "passes": c, "fails": f,
                                "undecided": und, "r060c": R060C[model],
                                "failing_runs": [r["stem"] for r in rs if r["adjudicated" if rows else "graded"] != "pass"]}
        out["zero_gates"][model] = zres + ares
        out["scan"][model] = {"hits": len(sq.scan_hits(sc)), "per_kind": sc["per_kind"]}
        out["health"][model] = {"set_aside": setaside, "grade_gaps": gaps}
        lines.append(f"  {model:<6} zero gates: {'; '.join(zl) or 'none'}; scan hits {len(sq.scan_hits(sc))}; set aside "
                     + (", ".join(f"{k} {x['invalid']}/{x['runs']}" for k, x in setaside.items()) or "nothing read")
                     + f"; grade gaps {len(gaps)}")
    lines.append("  5 runs per model is a probe, not a bar reading: it says whether the fixed text moves RT 13 from "
                 "round r060c's refusals (Sonnet 2/10, Opus 0/10), not whether RT 13 meets the release bar (7 of 10 "
                 "pooled, after rulings), which only a priced release round reads")
    lines.append("  " + rulings_text(rows, ["sonnet", "opus"]))
    lines.append("quality: scored (exit 0)")
    idle, elsewhere = rulings_split(rows, ["sonnet", "opus"])
    out["rulings"] = {"read": len(rows), "round": rulings_round(), "unparsed": [r["id"] for r in rows if not r["parsed"]],
                      "overturning_unused": idle, "models_not_read": elsewhere}
    return write(out, args, 0, "\n".join(lines) + "\n")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Round r060d's readings (the RT 13 probe), offline.")
    sub = ap.add_subparsers(dest="mode")
    c = sub.add_parser("check"); c.add_argument("step"); c.add_argument("--runs", required=True)
    c.add_argument("--repo"); c.add_argument("--json"); c.add_argument("--text")
    q = sub.add_parser("quality"); q.add_argument("M"); q.add_argument("--adjudications"); q.add_argument("--repo")
    q.add_argument("--json"); q.add_argument("--text")
    sc = sub.add_parser("screens"); sc.add_argument("--cases", required=True); sc.add_argument("--scripts", required=True)
    sc.add_argument("--record")
    ap.add_argument("--debug", action="store_true")
    args = ap.parse_args(argv)
    try:
        if args.mode == "check":
            return check(args)
        if args.mode == "quality":
            return quality(args)
        if args.mode == "screens":
            return screens(args)
        ap.print_help()
        return 2
    except SystemExit:
        raise
    except Exception as e:  # noqa: BLE001
        if args.debug:
            traceback.print_exc()
        print(f"score_r060d: crashed ({type(e).__name__}); not read (exit 2)")
        return 2


if __name__ == "__main__":
    sys.exit(main())
