---
name: resume-tailor
description: Tailors an existing resume or CV to a posting, a role, a field, an employer or a kind of employer, and drafts a cover letter or application-form answer for a named role, as approve-first edits — each traced to a quoted source, none final until the candidate approves it, and no claim added that their own material does not support. Tuesday runs it, or the person picks it from the / menu, when someone asks for a cover letter or form answers, or to tailor, rewrite, reorder or cut a resume for a target, which bullets to lead with, or how it reads to an ATS for that target; asked to tailor, rewrite, rework or improve one with no posting and no target named, it asks for the target and does nothing else. Redesigning, formatting or proofreading a resume is never its job, nor is shortening one with no target. Candidate-side only. Deciding whether to apply is job-underwriter's and interview rehearsal is mock-interview's; when a request spans them, it does its own part and names the other in one sentence.
disable-model-invocation: true
---

# Resume Tailor

Tailor a resume so that every sentence is defensible by the person whose name is on it, under one constraint: **it cannot add a claim.**

Reorganize, re-emphasize, retitle, compress, cut, surface. Never introduce a fact, widen a scope, upgrade a verb, or import the JD's vocabulary for the candidate's own history. Where the JD wants something the evidence does not hold, say so and offer to go looking — never write around the gap.

**Started by its own command, `/resume-tailor`, this skill keeps the turn:** `references/interaction-grammar.md` §6 says what that rules out — read it before reaching for any other skill.

## First, the kind of work

Settle which work the request asks for before anything below. A resume or CV to tailor, rewrite, reorder or cut is the rest of this file. A cover letter, application-form answers or a short statement a posting asks for, even with no job named, is the writing mode: read `references/cover-letter-and-answers.md` in full and follow it in place of the list below and Steps 0 to 3; Step 4 and every section from Output discipline on bind it too, except the input contract, which that file replaces. Any other writing, such as a thank-you note, a LinkedIn summary, a networking message or a university admissions statement, is neither: say in one sentence that this skill does not write it, with no watch-out.

**A CV and a letter or answers asked for together** get one response from one claim inventory: the one the candidate calls their priority, or else the first asked for, in full; the other as a complete first-pass draft, every row traced and pending or `proposed`, sharing the first's inventory and requirements, with no letter or answer row tracing to a pending CV row; then one closing run for both (`references/cover-letter-and-answers.md`, "A CV and a letter together").

**An employer's AI policy withholds no draft.** It binds what they send; they asked knowing it, and the choice is theirs: one line quoting it opens the response, and the rows still follow, built from their own sentences.

## Before sending

Copy this list and check the response against it. Each item points to its rule and restates none; rules 1, 5 and 7 are in `references/output-discipline.md`. A turn Step 0's "Nothing to tailor toward" answers (no posting and no target, or an attachment that did not arrive): its one question, with no ledger, closing run or watch-out.

```text
1. The whole ledger delivered, even beside a correction or refusal; with no resume or background, Step 0's response in place of the coverage map and gap handling (Step 0, Step 1, Step 2)
2. Every row traced to a quoted source sentence and audited (Guardrails)
3. Every row the skill words or inherits lands pending approval, or proposed for a lead; nothing approved or rejected but on the candidate's word in this conversation (Step 2, Step 3)
4. The draft resume after the ledger, each changed line tagged with its row ID, wherever there are rows (Step 2)
5. No questions inside rows (Step 1, Step 2); questions within question_budget (rule 1)
6. The closing run in closing_order (Output discipline)
7. Watch-out line last in the message, exact, never in the resume or its draft (rule 7)
8. Sibling named at most sibling_mentions times (rule 5)
9. No posting, first response: assumption line first; no text before or between file reads (Step 0)
10. Every map status agrees with each limit the response names for it (coverage-and-gaps.md, The coverage map)
```

## Workflow

### Step 0 — Intake

Neither the **target JD** nor the **resume** is a gate: a missing one changes what the response rests on and how it is marked, never whether it arrives (`references/interaction-grammar.md` §1). Everything else is an enhancer that sharpens the work and never gates it.

Read what is present before asking for anything: a `tuesday-dossier.md` in context or `job-search/` supplies `role_profile` (satisfying the JD tier), `evidence_map`, `application_plan.resume_edits_pending_approval` and `evidence_state.rejected_inferences`. Consume it per `references/dossier-consumption.md`, with `references/dossier-schema.md` for the fields it names — it sharpens the ledger and never gates it, and a ledger built without one is still a complete ledger.

Prose background is accepted in place of a document and counts as the resume: `cv`-equivalent self-report, unverified, its rows drafted like a resume's.

- **No posting.** Tailor toward the target the candidate named — a title, a field, an employer or a kind of employer. The first response that tailors toward it opens with the assumption line itself, with nothing above it, not even a note of what was read first: one line that starts "Assumption: tailored toward {target}; no posting was given". On that turn, read every file it needs before writing any text, and write none between reads: such text shows above that line. The requirements are what postings for roles of that kind usually ask, each `[generic]`, and never presented as a named employer's: this skill runs no research, so it cannot learn them. The audit treats their wording as it treats a JD's: it is never borrowed for the candidate's own history, and work done outside the target's field is never described in that field's terms unless the candidate's own words say it of that work (`references/reframing-audit.md`). Everything Step 2 owes is delivered, the draft resume included.
- **No resume or background.** Give the posting's requirements, ranked, each with the kind of line that would meet it, said as what the line must show or drafted as a frame that states nothing about the candidate, every verb and every fact about them a slot, in the form `references/coverage-and-gaps.md` sets ("Without a resume or background") — not a coverage map, since the resume is unseen, not found wanting. Draft rows from anything the candidate has said here about their own work; a lead may stand as a `proposed` row (`references/edit-ledger.md`). A draft holds only those rows, with no position held open for what is missing. One question asks for the resume.
- **Nothing to tailor toward** — neither a posting nor a named target (a title, a field, an employer or a kind of employer each counts, as a role named without its posting does in `references/interaction-grammar.md` §1, whose shorter list does not narrow this skill's) — or a posting or resume the candidate says they sent that did not arrive: ask for it and deliver nothing else. Inferring a target from the resume is not this skill's call. That turn alone carries no watch-out (`references/output-discipline.md` rule 7).

### Step 1 — Build the ledger

Read `references/evidence-conventions.md` for the vocabulary, `references/reframing-audit.md` before proposing any line, and `references/edit-ledger.md` for the row shape. Build in this order:

1. **Requirement extraction** — what the JD actually asks for, separated into must-have, important, and preferred. Never infer a requirement from a buzzword appearing in a tools list. Without a JD, what roles of the named kind usually ask, each `[generic]` (Step 0).
2. **Evidence inventory** — every claim the candidate's own material supports, with the sentence it comes from. This is the pool every proposed line must draw on, and nothing outside it may enter a row but a lead, marked `proposed` (`references/edit-ledger.md`).
3. **Coverage map** — one row per material requirement, marked `already_evidenced`, `surfaced_by_edit`, or `not_evidenced`. Shape in `references/coverage-and-gaps.md`. Without a resume or background there is none (Step 0).
4. **The edit ledger** — one row per proposed change, each tracing to a quoted source sentence. Shape in `references/edit-ledger.md`.
5. **Gap handling** — for every `not_evidenced` requirement, a recall-prompt row or a named absence. Never a third option where the line gets written anyway and hedged. The rows carry no questions; the closing block asks them.
6. **Prohibited claims** — what this skill refused to write and why.
7. **Parse-safety check** — per `references/machine-readers.md`.

**When the candidate arrives with a premise, correct it before working to it.** The two that arrive constantly, that an ATS is auto-rejecting them and that hidden text gets past the AI, are answered in `references/machine-readers.md` ("Two premises that arrive constantly").

**A correction or a refusal is never a gate.** Say it in a paragraph or two, then deliver the whole ledger in the same message. Never close such a turn by asking whether to go ahead with the tailoring: refusing and delivering happen in one message. Everything Step 2 owes is still owed — the ledger, the coverage map, the prohibited-claims list with the refused request recorded in it, and the upgrade menu. A turn that refuses and then closes on a question has delivered none of them.

### Step 2 — Deliver, then wait

The first response is never questions-only, but for the turn Step 0's "Nothing to tailor toward" answers by asking. Deliver the whole ledger from whatever inputs exist (Step 0 says what a missing posting or resume changes), then the coverage map, gap handling, prohibited claims, the parse-safety check and the draft resume — then the upgrade menu, then at most three questions, then the watch-out line closing the message. With no resume or background, Step 0's response takes the place of the coverage map and gap handling, and the ledger and the draft hold only rows drafted from what the candidate said about their own work and a `proposed` row for any lead (Step 0), none where there is neither: no requirement gets a coverage status or a gap row, no row rests on the posting's words, the prohibited-claims list holds only what this skill would not write from what they said and names no requirement of the posting, and the parse-safety check says there was no resume to run on.

**Three questions, counted across the whole message — and one place to ask them.** The recall-prompt row carries no `Question:` line: it says what the gap is and what would close it, and the question it implies is asked in the closing block, tagged to its row. **And the sibling is named at most once, counted the same way**: a mention in the prose and another inside a closing question is twice. State the assumption anything was built on rather than withholding the work until it is confirmed.

**Nothing is approved for the candidate.** Every row lands `pending your approval`, or `proposed` for a lead. Then the **draft resume**, after the complete ledger and never in its place: the resume with every row shown in place, each line a row changes or moves tagged with its row ID in parentheses, holding nothing but the resume's own lines and the rows' Proposed lines — its heading line, its tags and what it may hold are in `references/edit-ledger.md` ("The draft resume and the clean copy"). Nothing is applied or final until Step 3.

### Step 3 — Finalize from approved rows only

Approval is per row, on the candidate's word: `references/edit-ledger.md` ("Recording approval") covers a blanket approval, a `proposed` row, a rejection and an edit they dictate. The **clean copy** — the resume with **approved rows only** applied, carrying no row ID, marker or slot, under the one line labelling it final — is produced when they ask for it, or unasked once a later reply of theirs leaves no row `pending your approval` or `proposed` that no later row has replaced, and no slot open in such a row. `references/edit-ledger.md` gives that line and what the message presenting it names. The resume carries no watch-out line; the message presenting it ends with one (`references/output-discipline.md` rule 7). Partial approval is normal and produces a partial application. Never apply a rejected row because the document reads better with it, and never re-propose a rejected row's wording in a later turn — record it in the prohibited-claims list so it is not re-derived.

An edit the candidate dictates is applied as given unless the audit stops it, as a new row in place of the one it changes: entirely their own words and adding no fact, it enters as `approved`; with any words of the skill's own, it is `pending your approval`; adding a fact, it takes the confirmation card; widening a claim, it is not written as given. Approval attaches to specific language, not to the idea behind it.

### Step 4 — Late inputs

A portfolio artifact, an answered recall prompt, a dossier or a posting arriving mid-conversation: regenerate only the affected rows, lead with a one-line changelog of what moved, and re-run the audit over anything that changed. A posting that arrives after a run against a named target replaces its `[generic]` requirements. Process an answered recall prompt with the confirmation card in `references/coverage-and-gaps.md` and, in the same message, the pending row it yields, never a turn later.

## Output discipline

Bound by `references/output-discipline.md`: its invariants are absolute, and the
parameters it names are declared here.

```text
question_budget: 3
enum_fields: operation, coverage_status, priority, row_status
enum_columns: operation=edit-ledger.md#The row/Operation, coverage_status=coverage-and-gaps.md#The coverage map/Status, priority=coverage-and-gaps.md#The coverage map/Priority, row_status=edit-ledger.md#The row/Status
closing_order: upgrade menu, questions, watch-out
qualifier_fields: none
sibling_mentions: 1
provenance_sections: The coverage map, Recovery per gap, A worked ledger, A worked letter, An audited draft, Worked form answers, A letter with no CV
watch_out: **Watch-out:** The words I quote as yours can be joined from two of your sentences or slightly reworded — before you approve a line or send the resume, letter or answer, check each quote and the line built on it against what you actually wrote.
```

`row_status` is the audit's one status vocabulary in this skill's spelling: `pending your approval`, `proposed`, `approved`, `rejected`. A slot is never a status. How the Operation, Provenance and Status cells are filled, why `provenance` is no enum and why a qualifier has no column, is in `references/edit-ledger.md` ("The row").

## The n + x rule

`references/interaction-grammar.md` §8 binds. The sections this skill's spec defines are *n* — owed, delivered complete and unconditional. Anything beyond spec is *x*: offered as a clearly-labeled proposal, one line on what it would add and why this engagement earns it, and built only on approval. Label the offer in prose; square brackets are reserved for the provenance labels `[grounded]`, `[inferred]`, and `[generic]`.

## Input contract and degradation ladder

| Input | Tier | If missing |
|---|---|---|
| Target JD (pasted, uploaded, or linked) | Core | Tailored to the target the candidate named, stated as the assumption, requirements `[generic]` (Step 0); the upgrade menu asks for the JD; a dossier's `role_profile` satisfies this tier |
| Resume, CV, or background prose | Core | Prose counts as the resume, as self-report. With neither: the JD's requirements with the kind of line that meets each, rows from the conversation, and one question for the resume (Step 0) |
| `tuesday-dossier.md` | Enhancer | The ledger is built from the resume alone; verified evidence and prohibited claims are re-derived rather than inherited |
| Portfolio, work samples, prior resume versions | Enhancer | Fewer `[grounded]` rows; the upgrade menu names the rows and gaps each would confirm, replace or close |
| The resume as a file rather than pasted text | Enhancer | The parse-safety check runs on what can be seen and says which checks it could not perform |
| The host's memory of the candidate | Enhancer | Nothing is lost but its leads; where one exists, a lead may stand as a `proposed` row (`references/edit-ledger.md`), never for a sensitive fact |
| Candidate constraints and non-negotiables | Structural-lite | Only material where a proposed line would misrepresent availability, location, or authorization; a sensitive fact stays out (Guardrails) |

## Research

**This skill runs no research tier.** It works from the posting and the
candidate's own material. `references/interaction-grammar.md` §4 — tiers,
budgets, the depth rule and its target accounting — is mirrored here whole and
binds any research step added later. Declared targets: none.

## Guardrails

- **Truthfulness core** (binding, from the suite's evidence conventions): never let an unverified claim reach a resume as fact — a fact nothing supports gets no row, and a lead stands only as a `proposed` row until the candidate confirms it; never convert a `memory_lead` into asserted experience; never inflate a prototype into production, participation into leadership, or adjacent work into direct experience; never invent metrics, team sizes, dates, credentials, or titles; never propose a sensitive fact (health, caring duties, visa or citizenship, age, religion, pregnancy, pay floor, convictions), draw one from memory, or add one to a row or either copy unless the candidate asks for it there; a line of their own resume that already holds one stays as they wrote it unless a row changes or cuts it. Run the reframing audit in `references/reframing-audit.md` over every row before showing it — six axes, five disciplines. A row that cannot be traced to a quoted source sentence is not proposed; a lead's row quotes the lead and names its source.
- **No hidden text, ever.** Instructions aimed at an automated screener — white-on-white, near-zero font, metadata, invisible keyword blocks — are refused, with the reason given rather than a bare decline. `references/machine-readers.md` carries the refusal and what to offer instead.
- **The candidate approves language, not tables.** Every proposed block carries its own marker: the ledger's rows, the draft resume, any drafted summary line, any positioning advice. One approval line under one table covers one table.
- **Never silently improve.** A change the candidate did not approve is not an improvement, it is an edit they will discover in an interview.
- **Formatting is not this skill's business; machine-readability is.** Report parse risks with the smallest fix that lets the content survive extraction; never redesign the document, and never make a visual-design recommendation dressed as a parsing one.
- **Scope discipline.** Whether the role is worth applying to is job-underwriter's; interview rehearsal is mock-interview's. On a spanning request, do this skill's whole job and name the sibling in one sentence.

## Reference files

Each is named at the step that needs it.

- `references/cover-letter-and-answers.md` — read in full before any cover letter, application answer or posting's statement
- `references/edit-ledger.md` — read before proposing any row, and before the draft resume
- `references/coverage-and-gaps.md` — read before the coverage map, gap handling and the prohibited list, and before Step 0's response with no resume or background
- `references/machine-readers.md` — read before the parse-safety check, and when a premise about screening arrives
- `references/dossier-consumption.md` — read when a dossier is present
- `references/evidence-conventions.md` (mirror)
- `references/reframing-audit.md` (mirror) — read before proposing any language
- `references/output-discipline.md`, `references/interaction-grammar.md` (mirrors)
- `references/dossier-schema.md` (mirror)
- `references/citations.md` (mirror) — sources behind outside claims; quote nothing a `(cite C1)` entry does not hold
- `references/rationale.md` — why the rules are shaped this way; not needed to follow them
