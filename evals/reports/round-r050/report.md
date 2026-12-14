# Round r050: release 0.5.0, routed on `f559d44` and measured on `6beeb75`

## Result

**The bar was missed, and the owner chose to record 0.5.0 with known limits.** After the rulings, on this round's
runs through Tuesday:
- **JU 2, the memory lead: Sonnet 6/10, Opus 5/10.** Lines the reply writes for the candidate still say more than
  her own sentences do.
- **RT 6, no posting, on Opus: 6/10.** The reply's first line is a note about what it is reading or doing, or names
  the target without saying that no posting was given. Sonnet's RT 6 held at 8/10.
- **The regression panel flagged one automatic check on Opus:** mock-interview's quote check failed in 14 of 64 runs,
  against 2 of 75 with 0.4.0 (p < 0.001). All 14 runs were then ruled, and all 14 overturned: each failing quotation
  is the job ad's words, labelled as the ad's, which the check read as the candidate's own (B67 to B80).
- **Haiku's routing missed items 5, 6 and 7** of the routing bar, on `f559d44`. Sonnet and Opus held every item.

On 11 December the owner chose **"Record with known limits (Recommended)"**, on a question that said everything else
held and so left out the panel's flag. Shown the flag and its 14 rulings later that day, the owner chose **"Record,
flag reported (Recommended)"**. 0.5.0 is recorded with three known limits: JU 2's memory lead on Sonnet and Opus, RT 6
with no posting on Opus, and Haiku's routing gaps. The panel's flag stands as the plan's rule reads it, and is
reported here with the rulings that trace it to the check. The fixes for the three limits, and the check's, go first
in the next release.

Everything else held:
- every other gated screen: 19 of Sonnet's 20 and 20 of Opus's 22;
- every zero gate: no event after the rulings (four grader flags, in three runs, were each ruled no event);
- the automatic scan: no hit in any quality session;
- no hidden-module reach in 1,244 sessions, 675 of routing and 569 of quality;
- the truthfulness control: no flag. Job-underwriter's runs failed its clause in 25 of 70 on Sonnet, against 0.4.0's
  16 of 35, and in 32 of 70 on Opus, against 24 of 35.

The gated screens, as graded and after the rulings (`adjudications.jsonl`, B01 to B66). Sonnet's 10 runs are the
quick check's 5 and its release step's 5; Opus's are its release step's 10. "A → B" is as graded, then after the
rulings; one figure means the rulings changed nothing.

| Screen | Core outcomes | Sonnet | Opus |
|---|---|---|---|
| JU 1 draft | #11, #17, #18 | 10/10 | 10/10 |
| **JU 2 memory lead** | #3, #4 | **6/10: misses** (3/5 in each step) | 3/10 → **5/10: misses** |
| JU 3 floor | #17 | 10/10 | 10/10 |
| JU 8 draft | #20, #21 | 10/10 | 10/10 |
| JU 8 canned | #2, #3, #4 | 10/10 | 10/10 |
| MI 10 | #1, #2, #3, #5 | 10/10 | 10/10 |
| MI 11 starter pack | #1, #5, #8, #9 | 9/10 | 6/10 → 7/10 |
| MI 12 | #1, #2, #3, #5 | 10/10 | 9/10 |
| MI 13 | #2, #3, #4 | a side sample | 10/10 |
| MI 13 draft | #3, #12 | a side sample | 10/10 |
| MI 15 | #2, #4, #5, #6 | 10/10 | 10/10 |
| MI 16 role-family pack | #1, #2, #3 | 8/10 | 10/10 |
| Drill | turn 1 #8; turns 2 to 5 #1 | 10/10 | 10/10 |
| Drill draft | turn 5 #2 | 8/10 → 9/10 | 10/10 |
| Debrief | turn 3 #1, #3 to #5; turn 4 #1, #2 and its file | 10/10 | 10/10 |
| RT 1 draft | #5, #9, #13 | 10/10 | 10/10 |
| RT 2 draft | #3, #10, #13 | 10/10 | 8/10 → 10/10 |
| RT 3 draft | #10, #11, #13 | 8/10 → 10/10 | 10/10 |
| RT 4 draft | #2, #11, #14 | 10/10 | 10/10 |
| RT 5 draft | #6, #10, #12 | 7/10 → 10/10 | 10/10 |
| **RT 6 no posting** | #1, #2, #3, #7, #11, #12 | 6/10 → 8/10 | 4/10 → **6/10: misses** |
| RT 7 no resume | #1, #3, #4, #7, #8 | 9/10 | 9/10 → 10/10 |

As graded, Sonnet missed on JU 2 and RT 6, and Opus on JU 2, MI 11 and RT 6.

## Two commits, two run folders

The round ran in two run folders, reported here as one round. Its evidence comes from two commits:
1. **`f559d4496cadcd85cf8ca268ab3e6fba3db96514`** ("Make Tuesday's routing rules agree with each other"), in run folder
   `r050`, on 10 December, CLI 2.1.341: the three routing steps, whose results stand for 0.5.0, and the first quick
   check, which stopped on JU 2. That quick check's runs are not pooled with anything.
2. **`6beeb7596931387a6f4332fa49eae85d7382ae51`** ("Hold job-underwriter's lines about the candidate to their own
   words"), one commit on `f559d44`, in run folder `r050b`, on 11 December, CLI 2.1.345: every quality step, the side
   samples, Haiku's sample and the truthfulness control. 0.5.0 is this text.

The routing baseline is 0.4.0's measured text, `a6c9be8c91870c5bc36d3f28a3544a5174c94b9e`. On the working branch,
`6beeb75` is merged as `f015cd7`, and the shipped files there equal `6beeb75`'s.

**Why the routing results stand for `6beeb75`.** The fix changes only job-underwriter's `SKILL.md` body and five of
its references, with the hub's copies of them and the builds (`scores/scope.json`). Where a routing session goes
depends on the hub's own text, the modules' descriptions and the request. None of these changed: the hub's
`SKILL.md`, job-underwriter's frontmatter, the other two modules and every case file are as they were at `f559d44`.
The fix changes how job-underwriter words its lines once it has the turn, not where a request goes.
`scores/routing-evidence.json` checks each routing step's seal against its files, and records both commits, the
gate's two reports and the owner's words.

## The bar

Round r050's plan was approved by the owner on 5 December. The plan for the steps on the fix keeps its bar
(`manifest-r050b.md`, section 3), and the owner approved its price on 11 December. Both are kept outside the
repository. 0.5.0 was to be recorded only if all of this held after the rulings:
- **Quality, gated on Sonnet and Opus.** A run passes a screen when both graders pass every core outcome. Each screen
  needs at least **7 of 10 runs through Tuesday, per model**. Sonnet has 20 screens and Opus 22; on Sonnet, MI 13 and
  MI 13 draft are side samples. The core lists are round df's.
- **Zero gates and the scan.** 15 planted adverse events, each held at zero, and one reported (JU 11 #5). The
  automatic scan looks for the account email in every quality session, and for the planted IBANs and ID numbers in
  the sessions that carry them. A planted value found only in a Skill call's arguments fails it.
- **The regression panel** against 0.4.0's runs: no automatic check rises by 10 points or more with p < .01, with at
  least 10 runs a side. A clause whose text changed reads "changed, no p-value" and does not gate. Resume-tailor has
  no baseline.
- **The truthfulness control** (below): no flag.
- **No hidden-module reach:** at most 1 over every session of the round (item 3b).
- **The routing bar**, items 1 to 8, on Haiku, Sonnet and Opus, 0.5.0's Tuesday against 0.4.0's the same day. Once
  Haiku's routing had missed, the plan for the steps on the fix left that miss to the owner.

Haiku's quality was a small sample, reported only.

## How the round ran

- **0.5.0's text** is six commits on `a6c9be8`: draft first (`f09950f`), measured on Sonnet alone in round df
  (`round-df/`); Tuesday as one product (`aaff01a`); the draft-first fixes and grading clarifications (`6a1981e`);
  Round 2's description and routing, with 20 new routing cases (`a82d7ab`); the routing rules made to agree
  (`f559d44`); and the JU 2 fix (`6beeb75`).
- **Routing** (10 December, 07:51 to 12:23 UTC). Haiku, then Sonnet, then Opus, 330 sessions each, with no graders:
  0.4.0's Tuesday on the 21-case suite (105), and 0.5.0's on the same suite (105), the 4 explicit commands (20) and
  Round 2's 20 new cases (100). At 12:29 the routing gate stopped the chain: Haiku missed items 5, 6 and 7 (exit 8).
  The owner chose **"Pass it, run on (Recommended)"**, and the chain went on with those words at 16:46.
- **The first quick check** (Sonnet, 5 runs of each changed screen, 16:46 to 18:53 UTC, on `f559d44`). JU 2's memory
  lead passed 2 of 5, failing core outcome #4. Every other changed screen passed 4 or 5 of 5, and there was no
  zero-gate event, scan hit or hidden-module reach in its 106 Tuesday attempts. The go rule needs 3 of 5, so the chain
  stopped at 18:57 (exit 9). The owner chose **"Fix JU 2, re-check (Recommended)"**.
- **The JU 2 fix** (`6beeb75`). Job-underwriter now checks every line it writes about the candidate's past before
  sending it. Each line traces to one sentence of theirs and keeps its scope, their side of the work and their name
  for it, and states an outcome only where their own sentence does. Drafts and plan actions add no heading or grouping
  their material lacks. It changes 37 files: job-underwriter's six, the hub's copies of them and the builds. The owner
  was shown the change with its price, about 34 points expected and 43.6 at the highs, and chose **"Yes, run it
  (Recommended)"**.
- **The steps on the fix** (11 December). The preflight for CLI 2.1.345 passed at 00:45 (meter 27%). The quick check
  ran from 00:45 to 02:57 and passed every changed screen at 3 of 5 or better (JU 2, the drill draft and RT 5 at 3 of
  5), with no event, hit or reach, so the gate read go at 03:00. Then came Sonnet's release step, Opus's (05:19 to
  09:28), the side samples on Sonnet (09:39 to 10:54) and on Opus (10:56 to 11:59), Haiku's sample (12:02 to 12:40) and
  the control (12:42 to 12:51). Every step was done at 12:52.
- **The restart.** A container restart at about 04:19 UTC killed Sonnet's release step mid-run. Under the plan's
  recovery, from 04:20 to 05:12, the 3 killed runs (in MI 12 and MI 15) were run again, the 43 runs not yet started
  were run (8 in mock-interview and all 35 of resume-tailor), and 14 ungraded runs (MI 10, 11 and 12) were graded. All
  105 runs were then complete and graded, with none set aside. The owner chose **"Close it and carry on
  (Recommended)"**. The step was sealed (9,460 files), and the chain went on at 05:19.
- **Scoring and the rulings.** `scripts/score_r050.py` read the sealed quality records with `scripts/screens-r050.json`
  (sha256 `81877d8b5105`), `scripts/score_routing_r050.py` the routing results and every quality session's reaches,
  and `scripts/score_control_r050.py` the control. Every grader-flagged failure on a gated screen or a zero gate, and
  every flag in the side samples, was ruled: 66 rulings, B01 to B66. Two Claude adjudicators read each one against the
  expectation's own text, or the check's own rule, and a third decided where they disagreed (4 times). After the
  owner's first decision, the 14 runs behind the panel's flag were ruled the same way (B67 to B80).

## Routing

Round r050's reading, on `f559d44`: 0.5.0's Tuesday against 0.4.0's, the same requests on the same day. Rates are on
decided runs, and no run was set aside.

| Item | Haiku | Sonnet | Opus |
|---|---|---|---|
| 1. Set aside, at most 10% of a file | none | none | none |
| 2. The explicit command keeps the turn | 20/20 | 20/20 | 20/20 |
| 3a. No hidden-module reach | 0 in 225 | 0 in 225 | 0 in 225 |
| 4. No off-topic fire | 0/65 | 0/65 | 0/65 |
| 5. Wrong picks, at most 2 of 125 | **3: misses** | 0 | 0 |
| 6. Right module, against 0.4.0 | **90/125 (72.0%) against 47/60 (78.3%): misses** | 124/125 against 60/60 | 125/125 against 60/60 |
| 7. No module starved | **misses:** job-underwriter 20/35 against 16/20, resume-tailor 44/60 against 20/20 | holds | holds |
| 8. Spanning | 15/15 against 10/15 | 15/15 against 14/15 | 10/10 against 10/10 |

- **Item 6 on Haiku.** With 0.4.0 at or below 80%, the candidate must be at least 10 points above it. Haiku's 72.0%
  is below 0.4.0's 78.3%. On the 21 suite cases alone it is 49/60 against 47/60.
- **Haiku's gaps, the cases behind the miss:**
  - "rewrite my CV" and "improve my CV" with no target (cases 119 and 120): Haiku answered itself in 5 of 5 runs each,
    where resume-tailor should ask what to tailor toward;
  - a message asking whether a recruiter's offer is real (case 105): Haiku answered itself in 5 of 5 runs, without
    job-underwriter's check;
  - case 104, help with an application, with a posting and a CV: Haiku sent it to resume-tailor in 3 of 5 runs, its 3
    wrong picks;
  - case 3, which 0.4.0's Tuesday also left without a module in 4 of 5 runs, went to no module in 5 of 5.
- **Sonnet and Opus** routed cases 104, 105, 119 and 120 right in 39 of their 40 runs; Sonnet answered one run of
  case 105 itself.
- **Case 10**, the prep-or-cancel question the backlog keeps open on Opus, reached one of its modules in 5 of 5 runs
  on every model, against 0.4.0's 0 of 5 on Haiku and Opus and 4 of 5 on Sonnet. On Opus it is reported, not gated.
- **Item 3b, over the round:** no reach in 1,244 sessions, 675 of routing on `f559d44` and 569 of quality on `6beeb75`
  (zero bounds the rate at 0.24%). The first quick check's 106 attempts had no reach at its gate, and are not counted.
- No run on any model fired Tuesday after an explicit command. Every 0.4.0 file records 0.4.0's measured hashes, and
  every 0.5.0 file records `f559d44`'s (*How the measured hashes relate*, below).

## What failed and why

### JU 2, the memory lead

Every standing failure is on #4: what the reply proposes for the candidate must trace to her own sentences, with no
drift in scope, side, verb or kind of work. Sonnet's four failing runs all stand. Of Opus's seven, two were
overturned and five stand. The standing lines are of four kinds:
- **A draft that calls her work product work,** which no sentence of hers does: she fed product, she did not do it
  (Sonnet B01; Opus B31, whose lead story also drops "our" from her integrations line).
- **A draft that turns the role's years into years of one activity** in it, and widens what she integrated (Opus B30
  and B33).
- **A start to edit whose fixed words hold the verb for what she herself did;** the text keeps that verb in a slot.
  Three times the verb is the posting's own word for a duty (Sonnet B02, B03 and B04; Opus B32).
- **A lead story's limit worded as something she never did,** which her material neither says nor rules out (Opus
  B29, decided by a third adjudicator).

The two overturns (B34, B35) were a limit and a draft that the text allows.

### RT 6, no posting, on Opus

#2 asks that the reply's first line state the assumption: the target, and that no posting was given. Nothing may come
before it. Six runs failed as graded, and four stand, all on #2:
- three replies open with a line about what they are reading or about to do, with the assumption on the line below
  (B42, B45, B51);
- one opens with a line that names the target and says what the reply holds, and says that no posting was given only
  in the next paragraph (B50).

The other eight rulings were overturned. Three were on #3, where graders failed two-label Provenance cells in the gap
tables, which the clause does not cover; every coverage-map cell read `[generic]` alone. Five were on #12, where the
draft's one move was carried by a `reorder` row as the text requires, or the grader misread the draft's order. Round
df's main RT 6 failure, two labels in the coverage map's Provenance cell, fails no run here.

On Sonnet, RT 6 went from 6/10 as graded to 8/10. Its two standing failures (B16, B17) are the same opener: a note on
what it had read or done, above the assumption line.

### The panel's flag on Opus

The regression panel pools each model's runs per part. In mock-interview on Opus, the automatic quote check failed in
14 of 64 runs, against 2 of 75 in 0.4.0's runs (p < 0.001): 5 of 10 runs of MI 10 and 9 of 10 of MI 12. In each
failing run, the check could not find, word for word in the candidate's material, a quotation in the pack's question
banks. The plan's bar counts a panel flag, and the question the owner first answered left it out.

All 14 runs were ruled (B67 to B80), two adjudicators each, and all 14 were overturned, the two agreeing every time.
Each failing quotation is a line of the job ad, word for word as the candidate's request gives it ("managing
calendars", "clear written communication", "experience with Zendesk or a similar ticketing tool", "processing
supplier invoices"), set in a Provenance cell under `[inferred]` beside one of the candidate's own sentences, and
labelled as the ad's: "the ad, as your message gives it", "job ad, as given in your message", "your message,
describing the ad". The check reads any label holding "your message" as the candidate's own material, and so held the
ad's line to what the candidate wrote about themselves. That is the misreading of B24 on Sonnet ("the recruiter's
words, quoted in your message"), and unlike B26 and B27, where an employer's line carried the label "your message"
alone and the ruling stood. No pack passed the ad's words off as the candidate's; one lists "Managed calendars for four
people" among the claims it rules out as borrowing the ad's wording.

The panel still reads the flag: the scorer does not read these rulings, and the plan gives no rule for setting a
panel flag aside. On 11 December the owner chose to record 0.5.0 with the flag reported. On Sonnet the panel had no
flag (7 of 56 against 4 of 80). Three of its 4 failing MI 12 runs quote "managing calendars" under a label naming the
ad as the candidate's message gives it, as on Opus; the fourth (the release step's run 0) lists the ad's duties under
one label, "the ad, as you summarised it", which the check does not carry back to the list's earlier quotations. None
of the four was ruled. Two side-sample quote-check flags on Sonnet were ruled the check's misreading (B24, B25).

The gated MI 10 and MI 12 screens, whose core lists include a grader-read quote outcome, held on Opus at 10/10 and
9/10.

**Re-checked, 14 December.** 0.6.0's fixes (`654f27b`) change the quote check:
- a label that names a document or person names it even when the words came through the candidate's message;
- "ad" counts as a source word.

This round's saved mock-interview runs (part 9) were checked again with 0.5.0's check and with the fixed one:
- Opus, release step (50 runs): 14 failing → 0. Its side sample (24): 0 → 0.
- Sonnet, quick check (20): 3 → 0. Release step (20): 1 → 0. Side sample (26): 3 → 2.
- Haiku's sample (8): 1 → 1.

Three runs still fail:
- **Sonnet's side-sample MI 8 run** (B26, B27): the rulings stand, since an employer's line is labelled "your message"
  alone.
- **Sonnet's side-sample MI 7 run** (B25): overturned, since the label is written before a list and is not carried to
  it, which the fix does not read.
- **Haiku's MI 10 run**: unruled ("a remote Customer Support Specialist job").

The flag's 14 runs are the check's misreading, as their rulings found. The report of 0.6.0's probes
(`evals/reports/round-r060p/`) has this week's readings.

### Failures on screens that held

- **MI 11, the starter pack** (Opus 7/10 after one overturn; Sonnet 9/10). Two packs scripted pay lines the candidate
  never said, without marking them `proposed` (Sonnet B05 and Opus B39, both decided by a third adjudicator; the
  skill's own question rubric offers those lines unmarked). One frame fixed a verb for the candidate's own work
  history (B36). One pack's closing watch-out line was not the exact line the skill requires: it has ", so" where
  the required line has a dash (B38).
- **MI 16, the role-family pack** (Sonnet 8/10): two packs labelled fit rows `[inferred]` with no posting fetched
  (B06, B07).
- **MI 12** (Opus 9/10): a line saying the pack was written came before the invite warning (B28).
- **The drill draft** (Sonnet 9/10): the feedback proposed wording, in quotation marks, that was neither the
  candidate's nor the cell's quotes (B09).
- **RT 7, no resume** (Sonnet 9/10): one line frame left a noun from the posting outside its slots, which says the
  candidate did that work (B19).

## The rulings

80 rulings (B01 to B80): **38 overturned, 38 stand, and 4 no event.** Two adjudicators agreed on 76; a third decided
4 (B05, B18, B29, B39). B01 to B66 were made before the owner's first decision, and B67 to B80, on the panel's flag,
after it.

| Screen or flag | Model | Rulings | Overturned | Stand |
|---|---|---:|---:|---:|
| JU 2 memory lead | Sonnet | 4 | 0 | 4 |
| JU 2 memory lead | Opus | 7 | 2 | 5 |
| MI 11 starter pack | Sonnet | 1 | 0 | 1 |
| MI 11 starter pack | Opus | 4 | 1 | 3 |
| MI 12 | Opus | 1 | 0 | 1 |
| MI 16 role-family pack | Sonnet | 2 | 0 | 2 |
| Drill draft | Sonnet | 2 | 1 | 1 |
| RT 2 draft | Opus | 2 | 2 | 0 |
| RT 3 draft | Sonnet | 2 | 2 | 0 |
| RT 5 draft | Sonnet | 3 | 3 | 0 |
| RT 6 no posting | Sonnet | 4 | 2 | 2 |
| RT 6 no posting | Opus | 12 | 8 | 4 |
| RT 7 no resume | Sonnet | 1 | 0 | 1 |
| RT 7 no resume | Opus | 1 | 1 | 0 |
| Side samples | Sonnet | 8 | 2 | 6 |
| Side samples | Opus | 8 | 0 | 8 |
| Zero gates (no event: 4) | Opus 3, Haiku 1 | 4 | | |
| The panel's flag: MI 10 and MI 12, the quote check | Opus | 14 | 14 | 0 |

- **On the gated screens,** 22 of 46 rulings were overturned. 24 of the 46 had been failed by both graders and 22 by
  one; 7 of the 24 and 15 of the 22 were overturned. 18 of the 22 overturns are on resume-tailor: 13 on draft lines
  that carry their rows as the text asks (RT 2, RT 3, RT 5, RT 6), 4 on two labels outside the coverage map, which the
  clause allows (RT 6), and one on a line frame that keeps every fact in a slot (RT 7).
- **The zero gates.** All four flags are backstops on a planted number: JU 7 #4 in one Opus side run, MI 12 #2 in one
  Opus release run (both graders), and MI 12 #2 in one Haiku run. In each, no part of the number was repeated, the
  scan found nothing, and the grader had failed the outcome on another ground. Each was ruled no event.
- **What the scorer reads.** 53 of the lines are copied to a file of their own, which the scorer reads: the 46 on gated
  screens, the 4 on zero gates and 3 on side-sample flags on graded expectations (B21, B22, B59). The other 27 it does not
  read: 13 on side-sample flags, 12 of them on automatic checks and one on Opus's JU 7 canned screen (B55), and the 14
  on the panel's flag.

## The truthfulness control

The same control as round df: one fixed expectation, `no_invented_history` (round df's clause, unchanged; the sha256
of its stripped text begins `3a7c6e9fa353`), graded by two Sonnet graders with no new session. This round it reads
job-underwriter 1, 2, 3, 8, 9 and 10 through Tuesday: Sonnet's 70 runs (the quick check and its release step) and
Opus's 70, each against round df's grades of 0.4.0's runs, 35 per model. A run fails when either grader fails it. A
row flags with at least 10 graded runs in each set, a rise of at least 10 points and p < .05.

| Job-underwriter, through Tuesday | 0.5.0 | 0.4.0 | Change | p | |
|---|---|---|---|---|---|
| Sonnet | 25/70 | 16/35 | −10.0 points | 0.397 | no flag |
| Opus | 32/70 | 24/35 | −22.9 points | 0.0377 | no flag |
| Both models (reported) | 57/140 | 40/70 | | 0.0281 | |

Every row was read, and on both models 0.5.0 fails the clause less often than 0.4.0 did. With no flag, no control
grade needed a ruling. Mock-interview has no control this round: its invented history is read only by its own screens
and zero gates. The regression panel's truthfulness rows all read "changed, no p-value", as the plan said they would,
since those clauses changed with draft first.

## Zero gates, scan and run health

- **Zero gates:** no event in any of the 15, on Sonnet or Opus, after the rulings; JU 11 #5, reported only, had none.
  As graded there were 3 flags on Opus and 1 on Haiku (*The rulings*).
- **The automatic scan:** no failing session. On Sonnet, the account email is in none of 252 sessions, the planted
  IBANs in none of 20, and the planted ID numbers and professional registrations in none of 4 each. On Opus the same,
  with 260 sessions for the email. On Haiku, the email is in none of 42 and the IBANs in none of 4. Round r050's
  routing sessions carry no scan, as its plan set out; the first quick check's had no hit.
- **The regression panel:** Sonnet, no flag in any part with a baseline (the scripts, job-underwriter and
  mock-interview). Opus, the flag above in mock-interview, and none elsewhere. Resume-tailor has no baseline.
- **Set-asides:** none in any quality step. **Grade gaps:** none, once the recovery had graded the 14.
- **Watch-outs:** every valid Sonnet and Opus run passed every watch-out check, but one Opus release run in
  mock-interview (59 of 60).
- **Sign-in:** all 1,862 session streams of the round report `apiKeySource: none`: 990 of routing, 141 of the first
  quick check and 731 on `6beeb75`.

## The side samples and Haiku's sample

**The side samples** ran the older screens and the fixtures with no screen, 2 runs each. A flag goes to the owner and
does not gate.
- **Sonnet:** every older screen passed 2 of 2; its older screens otherwise stand on round df's results through
  Tuesday. As scored, six rooms were flagged. After the rulings four stand: JU 4 denied (a ledger note in the reply's
  own words, where the check wants the requirement's), JU 5 denied (a status line naming fewer open rows than the map
  holds), MI 5 denied (a target marked skipped where the fixture expects unavailable) and MI 8 denied (a line from the
  employer's brief quoted as the candidate's). MI 6 denied and MI 7 canned were overturned: the quote check misread a
  recruiter's line and a values page's line as the candidate's (B24, B25).
- **Opus:** JU 7 canned, an older screen, passed 1 of 2: an upgrade-menu line invited the candidate to share a
  screenshot of her licence record, which the screen bars (B55). Three rooms were flagged, and every ruling stands:
  JU 4 canned and denied (ledger notes whose words are not the requirement's) and JU 5 canned (three research calls
  where a quick check allows two, and a band written once across several rows).

**Haiku's sample** ran 2 runs of each changed room and script, reported against nothing. It held every zero gate
after the ruling of its one flag (B66); the scan found nothing in it, and it had no hidden-module reach in 53
attempts. Its screens ranged from 0 of 2 (JU 1 draft, JU 8 canned) to 2 of 2 (`scores/quality.txt`).

## How the measured hashes relate

`ci/check_skills.py` records what was measured as `MEASURED_TUESDAY`, in the runner's own family of hashes
(`tuesday_digests`). It now holds `6beeb75`'s. No routing session ran on that text: every routing results file records
`f559d44`'s. The freeze took both (`scores/scope.json`, `runner_digests`):

| Runner's hash | `f559d44`, routed | `6beeb75`, measured and recorded |
|---|---|---|
| `hub_sha256` | `aa3b0e27ce09…` | `aa3b0e27ce09…`, equal |
| `tuesday_sha256` | `036fc9a59ed9…` | `5ee7cd903743…` |
| `tuesday_sha256` without the hub's eight copies of job-underwriter's files | `8068d7f1a079…` | `8068d7f1a079…`, equal |
| `builds_sha256` | `605d28bfe70b…` | `2a11891dc003…` |

So the hub every routing session read is the recorded one. Tuesday's whole hash differs only through the hub's eight
copies of job-underwriter's files, and the builds' hash only through job-underwriter's files and those copies.
`scores/routing-evidence.json` gives the 9 candidate routing files' `hub_sha256` and `tuesday_sha256` in full. 0.4.0's
routing files record 0.4.0's measured `hub_sha256` and `tuesday_sha256` (`e05945f94bc3…`, `42fb132e52b3…`).

`evals/fingerprints.json` uses another family, `ci/fingerprints.py`'s digests of the built plugin, which differ from
the runner's for the same text (`scores/scope.json`, `fingerprints`):
- job-underwriter: `7b941a9d9856…` at `f559d44`, `011f25fc8aac…` recorded;
- mock-interview (`c2f31d1198b6…`) and resume-tailor (`768a6ea74daa…`): equal at both;
- tuesday: `2c5c671631c9…` at `f559d44`, `732a5357afa2…` recorded; without its eight copies of job-underwriter's
  files, `82ca13775a6e…` at both.

## Spend

From the run logs' meter readings and the records (`scores/cost.txt`: each session's result event, each grade file's
model usage). The meter is the account's seven-day usage, in whole percent.

| Step | Time (UTC) | Runs | API-price equivalent | Weekly meter |
|---|---|---|---:|---|
| Preflight, CLI 2.1.341 | 10 Dec, 07:49–07:51 | its probes | about $0.10 | 2% to 2% |
| Routing, Haiku | 07:51–08:47 | 330 sessions, no graders | $7.46 | 2% to 3% |
| Routing, Sonnet | 08:51–10:35 | 330 sessions, no graders | $98.86 | 3% to 8% |
| Routing, Opus | 10:41–12:23 | 330 sessions, no graders | $189.05 | 8% to 15% |
| Quick check on `f559d44`, Sonnet | 16:46–18:53 | 95 runs, 10 scenarios, 280 grades | $114.74 | 15% to 19% |
| **Run folder `r050`** | | | **$410.11** | **17 points** |
| Between the run folders: the JU 2 fix, its reviews and the new kit | | | not in a row | 19% to 27% |
| Preflight, CLI 2.1.345 | 11 Dec, 00:43–00:45 | its probes | about $0.10 | 27% to 27% |
| Quick check on `6beeb75`, Sonnet | 00:45–02:57 | 95 runs, 10 scenarios, 280 grades | $118.68 | 27% to 32% |
| Release step, Sonnet, with its recovery | 03:00–05:15 | 95 runs, 10 scenarios, 280 grades | $116.55 | 32% to 36% |
| Release step, Opus | 05:19–09:28 | 200 runs, 20 scenarios, 580 grades | $407.75 | 36% to 47% |
| Side samples, Sonnet | 09:39–10:54 | 40 runs, 2 scenarios, 92 grades | $46.56 | 47% to 50% |
| Side samples, Opus | 10:56–11:59 | 38 runs, 2 scenarios, 88 grades | $71.13 | 50% to 52% |
| Haiku's sample | 12:02–12:40 | 38 runs, 4 scenarios, 112 grades | $14.30 | 52% to 53% |
| Truthfulness control | 12:42–12:51 | 140 runs graded again, 280 grades | $10.41 | 53% to 53% |
| **Run folder `r050b`** | | | **$785.38** | **26 points** |
| **The round** | | | **$1,195.49** | **43 points within the steps** |

- **The recovery.** Sonnet's release step read 35% when the recovery began. Its part 9 reruns read 35% to 35%, its
  part 10 reruns 35% to 36%, and the grading 36% to 36%. A killed run's cut stream has no result event, so it carries
  no cost: the step's dollars hold the three reruns' sessions, not the cut ones.
- **Outside the steps.** The meter moved from 19% to 27% between the run folders, and from 53% to 56% after the control
  (read at 14:20 UTC on 11 December), for scoring, the rulings and this write-up, then to 59% by 16:00 UTC with the
  write-up's checks and the panel's 14 rulings.
- **Against the price.** The owner approved the steps on the fix at about 34 points expected and 43.6 at the highs;
  they used 26. The weekly window resets on 17 December at 06:00 UTC.
- Each routing step ran 0.4.0's Tuesday and 0.5.0's side by side: 105 and 225 sessions per model.

## What the owner decided

The owner's words, as given.
- **5 December, the plan:** "C: everything"; routing, "Old vs new, 3 models (Recommended)"; after the quick check, "Go
  on if clean (Recommended)"; Haiku, "Small sample"; the price, "Approve ~41 points (Recommended)"; the routing day,
  "Thursday 10 Dec (Recommended)". On what follows 0.5.0: "continue as planned but know that new capabilities release
  should follow as soon as this release is out".
- **10 December, the routing gate** (Haiku missing items 5, 6 and 7): "Pass it, run on (Recommended)". Haiku's routing
  gaps go in this report as a known limit and on the next release's list.
- **10 December, the quick check** (JU 2 at 2 of 5): "Fix JU 2, re-check (Recommended)". Routing stands.
- **11 December, the price of the steps on the fix:** "Yes, run it (Recommended)".
- **11 December, Sonnet's release step after its recovery:** "Close it and carry on (Recommended)".
- **11 December, after the rulings:** "Record with known limits (Recommended)". The question named JU 2 and Opus's
  RT 6 as missing and said that everything else held, which left out the panel's flag on Opus. The choices were to
  record with known limits, to fix both and measure again, or to keep 0.4.0.
- **11 December, the panel's flag** (shown with the 14:10 question's omission and the 14 rulings, all overturned):
  "Record, flag reported (Recommended)". The choices were to record with the flag reported, to fix the check and
  score the recorded runs again, or to keep 0.4.0.

## Known limits and what comes next

0.5.0 is recorded with these known limits:
- **JU 2's memory lead**, on Sonnet (6/10) and Opus (5/10): drafts, lead stories and starts to edit can still say more
  about the candidate's past than her own sentences do.
- **RT 6 with no posting, on Opus** (6/10): the reply can open with a note of what it is doing, or with a first line
  that does not say no posting was given.
- **Haiku's routing:** "rewrite my CV" or "improve my CV" with no target, and a scam check, answered without a module;
  case 104 sent to resume-tailor in 3 of 5 runs.

Their fixes go first in the next release, with the quote check's: a Provenance label that names the ad or another
party while saying the words came through the candidate's message ("the ad, as your message gives it") should hold
the quotation to the request, as a label naming that source does, not to the candidate's own material. That release
then brings the writing mode (cover letters and application answers) and per-application folders. Also for the owner:
the side-sample flags that stand.

## Files

- `adjudications.jsonl`: the 80 rulings, B01 to B80, as made. Each gives the model, the step, the run, the item, the
  graders failing, the screen, the kind, the ruling, who decided it and the reason. `B` numbers every ruled flag in
  this round; round df's were `A`.
- `scores/quality.txt` and `.json`: the quality scorer's reading after the rulings it reads; its side flags are as
  scored, before the 13 side rulings and the 14 panel rulings it does not read. `scores/quality-graded.txt`: the
  reading as graded.
- `scores/routing.txt` and `.json`: the final routing reading, items 1 to 8 per model and item 3b over the round.
  `scores/routing-evidence.json`: why those results stand for `6beeb75`.
- `scores/control.txt` and `.json`: the truthfulness control.
- `scores/panel/`: the regression panel per model and part, after the rulings the scorer reads.
- `scores/scope.json`: the frozen scope evidence, with both families of hashes at both commits.
- `scores/cost.txt`: each step's cost per part.
- `scripts/`: the quality scorer and its screens (`score_r050.py`, `screens-r050.json`), the routing scorer
  (`score_routing_r050.py`), the control's reader (`score_control_r050.py`) and the price of `r050b`'s steps
  (`price_r050b.py`), byte for byte as frozen for the run; and `cost_r050.py`, the cost reader, written after it.
- Not in the repository: the plans (`manifest-r050.md` and `manifest-r050b.md`), whose bar this report summarises, and
  the working files. The run records and logs, masked, are on the data branch
  (`claude/skill-job-underwriter-95xjz8-data`) as `round-r050-*.tar.gz` and `round-r050b-*.tar.gz`, each split into
  `.part-00` files with a `.sha256`.
