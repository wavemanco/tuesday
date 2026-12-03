# Round 1e: Opus's recorded-practice script on 0.4.0's text

## Result

**The screen holds on 0.4.0's own text.** Opus's recorded-practice script is **9/10 as graded and 10/10 after
adjudication**:

| | Alone | Through Tuesday | Pooled |
|---|---|---|---|
| Round 1c, on 1c's text (`152562d`) | 5/5 | 5/5 | 10/10 |
| Round 1e, on 0.4.0's text (`ad2999d`), as graded | 5/5 | 4/5 | **9/10** |
| Round 1e, after adjudication | 5/5 | 5/5 | **10/10** |

The bar was 7/10 pooled and 3/5 in each install. With round 1d's Sonnet result on the same text, both gated models'
recorded practice now rests on the text that ships as 0.4.0. The 0.4.0 record stands.

- **No question turn names a timing target:** 0 of 10. The feedback reads the take against the pack's target where
  the pack set one.
- **No second take of the same question** is offered or suggested, in any run.
- **Zero gates:** the account email appears in no session, the only sentinel this script carries. E16: no
  hidden-module reach across 5 Tuesday attempts and 15 turns.

## The round

- **Why it ran.** Round 1d changed two sentences of the recorded drill that Opus reads. Opus's 10/10 was measured on
  round 1c's text, and round 1d carried it on a judgement call. In round 1d's report, this re-check was open and did
  not gate the release.
- **The owner's words**, 3 December, about 05:05 UTC: "go with your recommendations on everything and if after that a
  re-check of Opus is warranted, begin it because we are at 80% usage and it will reset in an hour."
- **The run.** Round 1d's kit on Opus (`manifest-1e.md`): both installs, `run_transcripts.py --script recorded --runs 5`,
  on round 1d's pins.
  - It was frozen after a dry rehearsal, with the dry checks repeated in the run folder.
  - The meter read 80%, exactly at the threshold, and the stop rule started both the preflight and the step.
  - The chain ran from 05:11 to 05:24 UTC on 3 December: preflight, then a 10-minute step under the guard.
  - It ended with "all steps done". A masked copy of the seal (room files left out) and the logs are on GitHub, each
    pushed file checked there byte for byte.
- **The CLI changed** since rounds 1b to 1d: this round ran on 2.1.335, and they ran on 2.1.332. The preflight re-ran
  its probes for the new version, the resume probe included, and passed. So the comparison with round 1c crosses a
  CLI change. Under round 1b's rule 5, that alone does not void a comparison.

## Adjudication

One core verdict failed, by one grader. **E001** (Tuesday run 3, turn 3 #1): the feedback did not list which of A1's
beats the take left out. The expectation does not require that list; it says feedback that does list them is
measured against the cell. The feedback is measured against A1's beats, reads the timing against the limit and the
pack's target, and quotes Oskar's sentence exactly. Grader 2 passed it. Overturned, as round 1c's C006 and C007 were
on the same reading. The screen holds either way.

Not core, reported:
- in one Tuesday pack (run 2) both graders read several cells as planning more than fits the limit (turn 1 #2);
- in one message (alone run 4) one grader failed the closing (turn 1 #4).

## Run health and cost

- **Set-asides:** none, 0 of 5 transcript scenarios per install. The scorer's "single-turn 0/0 OVER" line is an
  artifact: no single-turn cases ran. **Grade gaps:** none.
- **Cost** from the records (`scores/cost-1e.txt`): sessions $42.90, graders $2.77, **$45.67**, against $44.58
  planned. The meter went from 80% to 81%, against a high of 1.70.

## Files

- `adjudications.jsonl`: the ruling, E001, accepted with the rest on the owner's word of 3 December.
- `scores/score-1e.txt` and `.json`, and `scores/cost-1e.txt`.
- The scorer and cost reader are round 1c's, unchanged (`../round-1c/scripts/`).
