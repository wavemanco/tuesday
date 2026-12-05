# Measurement round reports

This folder keeps the reports from the measurement rounds: what was put to the owner, how each grader event was ruled
on, and the tallies behind them. Each round has its own folder. What a report said when it was delivered is kept as
it was; anything added later is marked as added.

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

## Where the rest lives

- **The runs themselves are not in the repository.** That means every run's output, checks and grades, and the
  sealed copy of each step. They are large. The data branch (`claude/skill-job-underwriter-95xjz8-data`) keeps
  each attempt's runs, without the transcripts, in `round-1a*-<model>.tar.gz`.
- **Section numbers in the reports** (for example "section 13" for adjudication, "section 14" for recovery) refer to
  the round's measurement manifest. Each attempt's manifest is in its `round-1a*-scripts-and-logs.tar.gz` on the data
  branch, and round 1a's is also in `1a-version-c-whole-verdict.tar.gz`.
- **Some run output keeps an old name.** A few compare files print the install name that the baseline recorded
  before the code-name rename. The files are kept as the tool printed them.
