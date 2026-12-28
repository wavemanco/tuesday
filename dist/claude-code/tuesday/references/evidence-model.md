# Evidence model

## Contents

- The vocabulary
- The evidence-map row
- The confirmation card
- Memory leads
- Worked micro-examples
- Serialization

The evidence map is the skill's spine: one row per material JD requirement, tracing claim → evidence → confidence, so that every downstream artifact — the gap queue, the application plan, the decision, the handoff — reads from rows rather than from impressions.

The vocabulary it uses is defined in `references/evidence-conventions.md`, the suite's canonical file mirrored verbatim into this skill; what follows is the row shape this skill fills in with it.

## The vocabulary

Source types, confidence bands, provenance labels, and the mapping that connects
them are defined in `references/evidence-conventions.md` — the suite's canonical
vocabulary, mirrored verbatim into this skill. Read the definitions there rather
than from memory: the whole suite speaks one dialect, and a skill that quietly
redefines a band or coins a synonym breaks every consumer downstream of it.

What that file settles, and where:

| Need | Where it is settled |
|---|---|
| Which `source_type` a piece of evidence carries | `evidence-conventions.md` §1 |
| Which `confidence` band a candidate claim earns | `evidence-conventions.md` §2 |
| Whether a written line is `[grounded]`, `[inferred]`, or `[generic]` | `evidence-conventions.md` §4 |
| What may be asserted on top of a claim at each band | `evidence-conventions.md` §5, including the overrides that beat every label |
| The never-do list binding every output | `evidence-conventions.md` §6 |

Three readings this skill adds on top, because they concern its own intake and
output rather than the shared vocabulary:

- **Prose background is CV-equivalent at intake.** A candidate background typed
  into the conversation is self-report of the same standing as `cv` — leads for
  verification, not proof. Once the candidate answers a specific probe about it,
  that answer is `user_confirmed_text`.
- **`medium` is the intake ceiling.** Nothing reaches `high` on a first pass from
  unprobed material, however specific it sounds: `high` needs an inspectable
  artifact, and intake prose is not one. The candidate's own stated constraint is
  the exception `evidence-conventions.md` §2 names, and the constraint-row rule
  below applies it.
- **A provenance label attaches to the sentence it licenses, not to the section.**
  A heading that announces research, or a preamble saying what follows is
  inferred, leaves every line beneath it bare the moment one is quoted back,
  pasted into the dossier, or read on its own — and an unlabeled inference reads
  exactly like a fact. Label at the point of assertion and accept the repetition;
  the labels are not decoration on the analysis, they are how a reader tells
  which parts of it can be checked. They are also not a research-only device:
  a reading drawn from the JD and the CV alone is `[inferred]`, and a claim
  about what roles of this kind are normally like is `[generic]`, whether or
  not any search ran. A run with no research is *more* inference, not less, so
  a response that labels nothing because it searched nothing has it backwards.
  A label marks where a statement about *the world* came from — the employer,
  the market, the role, the candidate's experience. The skill's reasoning about
  its own analysis is not a claim about the world and carries no label: "this is
  a fit case with a title problem, not a substance problem" is a reading of the
  map the reader can already see. The distinction is not a loophole, and the way
  it gets abused is worth naming — "an interviewer will probe this hardest" and
  "a keyword screen never lets a human read that far" look like commentary and
  are claims about how hiring works, which is the world. If a sentence would
  still assert something were the analysis deleted, it is a world-claim and it
  carries its label.

  And a derived claim lives in a row, not in prose. Every structure that carries
  derived judgment has a provenance column — the role-reality table, the evidence
  map's `reasoning`, the register's hypothesis — so free prose in the assessment
  carries only what could be quoted from the JD, the CV, or the user's own words.
  The moment a sentence adds a reading of its own, it belongs in the row it is a
  reading of, and a reading with no row to sit in is a reading to cut. This is
  the fourth attempt at this rule and the first that is not a reminder: three
  wordings asked the writer to remember a label, and a writer who knows where a
  claim came from cannot see the sentence that fails to say so. An empty cell is
  visible; a missing suffix is not.

  It is canonical now — `references/output-discipline.md` rule 6 — and it has two
  mechanisms behind it rather than a fifth wording. `provenance_sections` declares
  which sections carry the column and CI checks each one really does. And the
  decision snapshot, which is where world-claims collected because it was the last
  free paragraph in the assessment, no longer has one: its rationale is two slots,
  a fit ledger reading the evidence map and an opportunity ledger reading the
  register, each naming the row IDs it reads. The test a writer can apply while
  writing is *which row is this sentence reading?* — and a clause with no answer is
  a new claim, which belongs in a row or nowhere.

## The evidence-map row

One row per material requirement. A requirement is material when it plausibly affects the decision or the application strategy: every hard gate and must-have, important requirements, and any preferred requirement the candidate could meaningfully differentiate on. Boilerplate ("self-starter") is not material unless the risk register says otherwise.

```yaml
requirement_id: R1                     # stable within the engagement; the gap queue and plan refer to it
requirement: "..."
priority: hard_gate | must_have | important | preferred
requirement_source:
  type: jd_quote | inferred
  text: "..."                          # the exact JD language, or the named basis for the inference
fit_status: direct | adjacent | unclear | absent | hard_gate_fail   # a hard_gate row: direct, unclear or hard_gate_fail only (rules below)
candidate_claim: "..." | null          # null when no claim exists yet
evidence:
  - source_type: cv | prior_resume | attachment | link | user_confirmed_text | user_confirmed_voice | memory_lead | inference
    reference: "..."                   # which document, which answer, which URL
    quote_or_summary: "..."
verified: true | false                 # true only when user-confirmed AND specific
confidence: high | medium | low | none
gap_type: none | presentation | discovery | transferability | capability | hard_gate
reasoning: "..."                       # why this status and confidence; name any derivation
provenance: "[grounded] | [inferred] | [generic], with the basis named"
next_action: "..."                     # always concrete: the question to ask, the artifact to request, the edit to propose, or "none"
```

Rules for building rows:

- **Requirements come from the JD or from named inference, never from buzzword drift.** "Mentions a mapping tool once in a tools list" does not create a GIS-analysis requirement; if you infer a requirement, `requirement_source.type: inferred` and say why.
- **A role named without its posting is read provisionally, never refused.** Where the user names a role by title and employer but gives no posting, target 1 (`SKILL.md` Step 2) looks for it on the employer's own site first, and the search counts on the tier line. A posting found there is the JD, cited by its title and address, and the closing questions ask whether it is the one they mean. Where none can be found or attributed, or no employer is named, the read is provisional. Role reality says the posting was not found, or that no employer was named. Each requirement row is what roles with this title usually ask for, `requirement_source.type: inferred`, its text naming the role-family source (target 2's pages where the sweep ran; otherwise `[generic]`, and said to rest on no source), never presented as this employer's requirements. The only `hard_gate` rows are the candidate's own constraints, because an employer's terms cannot be inferred. No pay band appears unless a source was read. The decision is `hold_pending_answers`, with the posting named as the awaited input: as the posting, not by a row or entry ID, with what it would move, its rows named by ID as every snapshot line names them (the inferred rows replaced by the posting's own requirements, its gates added, and the candidate's gate rows checked against its terms), and never with a status it would give, which nothing yet settles; the upgrade menu asks for it. An employer named with no role still runs target 1, and what it establishes about the employer is delivered, the decision holding on which role they mean. Only a request that names no role, posting, employer or invite, or one whose posting or CV the user said they sent did not arrive, asks for it and delivers nothing (`references/output-discipline.md` rule 7). An invite that names neither company nor role is read for what it asks (`references/risk-and-decision.md`), the decision holding on which role it is unless a confirmed severe red flag makes it `no_go`.
- **`fit_status` and `gap_type` are decided per the taxonomy** in `references/gap-taxonomy-and-questions.md`, and they are two calls, not one. When fit is `direct` with solid evidence the CV already communicates, `gap_type: none`; when fit is `direct` but the CV buries the evidence, the gap is `presentation`. Every row carries a gap type, `none` included — it is a token in the vocabulary (`references/evidence-conventions.md` §3), not an empty cell.
- **Every enum cell holds exactly one token from its set, and nothing else.** `priority`, `fit_status`, `confidence`, `gap_type`, and the register's `class` and `severity` are vocabularies, not prose: no slash, no hyphenated pair, no parenthetical, no second answer. `low–medium`, `none/low`, `split`, `mixed` and `discovery (sales piece)` have each been written into one of these cells, and the list keeps growing because each is a different way of declining to choose — two answers, or a qualifier smuggled into a slot with room for one. The qualifier is not unwelcome; it belongs in `reasoning`, where it can be read and where nothing downstream tries to parse it — **and `reasoning` is a rendered column of the evidence map, not a field that only surfaces in the JSON.** The column was missing for longer than anyone noticed, which is why the list of coined values above kept growing: the rule named a destination the writer could not see. If you are about to write a map without that column, add the column first. Hedging between two declines to make the call the row exists to make. The mapping governs what may be asserted on top of each band, so a hybrid licenses nothing coherently. When a claim genuinely sits between two, take the **lower** band and say why in `reasoning`: the lower band is the one whose assertions the evidence can actually carry, and the reasoning is where the nuance belongs. When one requirement holds two claims of different strength, the split is legitimate and the slash is not: it becomes **two rows** — R4a at `medium` for the adjacent work, R4b at `none` for the titled years — each with its own requirement text, band and next action. Written into one cell as "medium (adjacent) / none (titled)" it is still one cell holding two answers, and everything downstream that reads a band off this row now reads a string. Rows are free; the cell is the constraint.
- **Every hard constraint the role's terms touch is carried by one `hard_gate` row — one row per gate term, whichever side states it.** Each `kind: hard` entry in `candidate_constraints` the role's terms bear on, stated or silent, is carried by a row. Where the JD already has a hard-gate row for the same term — location, schedule, pay, authorization, travel — that row carries the constraint: its `requirement_source` stays `jd_quote`, the candidate's non-negotiable is its `candidate_claim`, its evidence cites the candidate's statement, and no second row is made; R1 in `references/dossier-worked-report.md` and the `hard_gate_fail` example below are this form. Where the JD has no hard-gate row for the term — the posting is silent on it, or mentions it only in passing — the constraint becomes its own row, `requirement_source.type: inferred` with the text `candidate_constraints: …`, as R8 and R9 in the worked dossier show. Either way the row's fit is `hard_gate_fail` where the terms conflict, `unclear` where they are unstated, `direct` where they are met, as the next rule requires of every gate row; its gap type is `hard_gate` on a failed or unclear row and `none` on a met one (`evidence-conventions.md` §3); and the constraint item's `satisfied_by_role` agrees (no, unknown, yes). On such a row `candidate_claim`, `evidence`, `verified` and `confidence` grade the candidate's own statement of the constraint, not whether the role meets it: a specific, user-confirmed constraint is `verified: true` at `high` (`evidence-conventions.md` §2), and an unconfirmed or vague one takes the band its evidence earns. Whether the role meets it lives in `fit_status`, `gap_type`, `satisfied_by_role` and `reasoning`, never in `confidence`. The register's mismatch entries stay, citing the row ("see R8"); they are never the only place a conflict lives, because the snapshot's hard-gates line reads the map, and a conflict filed only in the register is one it cannot see.
- **A gate is met, not established, or failed — nothing between.** Which requirements are gates is defined once, in `references/evidence-conventions.md` §3 ("A gate is a term, not experience"); this rule governs how a gate row's fit is read. A `hard_gate` row's fit is one of three: `direct` (met), `unclear` (not established: the material or the role's terms do not settle it), or `hard_gate_fail` (failed); and `hard_gate_fail` is a `hard_gate` row's fit only. A gate row is never `adjacent`: work near a gate does not meet it, so a near miss — a licence held in another country, a clearance one level below the one required — is `hard_gate_fail`, with the nearness in `reasoning` and any path to resolution in `next_action`. It is never `absent` either: a gate the candidate confirms they do not meet is `hard_gate_fail`, and one nothing in the material settles stays `unclear` until it is answered, which is the one question `references/gap-taxonomy-and-questions.md` lets a hard gate ask. The snapshot's hard-gates line reads the map on this rule (`references/risk-and-decision.md` rule 4): it files a gate row as failed, unconfirmed or met, and a gate row with any other fit is one it could only misfile as met.
- **The row is the unit: a statement about a set of rows agrees with the map, and in the snapshot names them.** Once a JD responsibility becomes a row, or a requirement splits into R4a and R4b, the JD's own list and the map are two different sets, and a count right in one is wrong in the other: measured snapshots wrote "six of nine", counting R-numbers while the parenthesis listed rows, and "every must-have", reading the JD's list while the map had tiered a responsibility `must_have`. So, anywhere in the response, the dossier included, a statement about a set of map rows — a count, a quantifier, a ratio, "only", a range, a complement — agrees with the map: the rows it covers, any number it gives, and what it says of them are true of the map's rows. "Must-have" means the `must_have` tier, a split row is two rows, and outside the snapshot a range covers every row between its endpoints. One that disagrees fails, named or not, as measured runs did: "all four must-haves land direct" over six must-haves, five of them `direct`, and "R5b and R8 are the only rows below `direct`" under a ledger that listed a third. Which set a statement describes follows its subject: the row IDs it names ("R1 and R2 both fail" says nothing of a third gate), or everything its noun says ("every must-have" is the `must_have` tier). In the decision snapshot, and in `decision.summary`, its JSON form, a statement about a set of rows also names every row of the set by ID, in the same sentence, each ID written out — a range names only its endpoints, and a split row's parent ID ("R4" for R4a and R4b) names neither row — because the snapshot is the reading a reader acts on, and a named claim is the one they can check against the table. Unnamed there, it fails even when accurate: "you clear every must-have", "both of your hard constraints fail". The named-set words, any of which may carry a named set, as may any count: "every", "all", "each of", "both", "neither", "none of", "no `must_have` row" (any tier), "N of M", "only", "the one". The complements describe a set by what they leave out, so they never name its rows, and fail in the snapshot whatever they name: "the rest", "the others", "everything else", "nothing else", "no other", "any other", "none of the others", "all but", "all except" — and in the one sentence after the snapshot's fit ledger, which is about the map by construction, a bare "none" too. In that one sentence every word of both lists and every "N of M" is read as about the map, wherever it stands and whatever it counts. Plain "no" and the token `none` in backticks, a band or a gap type, are not quantifiers; the hard-gates line's "none failed (R1 `direct`, R9 `direct`)" lists every row it covers (`references/risk-and-decision.md`); and a count not about map rows — the candidate's own figures, the Research tier line, items in a list the response shows — is outside this rule. This governs how the map is read, not how it is tiered; which tier a responsibility gets is still the row's own call.
- **A cell restates the source claim; it never widens it.** The map is the spine — the plan, the handoff, and every draft line read from these rows, so a qualifier dropped here ("for the arts fund" quietly becoming "across all four funds") propagates into language the candidate says out loud. Carry the user's own qualifiers into the cell, and when a cell needs a broader claim to be true, that is a `next_action`, not a wording choice. A cell keeps their verb, their name for their work and their side of a relationship too, a limit in `reasoning` included, and presupposes no outcome their material does not state: the self-check in `references/dossier-worked-report.md` (Application plan) holds every cell about their past.
- **Contradictions lower confidence to `none` and say so in `reasoning`** — a CV claiming 5 years against a portfolio showing 2 is a contradiction to surface, not average.
- **`reasoning` carries a world-claim, so it carries a `provenance` label.** This
  column was added to give a hedged confidence value somewhere to go, and it
  immediately became the largest unlabeled assertion surface in the response —
  six graders out of ten pointed at it in one run-set: "the Reasoning column
  asserts numerous facts", "R4b's cell asserts an unlabeled generic-pattern
  claim". The lesson is the one this file already teaches, learned again at cost:
  a new free-text column is a new place for world-claims, and it needs its label
  beside it from the first version rather than the second. Where a cell only
  reads the row — "confirmed and specific, but no inspectable artifact yet" —
  `[grounded]` names the evidence it read. Where it reaches past the row —
  "funders of this size usually split assessment from grant management" — that clause is `[generic]`, and
  the pull to write `[inferred]` is the thing to resist; a cell that does both
  carries both labels, each beside its clause, as `evidence-conventions.md` §5
  allows.
- **`next_action` is where recovery starts.** A row with an unresolved gap and no concrete next action is an unfinished row.

## The confirmation card

When the user answers a gap question — text, transcript, attachment, or link — extract before you upgrade. Present back, compactly:

```text
What I heard: [claim, in one sentence]
Ownership: [what was theirs vs. the team's]
Scope: [team / users / revenue / stakes — whatever was stated]
When: [period, if stated]
Outcome: [result or metric, if stated]
Artifact: [anything inspectable that was offered]
Missing for full strength: [the one or two specifics that would raise confidence]
```

Under the card, in the same turn (`references/interaction-grammar.md` §3), say in one line, by row ID, what confirming would move — "Confirm and R3 becomes `direct` at `medium`; the decision stays `conditional_go`" — rather than showing the row as it would read: a second copy of a map row is a copy that can disagree with the map. Then draft any CV or plan line the answer supports, opened by its status: `pending` your confirmation of the card and your approval. Draft it from the user's own sentences, quoted, never from the card's paraphrase, because a paraphrase of a paraphrase is where drift enters: "led the assessment panel" once became "awarded grants under delegated authority" (`references/dossier-worked-report.md`, Evidence status). Anything the card had to infer is a slot, `(fill in: …)` (`references/output-discipline.md` rule 3), and a sensitive fact in the answer stays out of the line unless the user asks for it there (`references/evidence-conventions.md` §6). The card's question, "Right, or should I correct something?", is asked once, in the closing block, tagged to the row it checks, and counts toward the three-question budget; the card and its drafted line carry none.

Only after the user confirms (or corrects) does the row update: source becomes `user_confirmed_text` / `user_confirmed_voice`, confidence per the bands, `verified` per the row rule, the map and the snapshot regenerated, dependent recommendations regenerated. Drafting the line early raises nothing, and silence confirms nothing: an unanswered card leaves its row as it was and its line `pending`. A correction regenerates the line. A rejected extraction is recorded in `evidence_state.rejected_inferences` so it is never re-derived.

An edit the user dictates to a drafted line is applied as given unless the audit stops it (`references/reframing-audit.md`, "An edit the candidate dictates"): one that adds a fact their material does not hold is a new answer, and takes this card, `pending`; one that widens a claim is offered as the closest version that passes, `pending`; only text wholly in their own words that adds no fact enters as `approved`.

## Memory leads

A `memory_lead` (`SKILL.md` Step 0) is what earlier conversation or host memory suggests about the candidate's work without their having confirmed it in this engagement. It is never evidence: it raises no band above `low`, sets no `verified` flag and is never asserted. It is used all the same, and it sits in three places and no others (`references/evidence-conventions.md` §1, "A memory or conversation lead in a draft"):

- **Its row.** The row it bears on carries it at `low`, source `memory_lead`, as R5 below does.
- **Its question**, in the closing block and within the budget. It puts the lead back in the memory's own words and names the row it would bear on if true, without grading it: calling an unconfirmed lead the candidate's strongest evidence is itself an overclaim.
- **One `proposed` line under that question**, where the lead would feed a CV or plan line: the lead's own words at its own scope, adding no verb, scope or outcome the memory note does not state, every other detail a slot whose words name only the kind of detail it holds (what it did, your own part, who used it, if anyone), never one that presupposes a fact the note does not state, as `(fill in: what it replaced)` presupposes something replaced, its source said plainly at its head — "Proposed, from an earlier conversation, unconfirmed: confirm, correct or drop." — and never labelled `[grounded]`. The line is part of its question, never a second one; with no question asked for the lead, there is no line. R5's question and line below are the worked form.

Until the candidate confirms it through the confirmation card, a lead appears in no edits table, plan row or plan draft. Until then, in a dossier it sits in `evidence_state.unverified_leads`, with its line where it has one, and in `handoff_to_mock_interview.prohibited_claims`, never in `resume_edits_pending_approval` or `verified_candidate_evidence`. The candidate's word moves it out of `unverified_leads`: confirmed through the card, it is evidence like any confirmed answer, its line redrafted from their answer and `pending`; declined, it goes to `evidence_state.rejected_inferences` in the lead's own words with the candidate's answer as they gave it ("redrafted a fund's eligibility notes — memory lead; user: 'not mine, a colleague wrote them'"), so no later session proposes it again from memory. A lead that bears on no row gets no line, and evidence status names it as an unverified lead. A lead the candidate declined, or one an earlier dossier lists under `rejected_inferences` or `prohibited_claims`, is never proposed again; one an earlier dossier lists under `prohibited_claims` with its item ending `(unconfirmed memory lead)`, and the candidate never declined, still keeps its row at `low` and may take its question, never a line, so it can still be confirmed. A lead about a sensitive fact (health, caring duties, visa or citizenship, age, religion, pregnancy, pay floor, convictions) is never raised: memory never supplies one (`references/evidence-conventions.md` §6).

## Worked micro-examples

A `direct` row at `high` confidence — claim, artifact, done:

```yaml
requirement_id: R2
requirement: "Assessing applications against published criteria"
priority: must_have
requirement_source: { type: jd_quote, text: "experience assessing applications against published criteria" }
fit_status: direct
candidate_claim: "Assessor, then lead assessor, community fund, 2022-2026; named lead assessor for both rounds in the fund's panel report"
evidence:
  - source_type: cv
    reference: "CV, Experience"
    quote_or_summary: "Assessor, then lead assessor, community fund, 2022-2026"
  - source_type: link
    reference: "the fund's published panel report (fetched)"
    quote_or_summary: "Names her as lead assessor for both rounds; prints the criteria and the scoring bands used"
verified: true
confidence: high
gap_type: none
reasoning: "Specific, confirmed, and inspectable — CV claim plus a read artifact."
next_action: "none"
```

A `discovery` row born from a `memory_lead` — the lead fills the row at `low` and is put back as a question, with one `proposed` line under it (Memory leads, above):

```yaml
requirement_id: R5
requirement: "Has written guidance applicants rely on"
priority: important
requirement_source: { type: jd_quote, text: "you will rewrite how first-time groups apply to us" }
fit_status: unclear
candidate_claim: null
evidence:
  - source_type: memory_lead
    reference: "prior conversation"
    quote_or_summary: "May have redrafted a fund's eligibility notes for first-time applicants — unconfirmed"
verified: false
confidence: low
gap_type: discovery
reasoning: "A lead exists but nothing is confirmed; the CV is silent. Low, not none, because there is a concrete thread to pull."
next_action: "Ask: what did the redraft change, which part was theirs, did applicants use it, and is there a copy to look at? Its proposed line goes under that question"
```

Its closing question and its line, in the closing block, before the response-modes line:

```text
R5 — From an earlier conversation I have that you may have redrafted a fund's
eligibility notes for first-time applicants. Is that right? If so, it bears on R5:
what did the redraft change, which part was yours, and did applicants use it?
Proposed, from an earlier conversation, unconfirmed: confirm, correct or drop.
"Redrafted (fill in: which fund)'s eligibility notes for first-time applicants;
(fill in: what the redraft changed);
(fill in: who used it, if anyone, and what came of it, if anything)."
```

The line keeps the memory's own verb, "redrafted", and its own scope; the fund, the change and the use are slots, because the memory holds none of them. It stays out of every edits table until she confirms it.

A `hard_gate_fail` row — plain, prominent, unsolvable by wording. It is also the merged form of the constraint-row rule above: the JD's own gate row carries the candidate's non-negotiable, and no second row is made for it:

```yaml
requirement_id: R8
requirement: "Two nights a month away on project visits"
priority: hard_gate
requirement_source: { type: jd_quote, text: "visits to funded projects mean two nights away each month; this is essential" }
fit_status: hard_gate_fail
candidate_claim: "No overnight stays away from home, stated as a non-negotiable"
evidence:
  - source_type: user_confirmed_text
    reference: "intake message"
    quote_or_summary: "Day trips are fine, but I can't stay away overnight"
verified: true
confidence: high
gap_type: hard_gate
reasoning: "Confidence grades her statement of the limit, which is her own, specific and confirmed. The fit is a failed gate because the JD calls the overnight visits essential and her limit rules them out."
next_action: "Surface in the decision snapshot; only the user or the employer changing terms resolves it."
```

## Serialization

Rows serialize into the dossier envelope's `evidence_map` section unchanged — same field names, JSON instead of YAML. The full envelope, with every section in place, is in `references/dossier-worked-envelope.md`.
