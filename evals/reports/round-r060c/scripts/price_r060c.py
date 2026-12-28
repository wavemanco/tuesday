#!/usr/bin/env python3
"""price_r060c.py [--kit DIR] [--scripts FILE] [--mi-scripts FILE]: round r060c's steps priced exactly as round r060's
price_r060.py priced them (ldf/score-r060/price_r060.py, kept unchanged as the record), as round r060b's price_r060b.py
did, with no routing row (round r060's routing stands; its spend is carried) and held to the stop rule's block of
ldf/kit-r060c (lib/stop_rule.py HIGH, ESTIMATE, CARRIED, CARRIED_ROUND, BATCH_HIGH and PROVISIONAL; lib/step_cost.py's
rates). It prints each step, the two phases (the quick check this week with its preflight; the rest after the 24
December reset with its own), E21 at each start, and the batch's projection: rounds r060's and r060b's 34.9189 points
from their records plus this round's steps at their estimates (80.9189), against the approved 77.7 (3.2189 over) and the
proposed 86.4 (77.7 + round r060b's quick-check spend 8.6456, rounded up to a tenth), which is provisional until the
owner's word. Each figure that needs the owner's word is printed as a line TO THE OWNER.
Round r060b's docstring follows, then round r060's ("today's routing evidence" is round r060's: no routing step runs in
rounds r060b and r060c):
price_r060b.py: round r060b's steps priced exactly as round r060's price_r060.py priced them, with no routing row (round
r060's routing stands; its spend is carried) and held to the stop rule's block of ldf/kit-r060b (lib/stop_rule.py
HIGH, ESTIMATE, CARRIED and BATCH_HIGH; lib/step_cost.py's rates). It prints each step, the two phases (the quick check
this week with its preflight; the rest after the 24 December reset with its own), E21 at each start, and the batch's
projection: round r060's 26.2733 points from its records plus this round's steps at their estimates, against 77.7.
Round r060's docstring follows ("today's routing evidence" is round r060's: no routing step runs in round r060b).
Release 0.6.0's chain priced from the plan's per-run costs (ldf/next-release-plan-2.md
section 5, "How it is priced"), step by step as the kit runs it, held to the plan's rows and to the stop rule's block
(the kit's lib/stop_rule.py HIGH and ESTIMATE; lib/step_cost.py's rates), with today's routing evidence beside it.

The plan's cost basis, copied with its sources:
  - per run with graders, 0.5.0's (evals/reports/round-r050/scores/cost.txt, its sessions and graders by step and part):
    job-underwriter ($23.70 + $23.56) / 70 on Sonnet, $79.03 / 70 on Opus, $3.36 / 14 on Haiku; mock-interview
    ($24.96 + $24.63) / 50, $93.27 / 60, $2.77 / 10; resume-tailor ($16.47 + $16.38) / 70, $52.51 / 70, $1.61 / 14;
    a drill or debrief scenario ($53.55 + $51.97) / 20, $182.94 / 20, $6.56 / 4; JU 2 ($3.41 + $3.52) / 10 and
    $11.99 / 10, RT 6 ($2.38 + $2.35) / 10 and $7.76 / 10 (round r050b's own, for the early Opus runs);
  - new: a writing fixture at 1.6 times a CV run; a three-turn script $3.60 on Sonnet ($1.20 a turn), $1.80 for the
    resumed CV (half a three-turn script, as the plan's build priced it), Opus and Haiku in the drill-and-debrief
    ratio; the saved copy (decision 2) as one more turn on each approval-script run, a third of a three-turn script;
  - a routing session $7.46, $98.86 and $189.05 per 330 on Haiku, Sonnet and Opus, at 1, 5 and 7 points per 330;
    a control regrade $10.41 per 140 (two grades), at $14.3 a point;
  - points at 0.5.0's readings (evals/spend.md:44-54): $396.53 over 16 on Sonnet ($24.78), $478.88 over 13 on Opus
    ($36.84), $14.30 a point for Haiku's sample;
  - high = estimate x 1.25, rounded up to a tenth.
Today's evidence (manifest section 4): round r060p's Haiku routing pair cost $10.48 against the $7.46 planned for the
same 330 sessions (ldf/decisions.md, 14 December 01:25 UTC: 0.5.0's own text cost more than on 10 December, and the
fixes' text 39% more than 0.5.0's the same day), a ratio of 1.4048. Haiku's routing is priced from it: 2.09 points,
above its approved high of 1.9, which goes to the owner. The stop rule's block keeps the approved figures (Haiku's
routing at the plan's cost, estimate 1.49, high 1.9) until the owner re-approves them, so at the evidence price the step
runs over its high and is reported (within 1.5 times it, 2.85). Sonnet's and Opus's routing are shown at the plan's cost
and at that same ratio, so the owner sees the risk; the routing steps' total at the ratio is set against their highs,
and the latest chain starts that difference moves (rel-opus's and the control's) are printed.
The two approval scripts priced by their turns (after the review): each turn of a script is a live session turn with
two graders, and the plan's prices are for a three-turn script and half of one. Read from the candidate's
resume-tailor transcripts.json (--scripts, else git show of the commit kit.env's CAND_WANT names, 7224460, in the
session's checkout; round r060c, after the review: no longer the head of cand-060, which may move), each script's turns are
priced at the plan's own per-turn rate (a three-turn script's third), with the saved dated copy (decision 2, hook H7)
either a new turn on each (the plan's own form) or a check on a turn the script has (no new turn); and the two-session
script (hook H1, mock-interview's transcripts.json, --mi-scripts, else the same commit's), which the plan priced as a
three-turn script, by its turns too. Either file unread is a difference (exit 1): round r060c, after the review, a
two-session script that could not be read is no longer priced as the plan's 3 turns without a word, which made the
batch read 1.10 points low. A copy run away from the session's checkout needs --scripts and --mi-scripts. The difference
from the approved price is printed per step and for the chain, TO THE OWNER; the approved estimates and highs stand.
Prints every row; exit 0 when the kit's block equals these prices and the plan's rows, 1 when not (each difference
printed). A price above its approved high, or the chain above 77.7, is printed as TO THE OWNER, never hidden.
"""
import json
import re
import subprocess
import importlib.util
import math
import sys
from decimal import Decimal
from pathlib import Path

S = dict(ju=(23.70 + 23.56) / 70, mi=(24.96 + 24.63) / 50, rt=(16.47 + 16.38) / 70, scen=(53.55 + 51.97) / 20,
         ju2=(3.41 + 3.52) / 10, rt6=(2.38 + 2.35) / 10)
O = dict(ju=79.03 / 70, mi=93.27 / 60, rt=52.51 / 70, scen=182.94 / 20, ju2=11.99 / 10, rt6=7.76 / 10)
H = dict(ju=3.36 / 14, mi=2.77 / 10, rt=1.61 / 14, scen=6.56 / 4)
SO, SH = O["scen"] / S["scen"], H["scen"] / S["scen"]
for D, k in ((S, 1.0), (O, SO), (H, SH)):
    D.update(wr=1.6 * D["rt"], appr=3.6 * k, rcv=1.8 * k, f4=3.6 * k)
PT = dict(sonnet=(114.74 + 118.68 + 116.55 + 46.56) / 16, opus=(407.75 + 71.13) / 13, haiku=14.30, control=14.3)
ROUTE = dict(haiku=7.46 / 330, sonnet=98.86 / 330, opus=189.05 / 330)
RPTS = dict(haiku=1 / 330, sonnet=5 / 330, opus=7 / 330)
REGRADE = 10.41 / 140
EVIDENCE = 10.48 / 7.46          # round r060p's Haiku pair against the plan's price for the same 330 sessions
# Round r060c: the batch's high proposed for rounds r060, r060b and r060c together (provisional until the owner's word:
# lib/stop_rule.py PROVISIONAL), and the high approved for rounds r060 and r060b, which it would replace.
BATCH_HIGH = 86.4
APPROVED_BEFORE = 77.7


def hi(x):
    return math.ceil(x * 1.25 * 10 - 1e-9) / 10


def changed_set(D, n, mi_rooms):
    """The changed set at n runs a room: JU 7 rooms, RT 1-7, the 10 writing fixtures, the two approval scripts, MI's
    mi_rooms, the drill and debrief, MI 17 and 18, RT 18 and the two-session script (hook H1)."""
    return n * (7 * D["ju"] + 7 * D["rt"] + 10 * D["wr"] + D["appr"] + D["rcv"] + mi_rooms * D["mi"] + 2 * D["scen"]
                + 2 * D["mi"] + D["rt"] + D["f4"])


TURN = dict(sonnet=S["appr"] / 3, opus=O["appr"] / 3, haiku=H["appr"] / 3)


def saved_copy(model, n):
    return 2 * n * TURN[model]


# (step, sessions, dollars, points), in chain order. Rounds r060b and r060c: no routing step (round r060's stands).
STEPS = []
# Rounds r060's and r060b's spend from their records (round r060's chain log, 17 December 15:44 UTC; round r060b's, 18
# December 11:01 UTC), carried into the batch's projection: (round, step, points).
CARRIED = (("r060", "routing-haiku", 2.133), ("r060", "routing-sonnet", 6.5335), ("r060", "routing-opus", 9.1639),
           ("r060", "qc-opus", 0.2906), ("r060", "qc-sonnet", 8.1523),
           ("r060b", "qc-opus", 0.2945), ("r060b", "qc-sonnet", 8.3511))
CARRIED_ROUND = {"r060": 26.2733, "r060b": 8.6456}
CARRIED_TOTAL = 34.9189
PREFLIGHT_HIGH = 0.50
QUICK_CHECK = ("qc-opus", "qc-sonnet")
REST = ("side-sonnet", "side-opus", "haiku-sample", "rel-sonnet", "rel-opus", "control")
_d = 5 * O["ju2"] + 5 * O["rt6"]
STEPS.append(("qc-opus", 10, _d, _d / PT["opus"]))
_d = changed_set(S, 5, 5) + saved_copy("sonnet", 5)
STEPS.append(("qc-sonnet", 185, _d, _d / PT["sonnet"]))
STEPS.append(("side-sonnet", 42, 46.56, 46.56 / PT["sonnet"]))
STEPS.append(("side-opus", 40, 71.13, 71.13 / PT["opus"]))
_d = changed_set(H, 2, 5) + saved_copy("haiku", 2)
STEPS.append(("haiku-sample", 74, _d, _d / PT["haiku"]))
_d = changed_set(S, 5, 5) + saved_copy("sonnet", 5)
STEPS.append(("rel-sonnet", 185, _d, _d / PT["sonnet"]))
_d = changed_set(O, 10, 6) - (5 * O["ju2"] + 5 * O["rt6"]) + saved_copy("opus", 10)
STEPS.append(("rel-opus", 370, _d, _d / PT["opus"]))
_d = 280 * REGRADE
STEPS.append(("control", 280, _d, _d / PT["control"]))

# The plan's rows (section 5) for this round's steps: runs, dollars, points, high (row 1, routing, is round r060's).
PLAN = [("2. Quick check", ("qc-opus", "qc-sonnet"), 195, 234.3, 9.3, 11.8),
        ("3. Side samples and Haiku's sample", ("side-sonnet", "side-opus", "haiku-sample"), 156, 144.1, 5.7, 7.3),
        ("4. Release step, Sonnet x5", ("rel-sonnet",), 185, 224.4, 9.1, 11.4),
        ("5. Release step, Opus x10", ("rel-opus",), 370, 754.1, 20.5, 25.6),
        ("6. Truthfulness control", ("control",), 280, 20.8, 1.5, 1.9)]


def cand_want(kit: Path) -> str | None:
    """The candidate's full SHA as kit.env names it (CAND_WANT's default)."""
    m = re.search(r"^CAND_WANT=\$\{CAND_WANT:-([0-9a-f]{40})\}", (kit / "kit.env").read_text(), re.M)
    return m[1] if m else None


def script_turns(path: str | None, module: str = "resume-tailor", ids=("letter-approval", "cv-resumed"),
                 sha: str | None = None) -> tuple[dict | None, str]:
    """{script id: turn count} for the scripts named, from a transcripts.json (a path, else the session's checkout's
    commit <sha>, kit.env's CAND_WANT), and where it was read."""
    try:
        if path:
            raw, where = Path(path).read_text(), path
        else:
            if not sha:
                raise ValueError("kit.env names no CAND_WANT")
            repo = Path(__file__).resolve().parent.parent.parent / "rec"
            raw = subprocess.run(["git", "-C", str(repo), "show", f"{sha}:skills/{module}/evals/transcripts.json"],
                                 capture_output=True, text=True, check=True).stdout
            where = f"{sha[:7]} (kit.env CAND_WANT)'s skills/{module}/evals/transcripts.json"
        got = {s["id"]: len(s.get("turns") or []) for s in json.loads(raw)["transcripts"]}
        return {k: got[k] for k in ids}, where
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        return None, f"not read ({type(exc).__name__})"


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main(argv) -> int:
    kit = Path(argv[argv.index("--kit") + 1]) if "--kit" in argv else Path(__file__).resolve().parent.parent / "kit-r060c"
    bad, owner = [], []
    print("Round r060c's steps, priced from the plan's per-run costs as round r060 priced them (step, sessions, dollars, "
          "estimate, high):")
    rows = {}
    for step, n, d, p in STEPS:
        rows[step] = (n, d, p, hi(p))
        print(f"  {step:<15} {n:>4}  ${d:8.2f}  {p:8.4f}  high {hi(p):5.1f}")
    tn = sum(r[0] for r in rows.values())
    td, tp, th = (sum(r[i] for r in rows.values()) for i in (1, 2, 3))
    print(f"  {'all':<15} {tn:>4}  ${td:8.2f}  {tp:8.4f}  high {th:5.1f} (round r060c's steps; preflights apart)")
    print("The plan's rows (section 5) against these steps (runs, dollars, points, high):")
    for label, steps, runs, dollars, pts, high in PLAN:
        n = sum(rows[s][0] for s in steps)
        d = sum(rows[s][1] for s in steps)
        p = sum(rows[s][2] for s in steps)
        h = round(sum(rows[s][3] for s in steps), 1)
        ok = n == runs and abs(d - dollars) < 0.06 and abs(p - pts) < 0.06 and abs(h - high) < 1e-9
        bad += [] if ok else [f"{label}: {n}, ${d:.1f}, {p:.2f}, {h} against the plan's {runs}, ${dollars}, {pts}, {high}"]
        print(f"  {'ok  ' if ok else 'DIFF'} {label:<36} {n:>5} (plan {runs:>5})  ${d:7.1f} (plan ${dollars:7.1f})  "
              f"{p:5.2f} (plan {pts:4.1f})  high {h:4.1f} (plan {high:4.1f})")
    # The stop rule's block: each high and estimate as priced here, and rounds r060's and r060b's carried spend.
    sr = load(kit / "lib" / "stop_rule.py", "stop_rule_r060c")
    if list(sr.MEASURED) != [s for s, *_ in STEPS]:
        bad.append(f"stop_rule.py's measured steps {list(sr.MEASURED)} are not these {[s for s, *_ in STEPS]}")
    mine = {(r, s): str(v) for r, s, v in CARRIED}
    theirs = {(r, s): str(v) for r, terms in sr.CARRIED.items() for s, v in terms.items()}
    if (sr.CARRIED_TOTAL != Decimal(str(CARRIED_TOTAL)) or mine != theirs
            or {r: str(v) for r, v in sr.CARRIED_ROUND.items()} != {r: str(v) for r, v in CARRIED_ROUND.items()}):
        bad.append(f"stop_rule.py's CARRIED {theirs} ({sr.CARRIED_TOTAL}) is not rounds r060's and r060b's {mine} ({CARRIED_TOTAL})")
    for r, total in CARRIED_ROUND.items():
        if abs(sum(v for rr, _, v in CARRIED if rr == r) - total) > 1e-9:
            bad.append(f"round {r}'s carried terms add to {sum(v for rr, _, v in CARRIED if rr == r)}, not {total}")
    if abs(sum(v for *_, v in CARRIED) - CARRIED_TOTAL) > 1e-9 or abs(sum(CARRIED_ROUND.values()) - CARRIED_TOTAL) > 1e-9:
        bad.append(f"the carried terms add to {sum(v for *_, v in CARRIED)}, not {CARRIED_TOTAL}")
    proposed = math.ceil((APPROVED_BEFORE + CARRIED_ROUND["r060b"]) * 10 - 1e-9) / 10
    if abs(proposed - BATCH_HIGH) > 1e-9:
        bad.append(f"the proposed batch high {BATCH_HIGH} is not 77.7 + round r060b's {CARRIED_ROUND['r060b']} rounded up "
                   f"to a tenth ({proposed})")
    for step, (n, d, p, h) in rows.items():
        est = Decimal(str(math.ceil(p * 100 - 1e-9) / 100)).quantize(Decimal("0.01"))
        if sr.HIGH.get(step) != Decimal(str(h)) or sr.ESTIMATE.get(step) != est:
            bad.append(f"stop_rule.py {step}: high {sr.HIGH.get(step)}, estimate {sr.ESTIMATE.get(step)}; priced here "
                       f"{h}, {est}")
    if sr.BATCH_HIGH != Decimal(str(BATCH_HIGH)) or sr.APPROVED_BEFORE != Decimal(str(APPROVED_BEFORE)):
        bad.append(f"stop_rule.py BATCH_HIGH {sr.BATCH_HIGH} (approved before {sr.APPROVED_BEFORE}), the proposed "
                   f"{BATCH_HIGH} (approved before {APPROVED_BEFORE})")
    provisional = "BATCH_HIGH" in sr.PROVISIONAL
    print(f"  {'ok  ' if not [b for b in bad if b.startswith('stop_rule')] else 'DIFF'} lib/stop_rule.py's HIGH and "
          f"ESTIMATE (rounded up to the hundredth) are these prices; CARRIED {sr.CARRIED_TOTAL} ("
          + ", ".join(f"{r} {v}" for r, v in sr.CARRIED_ROUND.items()) + f"); BATCH_HIGH {sr.BATCH_HIGH}"
          + (" (PROVISIONAL: a freeze into a run folder refuses until the owner's word)" if provisional else " (final)"))
    # step_cost.py's rates are the plan's.
    sc = load(kit / "lib" / "step_cost.py", "step_cost_r060")
    rate_ok = (abs(sc.FIXTURE_DOLLARS_A_POINT["sonnet"] - PT["sonnet"]) < 1e-9 and abs(sc.FIXTURE_DOLLARS_A_POINT["opus"] - PT["opus"]) < 1e-9
               and abs(sc.FIXTURE_DOLLARS_A_POINT["haiku"] - PT["haiku"]) < 1e-9 and sc.GRADER_DOLLARS_A_POINT == PT["control"]
               and all(abs(sc.ROUTING_DOLLARS_A_POINT[m] - ROUTE[m] / RPTS[m]) < 1e-9 for m in ROUTE))
    bad += [] if rate_ok else ["lib/step_cost.py's dollars a point are not the plan's"]
    print(f"  {'ok  ' if rate_ok else 'DIFF'} lib/step_cost.py converts at the plan's dollars a point")
    # Rounds r060b and r060c: routing is carried from round r060's records, not priced. The two phases, E21 at each
    # start, and the batch's projection with the carried spend (round r060c: rounds r060's and r060b's).
    print(f"Rounds r060's and r060b's spend from their records, carried (no routing step runs; each preflight apart): "
          + " + ".join(f"{r} {s} {v}" for r, s, v in CARRIED) + f" = {CARRIED_TOTAL} ("
          + ", ".join(f"{r} {v}" for r, v in CARRIED_ROUND.items()) + ")")
    phases = {}
    for name, steps in (("the quick check (this week)", QUICK_CHECK), ("the rest (not before 2026-12-24T06:00:00Z)", REST)):
        est = sum(rows[s][2] for s in steps)
        est_r = sum(float(sr.ESTIMATE[s]) for s in steps)
        h = round(sum(rows[s][3] for s in steps), 1)
        start = min(80.0, 90.0 - h - PREFLIGHT_HIGH)
        phases[name] = (est_r, h)
        print(f"  {name}: {', '.join(steps)}: {est:.4f} points at the plan's cost (the stop rule's estimates {est_r:.2f}); "
              f"high {h:.1f}, with its preflight {h + PREFLIGHT_HIGH:.2f}; E21 at its start: a reading <= {start:.2f}%")
    q_est, q_hi = phases["the quick check (this week)"]
    r060_qc = sum(v for r, s, v in CARRIED if r == "r060" and s in QUICK_CHECK)
    r060b_qc = sum(v for r, s, v in CARRIED if r == "r060b" and s in QUICK_CHECK)
    print(f"  the quick check's start: estimate {q_est:.2f} (preflight 0.00 + " + " + ".join(f"{s} {sr.ESTIMATE[s]}" for s in QUICK_CHECK)
          + f"), high {q_hi + PREFLIGHT_HIGH:.2f} (preflight {PREFLIGHT_HIGH:.2f} + " + " + ".join(f"{s} {sr.HIGH[s]}" for s in QUICK_CHECK)
          + f"); the same two steps from their records: round r060 {r060_qc:.4f}, round r060b {r060b_qc:.4f}")
    owner.append(f"the quick check this week (preflight, qc-opus, qc-sonnet) is priced at {q_est:.2f} points at round "
                 f"r060's estimates (the same two steps spent {r060_qc:.4f} in round r060 and {r060b_qc:.4f} in round "
                 f"r060b, from their records), high {q_hi + PREFLIGHT_HIGH:.2f} with its preflight (the two steps "
                 f"{q_hi:.1f}), round r060b's own figures: the owner's word on this price is needed before the freeze "
                 f"(\"a new kit and price for the owner's approval before its quick check\")")
    ev_total = CARRIED_TOTAL + tp
    batch_est = CARRIED_TOTAL + sum(float(sr.ESTIMATE[s]) for s, *_ in STEPS)
    batch_hi = CARRIED_TOTAL + th
    print(f"  the batch (rounds r060, r060b and r060c): {CARRIED_TOTAL} carried + this round's estimates "
          f"{batch_est - CARRIED_TOTAL:.2f} = {batch_est:.4f} against the proposed high {BATCH_HIGH} "
          f"({BATCH_HIGH - batch_est:.4f} to spare){' (provisional)' if provisional else ''}; against the {APPROVED_BEFORE} "
          f"approved before, {batch_est - APPROVED_BEFORE:.4f} over; at this round's highs {batch_hi:.4f}"
          + (" (ABOVE IT: the projection, from records and estimates, holds the batch)" if batch_hi > BATCH_HIGH else ""))
    if batch_est > BATCH_HIGH:
        owner.append(f"the batch at the estimates is {batch_est:.4f}, above {BATCH_HIGH}")
    if batch_est > APPROVED_BEFORE:
        owner.append(f"the approved {APPROVED_BEFORE} no longer covers the batch: {CARRIED_TOTAL} carried + "
                     f"{batch_est - CARRIED_TOTAL:.2f} at the estimates = {batch_est:.4f}, {batch_est - APPROVED_BEFORE:.4f} "
                     f"over it before anything runs. Proposed: {BATCH_HIGH} ({APPROVED_BEFORE} + round r060b's quick-check "
                     f"spend {CARRIED_ROUND['r060b']}, rounded up to a tenth)"
                     + (", provisional in lib/stop_rule.py until the owner's word: a freeze into a run folder refuses until "
                        "then" if provisional else ""))
    owner.append(f"the batch's projection: {CARRIED_TOTAL} carried + {batch_est - CARRIED_TOTAL:.2f} at the estimates = "
                 f"{batch_est:.4f} against {BATCH_HIGH}, {BATCH_HIGH - batch_est:.4f} to spare; this round's steps over "
                 f"their estimates by more than that stop the chain for the owner (at all of this round's highs it "
                 f"would be {batch_hi:.4f})")
    # The two approval scripts by their turns (after the review).
    want = cand_want(kit)
    turns, where = script_turns(argv[argv.index("--scripts") + 1] if "--scripts" in argv else None, sha=want)
    two, where2 = script_turns(argv[argv.index("--mi-scripts") + 1] if "--mi-scripts" in argv else None,
                               "mock-interview", ("two-session",), sha=want)
    if turns is None:
        bad.append(f"the approval scripts' turns could not be read ({where}; a copy run elsewhere needs --scripts)")
    if two is None:
        bad.append(f"the two-session script's turns could not be read ({where2}; a copy run elsewhere needs --mi-scripts)")
    if turns is not None and two is not None:     # both read: either unread is a difference above, and no pricing
        priced_turns = 3 + 1.5 + 2          # letter-approval 3, cv-resumed half of 3, the saved copy one more on each
        as_turn = turns["letter-approval"] + turns["cv-resumed"] + 2
        as_check = turns["letter-approval"] + turns["cv-resumed"]
        print(f"The two approval scripts by their turns ({where}): letter-approval {turns['letter-approval']}, "
              f"cv-resumed {turns['cv-resumed']} turns a run; priced as {priced_turns:g} turns a run with the saved copy; "
              f"by their turns {as_check} (the saved copy a check on a turn they have) to {as_turn} (a new turn on each):")
        extra2 = two["two-session"] - 3      # the two-session script, priced as a three-turn script
        print(f"  and the two-session script (hook H1, {where2}): {two['two-session']} turns a run, priced as 3")
        lo = hi_ = 0.0
        qc_turns = None
        for step, model, n in (("qc-sonnet", "sonnet", 5), ("haiku-sample", "haiku", 2), ("rel-sonnet", "sonnet", 5),
                               ("rel-opus", "opus", 10)):
            a = n * (as_check - priced_turns + extra2) * TURN[model]
            b = n * (as_turn - priced_turns + extra2) * TURN[model]
            pa, pb = a / PT[model], b / PT[model]
            lo, hi_ = lo + pa, hi_ + pb
            est, h = rows[step][2], rows[step][3]
            print(f"  {step:<15} {n:>2} run(s) of each: +${a:6.2f} to +${b:6.2f}, +{pa:.2f} to +{pb:.2f} points; the step "
                  f"{est + pa:.2f} to {est + pb:.2f} against its high {h}" + (" (ABOVE IT)" if est + pb > h else " (within it)"))
            if est + pb > h:
                owner.append(f"{step} with the approval scripts priced by their turns is {est + pb:.2f}, above its high {h}")
            if step == "qc-sonnet":
                qc_turns = (est + pa, est + pb)
        if qc_turns:
            q0 = sum(rows[s][2] for s in QUICK_CHECK if s != "qc-sonnet")
            print(f"  the quick check by its scripts' turns (after the review): preflight 0.00 + qc-opus {q0:.2f} + qc-sonnet "
                  f"{qc_turns[0]:.2f} to {qc_turns[1]:.2f} = {q0 + qc_turns[0]:.2f} to {q0 + qc_turns[1]:.2f} points")
            owner.append(f"the quick check priced by its scripts' turns is {q0 + qc_turns[0]:.2f} to {q0 + qc_turns[1]:.2f} "
                         f"points (at round r060's estimates {q_est:.2f}; the same two steps spent {r060_qc:.4f} in round "
                         f"r060 and {r060b_qc:.4f} in round r060b), within its high {q_hi + PREFLIGHT_HIGH:.2f}")
        print(f"  in all +{lo:.2f} to +{hi_:.2f} points; the batch (rounds r060's and r060b's carried spend and this round's "
              f"steps at the plan's cost) with the scripts by their turns {ev_total + lo:.2f} to {ev_total + hi_:.2f} against "
              f"{BATCH_HIGH}")
        owner.append(f"the two approval scripts run {turns['letter-approval']} and {turns['cv-resumed']} turns, priced as "
                     f"3 and 1.5, and the two-session script {two['two-session']}, priced as 3"
                     f": by their turns they add {lo:.2f} to {hi_:.2f} points (no step above its high), as in rounds "
                     f"r060 and r060b; the batch with them is {ev_total + lo:.2f} to {ev_total + hi_:.2f} against {BATCH_HIGH}. The "
                     f"approved estimates and highs stand: the batch's projection reads the remaining steps at their "
                     f"approved estimates, so it errs low by up to that much")
        if ev_total + hi_ > BATCH_HIGH:
            owner.append(f"with the scripts by their turns the batch reaches {ev_total + hi_:.2f}, above {BATCH_HIGH}")
    for o in owner:
        print(f"TO THE OWNER: {o}")
    for b in bad:
        print(f"DIFF: {b}")
    print("price: " + ("the kit's block is these prices and the plan's rows" if not bad else f"{len(bad)} difference(s)")
          + (f"; {len(owner)} line(s) to the owner before the freeze" if owner else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
