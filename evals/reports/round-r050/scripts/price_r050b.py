#!/usr/bin/env python3
"""price_r050b.py [--rates unshared|literal]: release 0.5.0's steps in round r050b, their runs, estimates, highs and
the stop rule's thresholds, from the spec's price basis (ldf/r050/spec.md, "Price and highs") as the owner approved it
on 5 December ("Approve ~41 points", the highs about 60; manifest section 9, choices 1 and 16). Round r050b restarts the
measurement from the quick check on the JU 2 fix (the owner's 10 December choice): round r050's three routing steps are
not run again (their sealed results stand), so they have no row here, and every other step is priced exactly as
round r050's price_r050.py priced it. The default is the approved reading; 'literal' is kept only to show what was not
taken. Offline; reads screens-r050.json.

  - per run through Tuesday, graders included, round df's actuals (ldf/score/out/cost-df.txt): job-underwriter $0.65,
    mock-interview $1.11, resume-tailor $0.46, a script $4.56; Opus 1.6 times Sonnet's dollars;
  - Haiku from round 1b's row (evals/spend.md: 85 mock-interview runs and 15 scenarios, $31.83): $0.242 a fixture run
    (its records: sessions $8.80, graders $11.78) and $0.75 a scenario ((6.34 + 4.91) / 15); job-underwriter and
    resume-tailor at mock-interview's figure, as round df priced resume-tailor;
  - the control (graders only): round df's measured cost of a job-underwriter control regrade through Tuesday, both
    graders, $0.076 a run (df-control/candidate/sonnet/*/part-8, JU 1, 2, 3, 8, 9, 10);
  - points at the dearest past $-per-point rate for the model in evals/spend.md (the rate giving the most points, as
    round df's manifest read "dearest"): 'unshared' (choice 1, approved) leaves out the two rows spend.md says shared
    the account with other use (the fix round's Opus $11.4 and Haiku $7.3) and takes each model's dearest remaining
    row: Sonnet $17.9 (round 1a), Opus $25.5 (round 1a), Haiku $17.0 (round 1a); 'literal' takes every row (Opus $11.4,
    Haiku $7.3; not taken); graders-only (the control) $14.3 (round df's control on Sonnet's runs) in both;
  - high = estimate x 1.25, rounded up to a tenth (round df's price_df.py); threshold = min(80, 90 - high); preflight
    0.50, bought once a UTC day (or on a new CLI): the last line gives the highs with one preflight on each UTC day
    from 10 to 17 December, eight, the days before the 17 December 06:00 UTC reset (the 17th up to 06:00); a CLI
    change buys one more.
"""
import argparse
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
PER = {"job-underwriter": 0.65, "mock-interview": 1.11, "resume-tailor": 0.46, "script": 4.56}
HAIKU = {"fixture": 0.242, "script": 0.75}
OPUS_X = 1.6
CONTROL_PER_RUN = 0.076
PREFLIGHT_HIGH = 0.5
PREFLIGHT_DAYS = 8   # one preflight on each UTC day from 10 to 17 December (the 17th before its 06:00 UTC reset)
RATES = {"unshared": {"sonnet": 17.9, "opus": 25.5, "haiku": 17.0, "graders": 14.3},   # choice 1, approved
         "literal": {"sonnet": 17.9, "opus": 11.4, "haiku": 7.3, "graders": 14.3}}      # not taken


def high(points):
    return math.ceil(round(points * 1.25 * 10, 9)) / 10


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rates", choices=sorted(RATES), default="unshared", help="default: the approved reading (choice 1)")
    ap.add_argument("--config", default=str(HERE / "screens-r050.json"))
    a = ap.parse_args()
    cfg = json.loads(Path(a.config).read_text())
    rate = RATES[a.rates]
    rows = [("preflight", "-", 0, 0.0, 0.0, PREFLIGHT_HIGH)]
    for step, st in cfg["steps"].items():
        if not isinstance(st, dict):
            continue
        usd = 0.0
        held = {}
        for part, ids in cfg["sets"][st["set"]].items():
            held[part] = set(ids) if part == "part-7" else set()
            if part != "part-7":
                for bit in str(ids).split(","):
                    a_, _, b_ = bit.partition("-")
                    held[part] |= set(range(int(a_), int(b_ or a_) + 1))
        for part, ids in (st.get("add") or {}).items():
            held[part] |= {int(x) for x in str(ids).split(",")}
        for part, ids in (st.get("drop") or {}).items():
            held[part] -= {int(x) for x in str(ids).split(",")}
        runs = 0
        for part, ids in held.items():
            mod = cfg["parts"][part]["module"]
            if part == "part-7":
                n = len(ids) * st["runs"]
                each = HAIKU["script"] if st["model"] == "haiku" else PER["script"]
            else:
                n = sum(len(cfg["modes"].get(mod, {}).get(str(i)) or [None]) for i in ids) * st["runs"]
                each = HAIKU["fixture"] if st["model"] == "haiku" else PER[mod]
            runs += n
            usd += n * each
        if st["model"] == "opus":
            usd *= OPUS_X
        pts = usd / rate[st["model"]]
        rows.append((step, st["model"], runs, usd, pts, high(pts)))
    ctl_runs = 70 + 70
    usd = ctl_runs * CONTROL_PER_RUN
    rows.append(("control", "graders", ctl_runs, usd, usd / rate["graders"], high(usd / rate["graders"])))
    print(f"rates ({a.rates}): {rate}; round r050b: no routing step (round r050's sealed routing results stand)")
    print(f"{'step':<14} {'model':<8} {'runs':>5} {'$':>8} {'points':>7} {'high':>6} {'threshold':>9}")
    tot = [0, 0.0, 0.0, 0.0]
    for step, m, runs, usd, pts, hi in rows:
        thr = min(80.0, 90.0 - hi)
        print(f"{step:<14} {m:<8} {runs:>5} {('%.2f' % usd) if usd is not None else '-':>8} {pts:>7.2f} {hi:>6.2f} {thr:>8.2f}%")
        tot[0] += runs
        tot[1] += usd or 0
        tot[2] += pts
        tot[3] += hi
    print(f"{'all':<14} {'':<8} {tot[0]:>5} {tot[1]:>8.2f} {tot[2]:>7.2f} {tot[3]:>6.2f}  (one preflight; "
          f"{tot[3] + PREFLIGHT_HIGH:.2f} with a second; {tot[3] + (PREFLIGHT_DAYS - 1) * PREFLIGHT_HIGH:.2f} with one on "
          f"each UTC day from 10 to 17 December)")


if __name__ == "__main__":
    main()
