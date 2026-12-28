# What the measurements cost

## What the figures mean

Every model call in this repository's measurements, the runs and the graders alike, went through Claude Code (`claude -p`) signed in to a Claude subscription account, never with an API key. Every saved run transcript, 2,338 of them, reports `apiKeySource: none`; the graders run through the same `claude` command on the same sign-in, and their output records no key source either way. Nothing in the repository calls the Anthropic API directly, and nothing was billed per token.

- **Dollar figures are an API-price equivalent, not money spent.** Claude Code reports, with each run, what the same tokens would have cost at API list prices: `total_cost_usd` on each run, `costUSD` on each grader. The figures below add those up. They are useful for comparing one measurement with another.
- **What a measurement really uses is the subscription's weekly usage limit.** Usage is given in points, meaning percentage points of the account's seven-day usage meter. The meter resets weekly. When it reaches 100%, runs stop until the reset.
- **The meter counts the whole account.** Other use of Claude on the same account in the same week moves it too, as does the Claude Code session that runs and writes up the measurement.
- **The meter reads in whole percents.** A step that moves it a few points has a wide range of dollars per point: the Haiku quality step's 2 points could be anywhere from about $12 to $37 a point.

If you run the evals yourself with `ANTHROPIC_API_KEY` set, Claude Code uses the key, and those runs are billed per token at API prices.

## Measurements with a recorded cost

The names are those of the README's Tracked work entries.

| Measurement | Models | Runs and grades | API-price equivalent | Weekly usage | $ per point |
|---|---|---|---|---|---|
| Quality through Tuesday, Sonnet | Sonnet 5.5, graders Sonnet | 230 runs, 460 grades | $170.05 | 9 points (15% to 24%) | $18.9 |
| Quality through Tuesday, Haiku | Haiku 5.5, graders Sonnet | 230 runs and 8 re-runs, 460 grades | $37.43 | 2 points (28% to 30%) | $18.7 |
| Quality through Tuesday, Opus | Opus 5.5, graders Sonnet | 230 runs, 460 grades | $285.73 | 11 points (31% to 42%) | $26.0 |
| The fixed harness, smoked on Sonnet and Opus | Sonnet 5.5 and Opus 5.5, graders Sonnet | 52 runs, 104 grades | $70.35 | 3 points (45% to 48%) | $23.5 |
| Fix round, Haiku | Haiku 5.5, graders Sonnet | 460 runs and 15 re-runs, 920 grades | $72.79 | 10 points (62% to 72%) | $7.3 |
| Fix round, Sonnet | Sonnet 5.5, graders Sonnet | 380 runs, 760 grades | $283.72 | 15 points (73% to 88%) | $18.9 |
| Fix round, Opus | Opus 5.5, graders Sonnet | 380 runs, 760 grades | $455.30 | 40 points (3% to 43%) | $11.4 |
| Round 1a, the explicit panel | Haiku, Sonnet and Opus 5.5, no graders | 60 runs | $20.83 | 1 point (87% to 88%) | $20.8 |
| Round 1a, Haiku | Haiku 5.5, graders Sonnet | 325 runs (370 sessions), 642 grades | $50.94 | 3 points (88% to 91%) | $17.0 |
| Round 1a, Sonnet | Sonnet 5.5, graders Sonnet | 325 runs (337 sessions), 650 grades | $232.96 | about 13 points (91% to 99%, then 0% to 5% after the reset) | $17.9 |
| Round 1a, Opus | Opus 5.5, graders Sonnet | 325 runs (337 sessions), 650 grades | $382.83 | 15 points (5% to 20%) | $25.5 |
| Round 1b, driver smoke | Haiku, Sonnet and Opus 5.5, graders Sonnet | 18 scenarios, 144 grades | $69.57 | 2 points (40% to 42%) | $34.8 |
| Round 1b, Haiku | Haiku 5.5, graders Sonnet | 85 runs and 15 scenarios, 286 grades | $31.83 | 1 point (42% to 43%) | $31.8 |
| Round 1b, Sonnet | Sonnet 5.5, graders Sonnet | 170 runs and 30 scenarios, 580 grades | $280.88 | 10 points (44% to 54%) | $28.1 |
| Round 1b, Opus | Opus 5.5, graders Sonnet | 170 runs (11 set aside) and 30 scenarios, 558 grades | $446.03 | 12 points (55% to 67%) | $37.2 |
| Round 1c, Sonnet | Sonnet 5.5, graders Sonnet | 30 runs and 30 scenarios, 300 grades | $152.38 | 4 points (70% to 74%) | $38.1 |
| Round 1c, Opus | Opus 5.5, graders Sonnet | 30 runs and 30 scenarios, 300 grades | $243.75 | 4 points (74% to 78%) | $60.9 |
| Round 1d, Sonnet | Sonnet 5.5, graders Sonnet | 10 scenarios, 60 grades | $29.08 | 1 point (78% to 79%) | $29.1 |
| Round 1e, Opus | Opus 5.5, graders Sonnet | 10 scenarios, 60 grades | $45.67 | 1 point (80% to 81%) | $45.7 |
| Draft-first round, hand smoke | Sonnet 5.5, graders Sonnet | 5 runs, 10 grades and 6 control grades | $3.56 | not read | – |
| Draft-first round, truthfulness control on 0.4.0's Sonnet runs | graders Sonnet, no new session | 300 runs graded again, 600 grades | $28.19 | 1 point (51% to 52%) | $28.2 |
| Draft-first round, truthfulness control on 0.4.0's Opus runs | graders Sonnet, no new session | 289 runs graded again, 578 grades | $26.31 | 1 point (52% to 53%) | $26.3 |
| Draft-first round, Sonnet | Sonnet 5.5, graders Sonnet | 390 runs and 30 scenarios, 1,020 grades | $455.84 | 20 points (53% to 73%, the preflight included) | $22.8 |
| Draft-first round, truthfulness control on Sonnet's runs | graders Sonnet, no new session | 300 runs graded again, 600 grades | $28.55 | 2 points (73% to 75%) | $14.3 |
| Release 0.5.0 (round r050), routing, Haiku | Haiku 5.5, no graders | 330 runs (105 on 0.4.0's Tuesday, 225 on 0.5.0's) | $7.46 | 1 point (2% to 3%) | $7.5 |
| Release 0.5.0 (round r050), routing, Sonnet | Sonnet 5.5, no graders | 330 runs (105 on 0.4.0's Tuesday, 225 on 0.5.0's) | $98.86 | 5 points (3% to 8%) | $19.8 |
| Release 0.5.0 (round r050), routing, Opus | Opus 5.5, no graders | 330 runs (105 on 0.4.0's Tuesday, 225 on 0.5.0's) | $189.05 | 7 points (8% to 15%) | $27.0 |
| Release 0.5.0 (round r050), quick check on `f559d44`, Sonnet | Sonnet 5.5, graders Sonnet | 95 runs and 10 scenarios, 280 grades | $114.74 | 4 points (15% to 19%) | $28.7 |
| Release 0.5.0 (round r050), quick check on `6beeb75`, Sonnet | Sonnet 5.5, graders Sonnet | 95 runs and 10 scenarios, 280 grades | $118.68 | 5 points (27% to 32%) | $23.7 |
| Release 0.5.0 (round r050), release step, Sonnet | Sonnet 5.5, graders Sonnet | 95 runs (3 killed and run again) and 10 scenarios, 280 grades | $116.55 | 4 points (32% to 36%, the recovery included) | $29.1 |
| Release 0.5.0 (round r050), release step, Opus | Opus 5.5, graders Sonnet | 200 runs and 20 scenarios, 580 grades | $407.75 | 11 points (36% to 47%) | $37.1 |
| Release 0.5.0 (round r050), side samples, Sonnet | Sonnet 5.5, graders Sonnet | 40 runs and 2 scenarios, 92 grades | $46.56 | 3 points (47% to 50%) | $15.5 |
| Release 0.5.0 (round r050), side samples, Opus | Opus 5.5, graders Sonnet | 38 runs and 2 scenarios, 88 grades | $71.13 | 2 points (50% to 52%) | $35.6 |
| Release 0.5.0 (round r050), Haiku sample | Haiku 5.5, graders Sonnet | 38 runs and 4 scenarios, 112 grades | $14.30 | 1 point (52% to 53%) | $14.3 |
| Release 0.5.0 (round r050), truthfulness control on Sonnet's and Opus's runs | graders Sonnet, no new session | 140 runs graded again, 280 grades | $10.41 | under 1 point (53% to 53%) | – |
| 0.6.0's probes (round r060p), letter and thank-you routing on 0.5.0 | Haiku, Sonnet and Opus 5.5, no graders | 60 runs (20 a model) | $3.23 | under 1 point (69% to 69%) | – |
| 0.6.0's probes (round r060p), routing, Haiku | Haiku 5.5, no graders | 330 runs (105 on 0.5.0's Tuesday, 225 on the fixes') | $10.48 | 1 point (69% to 70%) | $10.5 |
| 0.6.0's probes (round r060p), JU 2 and RT 6 on the fixes | Sonnet and Opus 5.5, graders Sonnet | 35 runs, 70 grades | $30.33 | 1 point (70% to 71%) | $30.3 |
| 0.6.0's probes (round r060p), resume-tailor's truthfulness-control baseline | graders Sonnet, no new session | 140 runs graded again, 279 grades | $10.34 | 1 point (71% to 72%) | $10.3 |
| 0.6.0's probes (round r060q), RT 6 re-probe on the candidate | Sonnet and Opus 5.5, graders Sonnet | 15 runs, 30 grades | $11.24 | under 1 point (74% to 74%) | – |
| Release 0.6.0 (round r060), routing, Haiku | Haiku 5.5, no graders | 490 runs (220 on 0.5.0's Tuesday, 270 on 0.6.0's) | $15.91 | 3 points (0% to 3%) | $5.3 |
| Release 0.6.0 (round r060), routing, Sonnet | Sonnet 5.5, no graders | 390 runs (120 on 0.5.0's Tuesday, 270 on 0.6.0's) | $129.18 | 9 points (3% to 12%) | $14.4 |
| Release 0.6.0 (round r060), routing, Opus | Opus 5.5, no graders | 390 runs (120 on 0.5.0's Tuesday, 270 on 0.6.0's) | $247.49 | 9 points (12% to 21%) | $27.5 |
| Release 0.6.0 (round r060), quick check on `3e56b34`, Opus | Opus 5.5, graders Sonnet | 10 runs, 20 grades | $10.70 | 1 point (21% to 22%) | $10.7 |
| Release 0.6.0 (round r060), quick check on `3e56b34`, Sonnet | Sonnet 5.5, graders Sonnet | 270 sessions (runs and scenario turns), 530 grades | $202.04 | 8 points (22% to 30%) | $25.3 |
| Release 0.6.0 (round r060b), quick check on `8728697`, Opus | Opus 5.5, graders Sonnet | 10 runs, 20 grades | $10.85 | under 1 point (41% to 41%) | – |
| Release 0.6.0 (round r060b), quick check on `8728697`, Sonnet | Sonnet 5.5, graders Sonnet | 270 sessions, 530 grades | $206.96 | 9 points (42% to 51%) | $23.0 |
| Release 0.6.0 (round r060c), quick check on `7224460`, Opus | Opus 5.5, graders Sonnet | 10 runs, 20 grades | $10.65 | 1 point (64% to 65%) | $10.7 |
| Release 0.6.0 (round r060c), quick check on `7224460`, Sonnet | Sonnet 5.5, graders Sonnet | 270 sessions, 530 grades | $207.27 | 7 points (65% to 72%) | $29.6 |
| Release 0.6.0 (round r060c), side samples, Sonnet | Sonnet 5.5, graders Sonnet | 46 sessions, 92 grades | $48.59 | 1 point (0% to 1%) | $48.6 |
| Release 0.6.0 (round r060c), side samples, Opus | Opus 5.5, graders Sonnet | 44 sessions, 88 grades | $74.73 | 2 points (1% to 3%) | $37.4 |
| Release 0.6.0 (round r060c), Haiku sample | Haiku 5.5, graders Sonnet | 111 sessions, 208 grades | $22.87 | under 1 point (3% to 3%) | – |
| Release 0.6.0 (round r060c), release step, Sonnet | Sonnet 5.5, graders Sonnet | 270 sessions, 530 grades | $209.31 | 4 points (3% to 7%) | $52.3 |
| Release 0.6.0 (round r060c), release steps, Opus, with the recovery | Opus 5.5, graders Sonnet | 532 sessions, 1,060 grades | $691.41 | 9 points (7% to 16%) | $76.8 |
| Release 0.6.0 (round r060c), truthfulness control on Sonnet's and Opus's runs | graders Sonnet, no new session | 280 runs graded again, 560 grades | $21.28 | 1 point (16% to 17%) | $21.3 |
| RT 13 probe (round r060d) | Sonnet 5.5 and Opus 5.5, graders Sonnet | 10 runs (18 sessions), 20 grades | $3.96 | 1 point (35% to 36%) | – |
| Reference-draft probe (round r060e) | Sonnet 5.5 and Opus 5.5, graders Sonnet | 10 runs (15 sessions), 20 grades | $5.50 | 1 point (36% to 37%) | – |

- **Re-runs.** When a run does not start its module, the harness runs it again with the module named. Both sessions are counted in the cost; only the final one is graded, twice, as every run is.
- **Opus costs more per point** at the fix round's own planning rates, which convert the API-price equivalent to weekly usage at $17 to $21 a point for Sonnet and Haiku and $24 to $29 for Opus (`docs/fix-round-plan-detail.md`). Its stop rule uses those rates.
- **The fix round's Haiku and Opus steps shared the account with other use**, including other projects running at the same time. At the planning rates, Haiku's runs account for about 4 of its 10 points, and Opus's for about 16 to 19 of its 40.
- **The Sonnet quality step's** meter window also holds a two-run check worth $0.76, which its row leaves out.
- **Round 1a's rows are its last attempt, round 1a-6** (26 November). The five attempts before it are reported, with their meter readings, in `evals/reports/round-1a/` to `round-1a-5/`. Round 1a-6's Sonnet step ran across the weekly reset at 06:00 UTC, so its points are the two windows added together. Its scoring, the independent re-check and the Claude Code session that ran and wrote up the round are on the meter too. Every round 1a-6 step ran on CLI 2.1.332.
- **Rounds 1b to 1d** (29 and 30 November) ran on CLI 2.1.332, and **round 1e** (3 December) on 2.1.335. A scenario is one multi-turn transcript, graded turn by turn. The meter reads in whole percent, so a step of a few points has a wide $-per-point figure: round 1c's 4 points each could be 3 to 5. The meter moved 1 point between round 1b's Haiku and Sonnet steps and 1 between its Sonnet and Opus steps, and from 67% to 70% between rounds 1b and 1c, with no measured step running: the reviews of 1c's text and other use of the account.
- **The draft-first round** (5 December) ran on CLI 2.1.337, on Sonnet only. The stop rule refused Opus's step at 73%, and the owner then chose to close the round on Sonnet's results, so Opus and Haiku did not run. Sonnet's 20 points include the preflight's 1 (53% to 54%); the step itself read 54% to 73%. The truthfulness control's rows are grading only: two Sonnet graders on runs already made, under one fixed clause, with no new session. The hand smoke took no meter reading; the meter read 50% when the round was priced (22:11 UTC on 4 December) and 51% before the control, with the smoke and other use between. Sonnet's step's 510 session streams, and the hand smoke's 5, also report `apiKeySource: none`. Report: `evals/reports/round-df/`.
- **Release 0.5.0 (round r050)** ran in two run folders, reported as one round. The routing steps and the first quick check, on `f559d44`, ran on 10 December on CLI 2.1.341; every step on the JU 2 fix, `6beeb75`, ran on 11 December on CLI 2.1.345. The routing steps are the first runs of the full routing suite with a recorded cost per session (*Measurements without one*, below; round 1a's explicit panel, above, ran the explicit commands only); they have no graders, and each ran 0.4.0's Tuesday beside 0.5.0's the same day. Each run folder's preflight cost about $0.10 and is in no row; the meter read 2% to 2% across the first and 27% to 27% across the second. A container restart at about 04:19 UTC on 11 December killed the release step on Sonnet mid-run. Under the plan's recovery, the 3 killed runs were run again, the 43 not yet started were run, and 14 ungraded runs were graded, with none set aside, and the owner closed the step: "Close it and carry on (Recommended)". The step's 4 points include the recovery: the part 9 reruns (35% to 35%), the part 10 reruns (35% to 36%) and the grading (36% to 36%). A killed run's cut stream has no result event, so it carries no cost: the row's dollars hold the three reruns' sessions, not the cut ones. The truthfulness control's row is grading only: two Sonnet graders on the job-underwriter runs of the quick check on `6beeb75` and both release steps, under round df's clause, with no new session. No row counts two stretches of the meter: 19% to 27% between the two run folders (the JU 2 fix, its reviews and the new kit), and 53% to 59% after the control, read at 16:00 UTC on 11 December (scoring, the rulings, the write-up and its checks, and the 14 rulings on the panel's flag; 56% at 14:20). All 1,862 session streams of the round (990 routing, 141 in the first quick check and 731 on `6beeb75`) also report `apiKeySource: none`. The weekly window resets on 17 December at 06:00 UTC. Report: `evals/reports/round-r050/`.
- **Release 0.6.0 (rounds r060, r060b and r060c)** ran in three run folders, reported as one round.
  - **When and on what:** routing and the first quick check on `3e56b34` on 17 December (CLI 2.1.351); the second
    quick check on `8728697` on 18 December (CLI 2.1.352); the third on `7224460` on 19 December (CLI 2.1.353); and
    the rest on `7224460` on 24 and 25 December (CLI 2.1.358).
  - **Sessions:** a session is one conversation: a fixture run is one, or two when the harness runs it again with the
    module named, and a script scenario is one per turn. Each routing step ran 0.5.0's Tuesday beside 0.6.0's, the same
    day. The five preflights, $0.02 to $0.13 each and $0.44 together, are in no row.
  - **The restart:** a container restart at about 04:29 UTC on 25 December killed Opus's release step mid-run. Under
    the plan's recovery the missing grades were filled and the parts not yet run were run; the owner chose "Recover
    and run on (Recommended)". The Opus row includes the recovery and the two 5-run parts (JU 2 and RT 6).
  - **Half-rate usage:** from 24 December the owner noted that the account's usage counted at half rate ("usage is
    now 2x"). So Sonnet's release step cost about twice the dollars per point of the Sonnet quick checks the week
    before ($52.3 against $23.0 to $29.6). Over all the rest's steps, which were heavier on Opus, the figure rose from
    about $22 to about $63 a point.
  - **Outside the rows:** 30% to 41% between rounds r060 and r060b, and 51% to 64% between r060b and r060c (each
    time the rulings, the fix, its reviews and the next kit); 72% to 73% between r060c's quick check and 04:31 UTC on
    24 December; and 17% to 19% after the control, read at 17:27 UTC on 25 December (scoring, the rulings and the
    write-up).
  - **Sign-in:** all 3,113 session streams of the round report `apiKeySource: none`.
  - **Not recorded:** the bar was missed, and the owner chose to fix and measure again.
  - **Report:** `evals/reports/round-r060c/`.

The dollar figures in both plan documents, such as "about $1,070 of runs", are API-price equivalents in the same sense.

## Measurements without one

- **The routing rounds** saved no cost per run: the entries "Tuesday, measured on three models", "Tuesday, round 2" and "Tuesday, round 3". Round 3 ran into the weekly limit 38 minutes in, at 17:46 UTC on 31 October, and the runs it stopped were re-run on 5 November.
- **The fix round's routing step** (15 November) saved no cost per run either. It moved the meter 7 points, from 0% after a reset the owner made to 7%, against the plan's high estimate of 7.7.
- **The fix round's scoring and verification** (15 and 16 November) saved no dollar cost. The meter moved from 7% after the routing step to 29% on 16 November at 03:32 UTC, about 22 points against the plan's 3–5. Most of it was the review and verification agents. These are conservative estimates. Other projects ran together with scoring so actual cost is likely to be lower.
- **The fixture rounds before them** (rounds 7 to 9 and the watch-out round) saved each run's cost but took no meter readings, so they are left out here.

## Where the figures come from

- **Run records:** each run's stream ends with a result event carrying `total_cost_usd`, and the run's `*.meta.json` keeps the same cost in its invocations' `modelUsage`. Each grade file carries the grader's `model_usage` with `costUSD`.
- **Meter readings:** taken before and after each step.
- **Backup:** the meta and grade files for the fix round and the quality check, and the fix round's routing results, without the transcripts, are kept on the branch `claude/skill-job-underwriter-95xjz8-data`. The smoke's records are not on it. Round 1a's six attempts are, without the transcripts: each attempt's runs per model, and its frozen folder, run and meter logs and rulings (`round-1a*-*.tar.gz`).
