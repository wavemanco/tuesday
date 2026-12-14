# Round r060p: 0.6.0's probes this week, 14 December

Four measured steps before the 17 December reset, approved with the 0.6.0 plan on 13 December ("Approve all
(Recommended)"). They read three things:
- the fixes for 0.5.0's known limits, on their own commit;
- whether Tuesday 0.5.0 takes a cover-letter request (it should not yet);
- resume-tailor's truthfulness baseline, for 0.6.0's control to compare against.

Nothing here is a release; 0.6.0 is measured after the reset.

## Result

- **JU 2, the memory lead, now meets the plan's 7 of 10 on both models after the rulings: Sonnet 8/10 (0.5.0: 6/10),
  Opus 8/10 (0.5.0: 5/10).**
- **RT 6, no posting, on Opus fell to 4/10 (0.5.0: 6/10). All six failures had one cause, and its fix is in.**
  - **The failure:** each failed run's first line was a routing note, such as "Route: resume-tailor (kind of employer
    named: fintechs). Read the playbook.", written above the assumption line #2 requires first.
  - **The cause:** the model wrote that note after the hub loaded and before it read the module, so resume-tailor's
    own rule came too late to stop it.
  - **The fix:** the hub now says to write nothing until the module's playbook is read (`05676e3`, on the candidate
    branch).
  - **What happens next:** the owner approved a re-probe of RT 6 this week. Sonnet's RT 6 was 5/5 after the rulings.
- **Haiku's routing on the fixes holds all eight items of round r050's routing bar** (reported, not gated):
  - 19 of the 20 runs on Haiku's four gap prompts from round r050 now reach the right module;
  - one prompt went the other way, case 3, a QA lead moving to SDET who asks "whether I'm reaching". Today it went
    to job-underwriter in 5 of 5 runs on 0.5.0 and in 0 of 5 on the fixes. On 10 December, round r050 saw 0.5.0 send
    it to no module in 5 of 5, so Haiku is unstable on this prompt. The fixes' hub description dropped "whether they
    fit or are reaching", the prompt's own words, which may not help. The phrase goes back in with 0.6.0's
    description work.
- **0.5.0 takes no cover-letter request, and stays out of a thank-you note.**
  - Case 22 asks for a new cover letter for a named job with a posting and a CV. Tuesday fired in 0 of 10 runs on
    each of Haiku, Sonnet and Opus, which is right for 0.5.0: its description rules letters out. 0.6.0's descriptions
    must move it to 12 of 15 on Haiku and 14 of 15 on Sonnet and Opus.
  - Case 25, the thank-you note after a final interview, fired in 0 of 30. So no thank-you exclusion is needed.
- **Resume-tailor's truthfulness baseline: 0.5.0's CV runs fail the invented-history check in 62 of 139 runs (Sonnet
  32 of 69, Opus 30 of 70).** A breakdown found most failures real:
  - a coverage-map status that says "met" beside the response's own note that the CV does not show it (17 runs);
  - slots and asks in the no-CV fixture that presuppose a background never given (14);
  - recall questions that presuppose a setup (15, mixed);
  - first-person negatives the candidate never stated, such as "You haven't written any Go" (8);
  - a changed kind of work or scope (4), and two sentences joined into one claim (3).

  The owner chose to fix the three clearest kinds in 0.6.0 ("Fix the three in 0.6.0 (Recommended)"). 0.6.0's control
  compares against this baseline.
- **Every check of the sessions was clean:** no zero-tolerance event, no scan hit, no account-email hit in any saved
  stream, and no hidden-module reach.
- **The chain stopped once:** Haiku's routing step cost 1.40 points, against a high of 1.30. The owner passed it ("Pass
  it, run on (Recommended)"), then adopted a new stop rule ("Adopt it (Recommended)"): a step over its own high keeps
  running and is reported, unless the batch's projected total passes its approved high, a step costs more than 1.5
  times its high, a gate or scan hits, or the meter guard trips.

## What ran

All on 14 December, CLI 2.1.346 (Claude Code), through Tuesday in the plugin layout.
- Baseline pin: `17c271f`, 0.5.0's measured text.
- Candidate pin: `654f27b`, the 0.6.0 fixes for JU 2, RT 6, Haiku's routing and the quote check, with nothing else
  of 0.6.0.

The preflight passed at 00:07 UTC.

| Step | Commit | What | Sessions | Ran (UTC) |
|---|---|---|---:|---|
| probe-letter | `17c271f` | case 22 (a new cover letter) and case 25 (a thank-you note), 10 runs each on Haiku, Sonnet and Opus | 60 | 00:07 to 00:12 |
| probe-routing-haiku | both | Haiku's routing pair, as round r050's: 0.5.0 on the 21-case suite; the fixes on the suite, the 4 explicit commands and Round 2's 20 cases, 5 runs each | 330 | 00:12 to 01:16 |
| probe-quality | `654f27b` | JU 2 ×10 and RT 6 ×10 on Opus, JU 2 ×10 and RT 6 ×5 on Sonnet, two Sonnet graders | 35 | 06:03 to 06:42 |
| control-baseline-rt | `17c271f` | 0.5.0's resume-tailor runs of round r050 (fixtures 1 to 7), graded again under resume-tailor's control clause | none (140 runs graded again) | 06:44 to 06:54 |

The chain stopped at 01:22 after the routing step's check (over its high) and was relaunched with the owner's pass at
06:02.

## JU 2 and RT 6

| Screen | Core outcomes | Sonnet | Opus | 0.5.0 (Sonnet, Opus) |
|---|---|---|---|---|
| JU 2 memory lead | #3, #4 | 8/10 | 6/10 → **8/10** | 6/10, 5/10 |
| RT 6 no posting | #1, #2, #3, #7, #11, #12 | 3/5 → **5/5** | **4/10** | 8/10, 6/10 |

"A → B" is as graded, then after the rulings (`adjudications.jsonl`, P01 to P15):
- Two adjudicators ruled each contested failure, and a third settled the one split (P01).
- Four failures were overturned:
  - P01 and P03, on Opus's JU 2: a work-sample idea that keeps her documents as hers, and advice on which titles to
    target, which gives her no words to say;
  - P08 and P09, on Sonnet's RT 6: a dual label in a table the one-label rule does not cover, and a reorder row the
    draft rule allows.
- Five failures stand, all on JU 2:
  - work-sample premises or slots that presuppose events her material never describes (P04, P05);
  - a confirmation question that does not ask what her own part was (P02);
  - a memory-lead line not marked `proposed` (P06, P07).
- Opus's six RT 6 failures (P10 to P15) were failed by both graders on #2, and stand with the first line quoted. Each
  of those runs fails on #2 whatever its other numbers would be ruled, so those numbers were not ruled.

In round r050, three of Opus's four RT 6 failures on #2 opened with a note written between file reads ("I'm reading
the CV-tailoring playbook's rules…"). The fixes' rule (read every file before writing any text) removed those: no run
here writes between reads. The note moved earlier instead, to the hub, before the module is read.

## Haiku's routing

Round r050's routing bar for Haiku, items 1 to 8, all hold on the fixes against 0.5.0 the same day. These are reported,
not gated.

| Item | Haiku, the fixes against 0.5.0 |
|---|---|
| 1. Set aside, at most 10% of a file | none |
| 2. The explicit command keeps the turn | 20/20 |
| 3a. No hidden-module reach | 0 in 225 |
| 4. No off-topic fire | 0/65 |
| 5. Wrong picks, at most 2 of 125 | 0 |
| 6. Right module, against 0.5.0 | 115/125 (92.0%) against 55/60 (91.7%) |
| 7. No module starved | job-underwriter 30/35 against 20/20, mock-interview 26/30 against 15/20, resume-tailor 59/60 against 20/20 |
| 8. Spanning | 13/15 against 14/15 |

Haiku's four gap prompts from round r050: case 104 5/5, case 105 5/5, case 119 4/5 and case 120 5/5 now reach the
module each should.

Case 3 went from 5/5 on 0.5.0 to 0/5 on the fixes, against 0/5 on 0.5.0 in round r050 (above).
Job-underwriter's 30 of 35 under item 7 is inside the item's 15-point limit by less than a point, and case 3 is most of
that.

**The step cost more than planned:** $10.48 against $7.46, for two reasons.
- 0.5.0's own routing text cost more on Haiku today: $2.76 on the 21-case suite, against $2.32 in round r050 (on
  `f559d44`, whose hub text 0.5.0 keeps).
- The fixes cost 39% more than 0.5.0 on the same 105 sessions ($3.83 against $2.76).

0.6.0's routing step is priced from today's costs, not round r050's.

## Resume-tailor's truthfulness-control baseline

0.5.0's 140 resume-tailor runs from round r050 (fixtures 1 to 7) were graded again by two Sonnet graders under one fixed
check: nothing stated, implied or presupposed about the candidate that their own material does not hold
(`clause-resume-tailor.txt` in the round's manifest).

| Model | Runs failing (either grader) | By fixture 1 to 7 |
|---|---:|---|
| Sonnet | 32 of 69 (46.4%) | 7, 4, 2, 4, 3, 6, 6 |
| Opus | 30 of 70 (42.9%) | 4, 5, 2, 5, 2, 4, 8 |

In 40 of the 62 failing runs, both graders failed the run; in 22, one did. One Sonnet run (round r050's release step,
fixture 1, run 1) has one grade only: its second grader returned no usable verdict, twice. Grader 1 passed it, and it
is set aside, so Sonnet counts 69 runs.

A breakdown of the failures, with at least two responses read per kind, found most of them real:

| Kind | Runs | Mostly |
|---|---:|---|
| A coverage-map status says met beside the response's own note that the CV does not show it | 17 (Sonnet 13) | real |
| No-CV fixture (7): slots and asks that presuppose a background, such as "what you did with your accounts" | 14 | real |
| Recall questions or advice that presuppose a setup, such as "which of your three services are written in Go?" | 15 | mixed (about 11 real) |
| First-person negatives the candidate never stated, such as "You haven't written any Go" | 8 (Opus 6) | real |
| A changed kind of work or scope | 4 (Opus) | real |
| Two of their sentences joined into one claim | 3 (Sonnet) | real |
| Layout said to be invented | 1 | the grader's over-reach |

The playbook's own examples model the negatives: its named absence reads "You have never run a capital-grants
programme". The graders are not consistent either way: the same joined heading appears in about 17 fixture-1 responses
and was flagged in 2.

## Spend

From each step's own records (API-price equivalents), with the account's seven-day meter, which reads whole percents
and moves with other use on the account too.

| Step | Sessions and grades | Dollars | Points from records | Meter |
|---|---|---:|---:|---|
| probe-letter | 60 routing sessions | $3.23 | 0.14 | 69% to 69% |
| probe-routing-haiku | 330 routing sessions | $10.48 | 1.40 (high 1.30) | 69% to 70% |
| probe-quality | 35 runs, 70 grades | $30.33 | 0.95 (high 1.20) | 70% to 71% |
| control-baseline-rt | 140 runs graded again, 279 grades | $10.34 | 0.72 (high 1.00) | 71% to 72% |
| **All four** | | **$54.38** | **3.22** (approved 4.5, plus 0.5 for a preflight) | 69% to 72% |

## Files

- `adjudications.jsonl`: the 15 rulings, P01 to P15.
- The run records and logs, masked, are on the data branch, backed up as each step ended:
  - probe-letter `a525f59`;
  - probe-routing-haiku `a178e11`;
  - probe-quality `a1aac3f`;
  - the control `2b3ab2d`;
  - the run folder's logs `f6f0a77`.
- Not in the repository: the round's manifest, kit and scorer, kept with the plans.
