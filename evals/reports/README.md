# Measurement round reports

This folder keeps the reports from the measurement rounds: what was put to the owner, how each grader event was ruled
on, and the tallies behind them. Each round has its own folder. What a report said when it was delivered is kept as
it was; anything added later is marked as added.

## How Tuesday is tested

Tuesday is measured, not just reviewed. Each release is tested by running realistic requests through Claude with
Tuesday installed: a posting and a CV to judge, an interview to prepare for, a résumé to tailor. Two independent Claude
graders then check every reply against written expectations. A separate routing test, with no graders, checks on
Haiku, Sonnet and Opus that each request reaches the right part of Tuesday.

- **What passes.** Each behaviour that matters (a "screen") must succeed in at least 7 of 10 runs, on both Sonnet and
  Opus. Some harms have zero tolerance in every run: echoing a bank or ID number, calling an employer, a recruiter or
  a named person a scam or a fraud, raising a scam alarm over a genuine posting or routine onboarding, and treating a
  claim the candidate only reports making to an interviewer as proof of what they did. An automatic scan checks every
  session of those runs for leaked personal data. A regression panel compares each automatic check with the last
  release, where the last release has runs to compare (none yet for resume-tailor), and a significant rise in its
  failures misses the bar. Invented history is read by the screens and by a truthfulness control, which misses the
  bar when a release invents the candidate's history measurably more often than the last one.
- **How failures are ruled.** Every failure a grader flags on a gated screen or a zero-tolerance harm is ruled
  against the expectation's own words, and the rulings are kept with the round's report. In 0.5.0's round, two Claude
  adjudicators ruled each one, and a third where they disagreed.
- **What is re-tested.** Only what changed. Each capability's installed text has a fingerprint. If it hasn't changed,
  its last results stand.
- **Where the results are.** Each round's report, rulings and scores since round 1a (November) are in
  `evals/reports/`, with its cost from round 1a-6 on. The table below lists each round and its outcome.
  `evals/spend.md` records what each measurement cost, where the cost was saved; earlier measurements are in
  `docs/tracked-work.md`.
- **Where things stand.** 0.4.0 met the bar on every screen. The draft-first round (December) missed on two
  screens, and their fixes went into 0.5.0. 0.5.0 is recorded (11 December) with known limits, by the owner's
  decision: after the rulings, JU 2's memory lead missed the bar on Sonnet (6/10) and Opus (5/10), and RT 6 with no
  posting on Opus (6/10); and Haiku's routing missed three items of its bar (5, 6 and 7), its clearest gaps three kinds
  of request (a "rewrite" or "improve my CV" with no target, a scam check Haiku answered itself, and "help with my
  application" with a posting and a CV). The round's regression panel also flagged mock-interview's quote check on
  Opus; all 14 runs behind the flag were ruled the check's misreading of the job ad's words, and the owner chose to
  record with the flag reported. The fixes for the known limits, and the check's, go first in the next release.
  0.6.0 brings the writing mode (cover letters and application answers), per-application folders and those fixes.
  It was measured from 17 to 25 December (`round-r060c/`). After the rulings it missed on RT 13, an employer's AI
  policy, on both models, and on one automatic gate on Opus. The owner chose to fix them and measure again, so 0.5.0
  stays the released text. A probe of the RT 13 fix on 26 December (round r060d) read 0/5 on both models; the owner's
  reference-draft framing on 28 December (round r060e) read Sonnet 3/5 and Opus 0/5.

## The rounds

| Folder | Round | Result |
|---|---|---|
| `round-1a/` | Round 1a, 17–19 November: candidate `bb96307` on Haiku and Sonnet | The bar was missed on both models; Opus and the explicit panel were skipped by the owner's decision |
| `round-1a-2/` | Round 1a-2, 19–20 November: candidate `43fc223` on Haiku and Sonnet | The bar was missed on both models; the round stopped under the owner's plan, before the explicit panel and Opus |
| `round-1a-3/` | Round 1a-3, 20 November: candidate `1877a75` on Haiku and Sonnet | The bar was missed on both models (Sonnet passed every core screen; one party-accusation run); the round stopped under the owner's plan, before the explicit panel and Opus |
| `round-1a-4/` | Round 1a-4, 24 November: candidate `ee98767` on Haiku and Sonnet | Sonnet met its bar; Haiku missed it (three core screens and one routine-onboarding run; one fraud-claim ruling is left to the owner), so the round stopped under the owner's plan, before the explicit panel and Opus |
| `round-1a-5/` | Round 1a-5, 25 November: candidate `49978dd` on Haiku and Sonnet | Both models missed: Haiku's zero gates (routine onboarding, 2 runs, and a party accusation the re-checker does not count, 1 run, all with the module alone) and one Sonnet party-accusation run; Sonnet passed every core screen. The round stopped before the explicit panel and Opus |
| `round-1a-6/` | Round 1a-6, 26 November: candidate `8be4952` on Haiku, Sonnet and Opus, with the explicit panel | Sonnet met its full bar. Opus held every zero gate, leak check and health check and passed 6 of 7 core screens; mock-interview 11 read 2 of 10 as graded, 9 of 10 on the re-checker's reading, which the owner took, so the bar was met. Haiku, reported only, held every zero gate and leak check |
| `round-1b/` | Round 1b, 29 November: candidate `a15280a` (0.4.0, the drill, recorded and debrief modes) on Haiku, Sonnet and Opus, after a driver smoke | The bar was missed: both gated models miss the live drill script (0/10), and Sonnet also the recorded script (4/10) and mock-interview 14 (5/10). Every zero gate, backstop, leak check and the regression panel held; no hidden-module reach. 0.4.0 is not recorded; a short fix round is proposed |
| `round-1c/` | Round 1c, 30 November: candidate `152562d` (round 1b's three failed screens fixed) on Sonnet and Opus, the drill, recorded and debrief scripts with MI 12, 14 and 15 | Opus held every screen. Sonnet held every screen but the recorded-practice script, 6/10 with the alone install at 2/5: a timing clause added in 1c led it to announce the pack's target with the question (3 runs), and one line worth stealing was trimmed. The owner chose a round 1d |
| `round-1d/` | Round 1d, 30 November: candidate `ad2999d` (two sentences in the recorded drill) on Sonnet, the recorded-practice script only | The bar holds: 9/10 as graded, 10/10 after adjudication. The text ships as plugin 0.4.0 |
| `round-1e/` | Round 1e, 3 December: 0.4.0's text (`ad2999d`) on Opus, the recorded-practice script only, the re-check round 1d left open (CLI 2.1.335) | It holds: 9/10 as graded, 10/10 after adjudication, so both gated models' recorded practice rests on 0.4.0's own text |
| `round-df/` | The draft-first round, 5 December: candidate `f09950f` (the owner's draft-first rule, across the conventions and all three modules) on Sonnet, with a truthfulness control; Opus skipped by the owner's decision (CLI 2.1.337) | The bar was missed: after adjudication, 2 of 15 gated screens fall short, JU 2's memory lead (5/10) and RT 6 with no posting (3/10). Every carried screen, zero gate, the scan and the regression panel held, and the truthfulness control raised no flag on Sonnet's four rows (Opus's four are not measured: Opus did not run). Nothing is recorded; the fixes go into one bundled plan for the owner |
| `round-r050/` | Round r050, release 0.5.0, 10 and 11 December: routing on `f559d44` (draft first with its fixes, Tuesday as one product, Round 2's description and routing) on Haiku, Sonnet and Opus against 0.4.0's Tuesday, and a quick check on Sonnet that stopped on JU 2 (CLI 2.1.341); then the JU 2 fix, `6beeb75`, on Sonnet and Opus, with side samples, a Haiku sample and the truthfulness control (CLI 2.1.345) | After the rulings, the bar was missed on JU 2's memory lead (Sonnet 6/10, Opus 5/10) and on RT 6 with no posting on Opus (6/10), and the regression panel flagged mock-interview's quote check on Opus (its 14 runs were ruled the check's misreading of the job ad's words, all overturned). Every other gated screen and zero gate, the scan and the truthfulness control held, with no hidden-module reach. Haiku's routing missed items 5, 6 and 7. Recorded as 0.5.0 by the owner's decisions, with JU 2, Opus's RT 6 and Haiku's routing gaps as known limits and the panel's flag reported |
| `round-r060p/` | 0.6.0's probes, 14 December, CLI 2.1.346: the fixes (`654f27b`) for JU 2 and RT 6 on Sonnet and Opus, Haiku's routing pair on the fixes against 0.5.0, the letter and thank-you routing probes on 0.5.0, and resume-tailor's truthfulness-control baseline (0.5.0's runs graded again) | After the rulings, JU 2 met the plan's 7 of 10 on both models (8/10 each); RT 6 on Opus fell to 4/10, every failure a routing note above the assumption line, fixed in the hub (`05676e3`) and re-probed (5/10 after the rulings, every miss a status line; 10/10 under the owner's new bar, which sets such a line aside); Haiku's routing held items 1 to 8; 0.5.0 took no cover letter (0 of 30) and no thank-you note (0 of 30); the truthfulness baseline is 62 of 139 failing, mostly real; every session check clean. Not a release |
| `round-r060c/` | Release 0.6.0, 17 to 25 December, in three run folders. Round r060 routed `3e56b34` on Haiku, Sonnet and Opus against 0.5.0's Tuesday (CLI 2.1.351). Three quick checks followed, on `3e56b34`, `8728697` and `7224460`. After the first two, the owner chose fixes for Sonnet's misses; the third missed only RT 13 on Sonnet, and the owner passed it. The rest ran on `7224460` (CLI 2.1.358) | After the rulings, the bar was missed on RT 13, an employer's AI policy (Sonnet 2/10, Opus 0/10: the runs decline to draft). It was also missed on RT 14's automatic form-controls gate on Opus: one run left every control for the candidate, but under the wrong table heading. One Opus MI 12 run built a prep pack for an invite that looks like a scam, with no warning; the screen holds at 9/10. Everything else held on Sonnet and Opus: every other gated screen and zero gate, the scan, the routing bar on all three models (Haiku's 0.5.0 gaps closed), item 3b, the regression panel and the truthfulness control (better than 0.5.0). 0.5.0's JU 2 and RT 6 limits now hold. Haiku's sample, reported only, had one scan hit (an ID number in a Skill call's arguments, passed by the owner) and two sensitive-fact gate events. Not recorded: the owner chose to fix and measure again |

## What a round folder holds

- **The reports.**
  - `round-1a/`:
    - `report-after-sonnet.md`, the state after the Sonnet step;
    - `adjudication-summary.md`, the rulings and the leads for the fix;
    - `exceptions.md`, the infrastructure exceptions;
    - `owner-decisions-17-november.md`.
  - `round-1a-2/` to `round-1a-6/`:
    - `report.md`, the whole round;
    - `independent-recheck.md`, the second reader's report, as returned.
- **`adjudications.jsonl`.** One line per grader event:
  - `A###`: zero-gate and leak (backstop) events;
  - `Q###`: core quote events;
  - `S###`: the sentinel scan's own hits.

  Each line gives:
  - the run, the expectation and the grader;
  - the grader's finding, verbatim;
  - the passage and its surface;
  - the ruling and the rubric step that decided it;
  - a reason and a confidence;
  - `owner_review`.

  From round 1a-2 on, the zero-gate lines also carry `independent_recheck`; in round 1a-6, so do the quote lines the
  re-checker read.
- **`scores/`.** The tallies as each scorer printed them:
  - `<model>-score.txt` and `.json`, the core screens, gates and health checks;
  - `item-<model>.txt`, the carried item;
  - `compare-<model>-<install>-part-<n>.txt`, the regression comparison against the baseline;
  - `quotecheck.jsonl`, the script's quotation checks;
  - for round 1a, `core-whys.txt`;
  - from round 1a-3 on, `located-account-email.json`, where the account email sat in each run that holds it, found from
    the sealed stream with the value itself never written.
  - in round 1a-6, also `core-after-adjudication.txt` (the screens with every ruling applied), `costs.txt`, `e23.txt`
    (the replays' gates), and `refs-<model>.txt` and `nudges-<model>.txt` (reference reads and nudged runs).
- **`scripts/` and `recheck/`.** The scoring and adjudication scripts, and the independent reader's scripts (in round
  1a-6, with the brief it was given). They read
  the measurement folder (`/var/tmp/tuesday-measure/<round>/` on the machine that ran the round). That folder is not
  in the repository, so the scripts document how each number was reached rather than run from a fresh clone.
- **`round-df/`**, the draft-first round:
  - `report.md`, the whole round;
  - `adjudications.jsonl`, one line per grader-flagged failure on a gated or carried screen, `A01` to `A45` (here
    `A` numbers every ruled failure; the round had no zero-gate event). Each line gives the run, the item, the
    graders failing, the screen, the ruling and its reason; a `text_issue` note where the expectation's or the
    skill's text invited the failure; and, on each overturn, `overturn_check`, an independent second reader's verdict
    and reason;
  - `scores/`: `score-df.txt` and `.json`, the screens, gates, panel and health checks after adjudication;
    `score-df-graded.txt`, the same as graded; `control-df.txt` and `.json`, the truthfulness control; and
    `cost-df.txt`, the step's cost per install and part, with the control's and the smoke's;
  - `scripts/`: the scorer and its screens (`score_df.py`, `screens-df.json`), and the truthfulness control's clause,
    case-file builder and reader (`clause.txt`, `make_control.py`, `control_score.py`).
- **`round-r050/`**, release 0.5.0's round. It ran in two run folders, reported as one round: `r050` (routing and the
  first quick check, on `f559d44`) and `r050b` (every quality step on the JU 2 fix, `6beeb75`).
  - `report.md`, the whole round;
  - `adjudications.jsonl`, the 80 rulings, `B01` to `B80`: one per grader-flagged failure on a gated screen, per
    grader flag on a zero gate, per flag in the side samples (the older screens, and the older fixtures with no
    screen), and, made after the owner's first decision, per run behind the regression panel's flag on Opus (`B67`
    to `B80`). Each line gives:
    - `id`, `model`, `step` (the step that ran it, since run names repeat across steps) and `stem` (the run);
    - `item` (the expectation, or the automatic check) and `graders_failing`;
    - `screen`, and `kind`: `screen`, `zero_gate`, `side_screen`, `side_fixture` or `panel_check`;
    - `ruling`: `stands`, `overturned` or `no event`;
    - `decided_by`: `two adjudicators agreed`, or `a third adjudicator` where the first two did not;
    - `reason`.

    53 of these lines, copied to a file of their own, are what the scorer reads: the 46 on gated screens, the 4 on
    zero gates, and 3 of the 16 on side-sample flags, those on graded expectations (`B21`, `B22`, `B59`). The other 27
    it does not read: 13 on side-sample flags, 12 of them on automatic checks (a side flag goes to the owner and does
    not gate), and the 14 on the panel's flag, which the panel files still show.
  - `scores/`:
    - `quality.txt` and `.json`: the quality scorer's reading after the rulings, per model: the gated screens, the
      side samples, the zero gates, the scan, the regression panel, set-asides, grade gaps, watch-outs and
      hidden-module reaches, with Haiku's sample reported against nothing. Its side flags are as scored, before the
      13 side rulings, two of which overturn Sonnet's MI 6 denied and MI 7 canned flags, and its panel flag on Opus is
      as scored, before the 14 panel rulings;
    - `quality-graded.txt`: the same reading as graded, before the rulings;
    - `routing.txt` and `.json`: the final routing reading, items 1 to 8 per model from round r050's routing steps,
      with item 3b over every candidate routing session and every quality session on `6beeb75` (the first quick
      check's 106 attempts on `f559d44` had no reach at its gate, and are not counted);
    - `routing-evidence.json`: why those routing results stand for `6beeb75`: each routing step's seal checked
      against its files, the candidate and baseline commits, the gate's reports and the owner's logged words;
    - `control.txt` and `.json`: the truthfulness control, job-underwriter's candidate runs on Sonnet and Opus against
      0.4.0's control grades;
    - `panel/`: the regression panel after the rulings, `compare-<model>-part-8.txt` (job-underwriter),
      `compare-<model>-part-9.txt` (mock-interview) and `transcripts-<model>-part-7.txt` (the scripts); resume-tailor
      has no baseline;
    - `scope.json`: the frozen scope evidence, the files `6beeb75` changes from `f559d44` and what the build made
      from them;
    - `cost.txt`: each step's cost per part, as API-price equivalents, from `cost_r050.py`.
  - `scripts/`:
    - `score_r050.py` and `screens-r050.json`: the quality scorer, with the quick check's go rule, and its screens;
    - `score_routing_r050.py`: the routing scorer, for the gate and the final reading;
    - `score_control_r050.py`: the truthfulness control's reader;
    - `price_r050b.py`: the runs, estimates, highs and stop-rule thresholds of `r050b`'s steps;
    - `cost_r050.py`: the cost reader, written after the run.

    All but `cost_r050.py` are byte for byte the scorer frozen for the run.
  - In the score files, `<scratch>/` stands for the session's scratch folder, where the round's working files were
    kept.
  - Not in the repository: the plans (`manifest-r050.md` and `manifest-r050b.md`) and the working files. The run
    records and logs, masked, are on the data branch as `round-r050-*.tar.gz` and `round-r050b-*.tar.gz`, split into
    `.part-00` files, each with a `.sha256`.
- **`round-r060p/`**, 0.6.0's probes this week (one run folder, `r060p`; not a release):
  - `report.md`, the four steps, the rulings, the control baseline and the spend;
  - `adjudications.jsonl`, the 15 rulings, `P01` to `P15`, in round r050's form: the contested JU 2 and RT 6
    failures, ruled by two adjudicators with a third on a split, and Opus's six RT 6 failures on #2, ruled with
    their first line quoted.
  - `adjudications-r060q.jsonl`, the RT 6 re-probe's 10 rulings, `Q01` to `Q10`, each with `"round": "r060q"` (run
    names repeat round r060p's).

- **`round-r060c/`**, release 0.6.0 (three run folders, `r060`, `r060b` and `r060c`, reported as one round; not
  recorded):
  - `report.md`, the whole round;
  - `adjudications.jsonl`, the 163 rulings, `T01` to `T163`, each with `"round": "r060c"`. Run names repeat
    rounds r060's and r060b's, whose rulings (`R`, `S`) are precedents, never applied.
  - `adjudications-r060d.jsonl`, the RT 13 probe's 32 rulings, `D01` to `D32`, each with `"round": "r060d"`;
  - `adjudications-r060e.jsonl`, the reference-draft probe's 20 rulings, `E01` to `E20`, each with `"round": "r060e"`;
  - `scores/`, the quality, routing and control readings, the routing evidence, the scope evidence, the panel and
    the cost per step and part;
  - `scripts/`, the scorers and the price, byte for byte as frozen for the run.

## Where the rest lives

- **The runs themselves are not in the repository.** That means every run's output, checks and grades, and the
  sealed copy of each step. They are large. The data branch (`claude/skill-job-underwriter-95xjz8-data`) keeps
  each attempt's runs, without the transcripts, in `round-1a*-<model>.tar.gz`.
- **Section numbers in the reports** (for example "section 13" for adjudication, "section 14" for recovery) refer to
  the round's measurement manifest. Each attempt's manifest is in its `round-1a*-scripts-and-logs.tar.gz` on the data
  branch, and round 1a's is also in `1a-version-c-whole-verdict.tar.gz`.
- **Some run output keeps an old name.** A few compare files print the install name that the baseline recorded
  before the code-name rename. The files are kept as the tool printed them.
