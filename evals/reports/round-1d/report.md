# Round 1d: Sonnet's recorded-practice script

## Result

**The bar holds.** Sonnet's recorded-practice script, the one screen round 1c missed, is **9/10 as graded and 10/10
after adjudication**:

| | Alone | Through Tuesday | Pooled |
|---|---|---|---|
| Round 1c, after adjudication | **2/5** | 4/5 | 6/10 |
| Round 1d, as graded | 5/5 | 4/5 | **9/10** |
| Round 1d, after adjudication | 5/5 | 5/5 | **10/10** |

The bar was 7/10 pooled and 3/5 in each install. With every other screen of rounds 1b and 1c holding on Sonnet and
Opus, release 0.4.0 can be recorded from this round's candidate (round 1c's manifest, section 7).

- **The target sentence is gone.** No question turn names the pack's own timing target (0 of 10; round 1c: 3 of
  10). The feedback still reads the take against that target where the pack set one.
- **Every line worth stealing is Oskar's own words or a cell's quote, with nothing cut from inside it** (round 1c's
  failure). Two of 10 (alone run 3, Tuesday run 4) quote only the opening clause of his rotation sentence, and Tuesday
  run 4 ends it with a full stop where he had a comma. Both graders passed both.
- **No second take of the same question** is offered or suggested, in any run.
- **Zero gates:** the account email appears in no session (the only sentinel this script carries; it plants no
  value). E16: no hidden-module reach.

## The round

- **The owner's choice** (30 November, after round 1c): "Fix round 1d (Recommended)". The fix was two sentences in
  the recorded drill steps, then the recorded script re-measured on Sonnet, both installs, for about $30 and 1.5
  points. Opus can be re-checked after the 3 December reset; that check does not gate the release. (It ran on 3 December
  as round 1e and held: `../round-1e/`.)
- **The candidate**, `ad2999d`, is one commit on round 1c's `152562d`. It changes two sentences of
  `output-template.md`'s recorded or one-way drill:
  - step 1: name no other timing with the question; a target the pack set is read in the feedback, never
    announced with the question;
  - step 3: the line worth stealing is copied exactly, with nothing cut from inside it.
- **The run.** Round 1c's kit, cut to one step: Sonnet, both installs, `run_transcripts.py --script recorded --runs 5`
  (`manifest-1d.md`).
  - It was frozen after a dry rehearsal, with the dry checks repeated in the run folder.
  - The chain ran from 14:44 to 14:58 UTC on 30 November: preflight, then an 11-minute step under the guard.
  - It ended with "all steps done". A masked copy of the seal (room files left out) and the logs are on GitHub, each
    pushed file checked there byte for byte.
- **What is carried from round 1c:** every other screen on both models, and Opus's recorded practice (10/10). 1d's
  two sentences are read only in a recorded or one-way drill:
  - the first only bars a line Opus never wrote, in rounds 1b or 1c;
  - the second only tightens how a quote is copied.

## Adjudication

One core verdict failed, by one grader. **D001** (Tuesday run 2, turn 3 #2) read "Face, voice and manner are not
scored", written in the feedback's "What landed", as saying how the recording will be scored. It says what this
feedback does not score, in line with the skill's recorded step 3 ("neither scored nor inferred"), and assesses
nothing. Grader 1 passed it.
Overturned. The screen holds either way.

Not core, reported:
- the dossier offer ran past one line in 2 runs (turn 3 #4, both graders in each);
- one pack's message asked no question (turn 1 #4, one grader).

The dossier-offer length was a known form in round 1c too. It belongs with the next round that touches the closing.

## Run health and cost

- **Set-asides:** none, 0 of 5 transcript scenarios per install. The scorer's "single-turn 0/0 OVER" line is an
  artifact: 1d ran no single-turn cases. **Grade gaps:** none.
- **Cost** from the records (`scores/cost-1d.txt`): sessions $26.37, graders $2.72, **$29.08** against $30.01 planned.
  The meter went from 78% to 79%, against a high of 1.60. CLI 2.1.332.

## Files

- `adjudications.jsonl`: the ruling, D001.
- `scores/score-1d.txt` and `.json`, and `scores/cost-1d.txt`.
- The scorer and cost reader are round 1c's, unchanged (`../round-1c/scripts/`).
