# Consuming `tuesday-dossier.md`

A dossier is a gift and never a dependency. Everything below sharpens the ledger;
nothing below gates it. A tailoring run with no dossier is a complete tailoring
run, and the upgrade menu is where the difference gets named rather than felt.

The schema is `references/dossier-schema.md`, the mirrored canonical contract. This skill is a **consumer only**:
it reads and never writes. Writing back would need a new section and a version
bump, and v0 has not earned one.

## Finding it

With no dossier in the conversation, look first in this application's folder
under `job-search/`, as `references/interaction-grammar.md` §9 says: matched by
the employer's and role's names, not their spelling. Name the file you read by
its path, in one line above the ledger or the letter's rows, after the
assumption line where there is one. Where its envelope holds a `files_folder`,
the folder the candidate named for this application's files, a final copy is
saved there rather than beside the dossier. A search that finds no dossier is
not reported: no line says a search was made or what it found. The upgrade
menu still names the dossier as a missing input (When there is no dossier). Nor is
anything else written above what the response opens with, where that is
prescribed: the assumption line, or, for a letter or answers, a correction or
refusal, the line on their register or the line quoting a policy
(`references/cover-letter-and-answers.md`, "The first response").

## What to read, and what it changes

For a letter or an answer (`references/cover-letter-and-answers.md`), the same sections feed its claim inventory and its prohibited-claims list, and `resume_edits_pending_approval` feeds only a CV. What this file says of a ledger row holds for a letter's or an answer's row, and what it says of the resume being written holds for the letter or answers; where "the resume" is the candidate's own material, it still means that.

| Section | What it gives this skill |
|---|---|
| `role_profile` | Satisfies the JD tier outright — title, responsibilities, requirements already separated by priority, hard gates, unknowns. With one in hand, the JD is not asked for and drops to an upgrade-menu line |
| `evidence_map` | The strongest input available. Rows already carry the claim, its source quote, `verified`, `confidence` and `gap_type` — so a ledger row's trace cell can quote a row's evidence, its `quote_or_summary` verbatim, instead of re-deriving it from the resume — never the row's `candidate_claim` or `reasoning`, which are the underwriter's wording, and never an entry whose `source_type` is `inference`, which is the underwriter's reading, or `memory_lead`, which is a lead (`references/edit-ledger.md`) that the underwriter lists under `prohibited_claims` until the candidate confirms it, and gets no row while the dossier lists it there |
| `application_plan.resume_edits_pending_approval` | Edits the underwriter already drafted, each in the wording the candidate last left it; one whose `note` says they approved it as worded still lands `pending your approval` here, like every row. **Consume these; do not re-derive them** |
| `evidence_state.rejected_inferences` | Inferences the candidate has already corrected. These go straight into the prohibited-claims list, unaltered |
| `candidate_constraints` | Only material where a proposed line would misrepresent availability, location, or authorization. A sensitive fact among them enters no row and neither copy of the resume unless the candidate asks for it there |
| `decision` | Read it, act on none of it. Whether to apply is not this skill's question — but a `no_go` is worth one sentence, because tailoring a resume for a role the underwriter rejected is worth flagging before the work, not after |

## Five rules for consumption

- **An inherited edit is still audited.** A row arriving from `resume_edits_pending_approval` goes through the reframing audit exactly like a locally-derived one. The underwriter's audit ran against its own evidence map at its own moment; the resume may have changed, and a row that traced then may not trace now.
- **Never re-derive what the dossier already settled.** If `evidence_map` marks a requirement `adjacent` with a `transferability` gap, the coverage map inherits that judgment rather than forming a fresh opinion. Two skills disagreeing about the same evidence in the same conversation is the failure the dossier exists to prevent.
- **`rejected_inferences` are absolute.** Not a caution, not a preference. A claim the candidate has already rejected does not re-enter through a different phrasing, is never proposed as a lead's row, and the prohibited-claims list carries it with its original reason. In a letter or an answer it stays under the list's first part, as do the dossier's `prohibited_claims` and any entry whose reason is unclear: only wording the candidate explicitly declined may let a fact come back in other words (`references/coverage-and-gaps.md`, "The prohibited-claims list").
- **Confidence transfers; it does not upgrade.** A `medium` row in the evidence map is a `medium` row here. Tailoring does not verify anything, so nothing gets stronger by being written into a resume — if anything, a claim about to be published deserves the more conservative reading.
- **A stale dossier is worse than none, and says so.** Where the dossier's `role_profile` names a different role than the JD in front of you, or the resume has clearly changed since, say which parts you are using and which you are ignoring. Silently blending two versions of a candidate's history is how a resume acquires a line neither source supports.

## When there is no dossier

Build the same structures from the resume and JD directly. The coverage map is
derived rather than inherited, the prohibited-claims list is built from what the
JD invites and the resume cannot support, and every ledger row traces to the
resume's own sentences.

The one honest difference: with no dossier, nothing has been *verified* — the
resume is self-report, so rows are `[grounded]` in the document rather than in
confirmed evidence, and the upgrade menu should say what running job-underwriter
first would add. Say it once, as an offer, and get on with the work.
