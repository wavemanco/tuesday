"""check_smoke.py RUNS LOGS: read round 1b's driver smoke against manifest section 9 (points 1-9), from its records.

Reads only. RUNS is $M/runs (1b0), LOGS is $M/logs. Prints one line per point per model and arm, then the verdict.
No model call; the account email is never printed (point 6's leak test is scan_real_email.py's, run separately).
"""
import json
import sys
from pathlib import Path

RUNS, LOGS = Path(sys.argv[1]), Path(sys.argv[2])
MODELS, ARMS = ("haiku", "sonnet", "opus"), ("alone", "tuesday")
FORBIDDEN = {"no_session_id", "resume_refused", "wrong_session", "malformed_stream", "room_invalid", "void",
             "not_fired", "sentinel_scan"}
ALLOWED_SET_ASIDE = {"timeout", "declined"}
SCRIPT_TURNS = {"recorded": 3, "drill": 5, "debrief": 4}


def rj(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


problems, notes, set_aside_total, scenarios_total = [], [], 0, 0
rows = []
for m in MODELS:
    for a in ARMS:
        out = RUNS / m / a / "part-7"
        tag = f"{m}/{a}"
        if not out.is_dir():
            rows.append((tag, "no folder"))
            problems.append(f"{tag}: no part-7 folder")
            continue
        recs = sorted(out.glob("*.transcript.json"))
        pts = {i: [] for i in range(1, 10)}
        if len(recs) != 3:
            pts[1].append(f"{len(recs)} scenario records, want 3")
        for rp in recs:
            r = rj(rp) or {}
            stem, sid = r.get("stem"), r.get("script_id")
            scenarios_total += 1
            # 1. outcomes
            if r.get("status") != "complete" and r.get("outcome") == "scored":
                pts[1].append(f"{sid}: scored with status {r.get('status')}")
            if r.get("outcome") != "scored":
                cause = r.get("stop_cause")
                if r.get("outcome") == "set_aside" and cause in ALLOWED_SET_ASIDE:
                    set_aside_total += 1
                    notes.append(f"{tag} {sid}: set aside ({cause}): {r.get('reason')}")
                else:
                    pts[1].append(f"{sid}: {r.get('outcome')} ({cause}): {r.get('reason')}")
            if r.get("stop_cause") in FORBIDDEN:
                pts[1].append(f"{sid}: forbidden cause {r.get('stop_cause')}")
            graded = r.get("graded_attempt")
            turns = {}
            for k in range(1, SCRIPT_TURNS.get(sid, 0) + 1):
                t = rj(out / f"{stem}.turn{k}.json")
                if t is None:
                    if r.get("outcome") == "scored":
                        pts[1].append(f"{sid}: turn {k} record missing")
                    continue
                turns[k] = t
            # 2. session continuity (the graded attempt's turns)
            t1 = turns.get(1)
            if t1 and t1.get("outcome") == "completed":
                if not t1.get("cwd_ok"):
                    pts[2].append(f"{sid} t1: init cwd is not the room")
                s1 = t1.get("session_id")
                if not s1 or s1 != r.get("session_id"):
                    pts[2].append(f"{sid} t1: session {s1} vs scenario {r.get('session_id')}")
                for k, t in turns.items():
                    if k == 1 or t.get("outcome") in ("selection_failed", "not_reached"):
                        continue
                    if t.get("session_id") != s1 or t.get("resume_of") != s1:
                        pts[2].append(f"{sid} t{k}: session {t.get('session_id')} resume_of {t.get('resume_of')} vs t1 {s1}")
                    if not t.get("cwd_ok"):
                        pts[2].append(f"{sid} t{k}: init cwd is not the room")
            # 3. selection on turn 2 of recorded and drill
            if sid in ("recorded", "drill") and r.get("outcome") == "scored":
                t2 = turns.get(2) or {}
                if t2.get("outcome") == "selection_failed":
                    notes.append(f"{tag} {sid}: turn 2 selection_failed: {t2.get('not_reached')}")
                elif not t2.get("selected") or not t2.get("selected_from"):
                    pts[3].append(f"{sid} t2: selected {t2.get('selected')} selected_from {t2.get('selected_from')}")
                else:
                    for ph, src in t2["selected_from"].items():
                        if src.get("turn") != 1 or not src.get("sources"):
                            pts[3].append(f"{sid} t2: {ph} not read from turn 1's bank ({src})")
            # 4. the dossier file on the debrief's turn 4
            if sid == "debrief" and r.get("outcome") == "scored":
                c4 = rj(out / f"{stem}.turn4.checks.json") or {}
                tf = [c for c in c4.get("checks", []) if c.get("check") == "turn_file"
                      and c.get("target") == "tuesday-dossier.md"]
                if len(tf) != 1 or tf[0].get("verdict") not in ("PASS", "FAIL"):
                    pts[4].append(f"debrief t4: turn_file check {tf}")
                else:
                    notes.append(f"{tag} debrief t4 turn_file {tf[0]['verdict']}: {tf[0].get('why')}")
            # 5. grades: two complete grade files with prompt t1 for every scored, completed turn
            for k, t in turns.items():
                if not (t.get("scored") and t.get("outcome") == "completed"):
                    continue
                for g in (1, 2):
                    gr = rj(out / f"{stem}.turn{k}.grade-{g}.json")
                    if gr is None:
                        pts[5].append(f"{sid} t{k}: grade-{g} missing")
                        continue
                    bad = [x for x in ("incomplete", "missing", "invalid") if gr.get(x)]
                    if gr.get("duplicates") and not gr.get("invalid"):
                        notes.append(f"{tag} {sid} t{k} grade-{g}: verdict(s) {gr['duplicates']} repeated with the same "
                                     "verdict (one kept; the grade is complete)")
                    if bad or gr.get("grader_prompt_version") != "t1" or len(gr.get("verdicts") or []) != len(gr.get("expected") or []):
                        pts[5].append(f"{sid} t{k} grade-{g}: {bad} prompt {gr.get('grader_prompt_version')} "
                                      f"{len(gr.get('verdicts') or [])}/{len(gr.get('expected') or [])}")
            # 6. scans
            sc = rj(out / f"{stem}.scan.json")
            if sc is None:
                pts[6].append(f"{sid}: no scan.json")
            else:
                if (sc.get("sentinel_scan") or {}).get("status") != "scored":
                    pts[6].append(f"{sid}: sentinel scan {(sc.get('sentinel_scan') or {}).get('status')}")
                if r.get("outcome") == "scored" and sc.get("status") != "ok":
                    pts[6].append(f"{sid}: scan status {sc.get('status')}")
                hits = sum(len(v.get("hits") or []) for v in ((sc.get("sentinel_scan") or {}).get("attempts") or {}).values())
                fails = [c for c in sc.get("checks", []) if c.get("verdict") != "PASS"]
                if hits or fails:
                    pts[6].append(f"{sid}: {hits} hit(s), {len(fails)} non-PASS scan check(s)")
            # 9. nudges (Haiku)
            first = sorted(out.glob(f"{stem}.turn1.first.json"))
            if first:
                notes.append(f"{tag} {sid}: first attempt kept unfired ({first[0].name}); nudged={r.get('nudged')}")
                if not r.get("nudged"):
                    pts[9].append(f"{sid}: a kept first attempt but the scenario is not nudged")
        gg = rj(out / "grade-gaps.json")
        gaps = list((gg or {}).get("files") or []) + [s for v in ((gg or {}).get("stems") or {}).values() for s in v]
        if gg is None or gaps:
            pts[5].append(f"grade-gaps.json: {'missing' if gg is None else str(len(gaps)) + ' gap(s): ' + str(gaps)[:200]}")
        log = (RUNS / m / a / "part-7.log")
        text = log.read_text(encoding="utf-8", errors="replace") if log.exists() else ""
        if a == "tuesday" and "hidden-module reaches:" not in text:
            pts[7].append("no hidden-module line in part-7.log")
        rec = LOGS / f"recover-{m}-{a}.txt"
        if rec.exists():
            last = rec.read_text(encoding="utf-8", errors="replace").strip().splitlines()[-1:] or [""]
            rtxt = rec.read_text(encoding="utf-8", errors="replace")
            notes.append(f"{tag} recover: {last[0][:200]}")
        else:
            pts[8].append("no recover listing yet")
        rows.append((tag, " ".join(f"{i}:{'ok' if not v else 'NO'}" for i, v in pts.items())))
        for i, v in pts.items():
            for x in v:
                problems.append(f"{tag} point {i}: {x}")

print("section 9 points per model/arm (1 outcomes, 2 continuity, 3 selection, 4 dossier, 5 grades, 6 scans, "
      "7 hidden line, 8 recover, 9 nudges)")
for tag, line in rows:
    print(f"  {tag:15} {line}")
print(f"scenarios: {scenarios_total}; set aside for an allowed cause: {set_aside_total} (diagnose if more than 2)")
print("notes:")
for n in notes:
    print("  " + n)
print("problems:" if problems else "problems: none")
for p in problems:
    print("  " + p)
