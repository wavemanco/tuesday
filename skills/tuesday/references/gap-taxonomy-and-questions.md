# Gap taxonomy and recovery questions

## Contents

- Fit status and gap type
- Recovery patterns, per gap type
  - The reframing audit
- Selecting the next questions
- Response modes
- Worked discovery prompts

How this skill tells four situations apart and asks the questions that convert one into another. The vocabulary it uses is defined in `references/evidence-conventions.md`, the suite's canonical file mirrored verbatim into this skill; what follows is this skill's own method for applying it.

## Fit status and gap type

Per material requirement, `fit_status` is one of `direct`, `adjacent`, `unclear`,
`absent`, `hard_gate_fail`; when fit is not `direct`, the gap is classified as
`presentation`, `discovery`, `transferability`, `capability`, or `hard_gate`.

Both sets, and the definition of each gap type with its appropriate next action,
live in `references/evidence-conventions.md` §3 — the suite's canonical
vocabulary, mirrored verbatim into this skill. Read them there rather than from
memory. The taxonomy earns its complexity because "missing from the CV" is four
different situations wearing one costume, and only one of them is a real
capability problem.

Two classification disciplines keep the taxonomy honest:

- **Down-classify claims, not people.** `capability` means *no credible evidence after looking* — it is a statement about the evidence, reached only after discovery and transferability have been genuinely explored. Reaching it on a first pass, from a CV alone, is almost always premature; `discovery` or `unclear` is the honest first-pass call.
- **Never up-classify to flatter.** Adjacent work asserted as direct experience is exactly the inflation the truthfulness core forbids. `adjacent` with the limits named reads weaker and interviews stronger.

## Recovery patterns, per gap type

Each gap type has a distinct recovery move. Using the wrong one — asking a question where a proposal is due, proposing wording where the gap is real — wastes the turn.

**`presentation` → the repositioning proposal.** Not a question; the evidence already exists. Show the current framing and the proposed truthful reframing side by side, source-cited, and mark it `resume_edits_pending_approval`. The proposal may reorder their lines and surface what their material holds, in their words — it may never add a fact the evidence doesn't hold, and a heading, label or grouping their material does not have, put over their lines, adds one (the self-check in `references/dossier-worked-report.md`).

Run the reframing audit on the proposal before showing it.
### The reframing audit

Read `references/reframing-audit.md` — the suite's canonical audit, mirrored
verbatim into this skill — and run it over the proposal before showing it. Six
axes and five disciplines, covering every word proposed for the candidate to say,
write, or send: resume bullets, positioning advice, outreach phrasing, interview
framing. It is canonical rather than local because resume-tailor's whole output is
proposed language and job-underwriter's is partly so; one copy cannot drift from
the other if there is only one.

**`discovery` → the recall prompt.** The workhorse. Structure every important discovery prompt like this:

```text
Requirement: [exact JD requirement or a concise paraphrase]
Importance: [hard gate / must-have / important / preferred]

What I currently see:
[what the CV and existing evidence do and do not establish — one or two sentences]

Why this matters:
[how it affects eligibility, the decision, or application strategy]

Experience that may count:
- [JD-specific example 1]
- [JD-specific example 2]
- [JD-specific example 3]

Useful evidence to attach or link:
[specific artifact types: a launch plan, repo, review, deck, dashboard screenshot, brief]

Question:
[one focused question]

A `proposed` start to edit (two branches):
If yes: [a line to correct: their own part only as "my own part was (fill in: what you did yourself)"; anyone else involved as the occasion's subject or a slot of their own, never after an "I" or "we" verb; every other detail the candidate's material does not hold written as a (fill in: …) slot]
If not: [say so; nothing is claimed for this row]

Answer in text, paste a voice transcript, attach a document, drop a link, or say skip.
```

The "experience that may count" list is what makes recall work — people forget what they've done until an example shaped like their life jogs it. Make the examples specific to this JD and plausibly within this candidate's history, not generic career categories. Each is a kind of work that may count, as the worked rows below write them ("running a call co-funded with another trust"), never a line about something they did; where one names work their material describes, it keeps their word for that work and says "if any" of what came of it (the self-check in `references/dossier-worked-report.md`).

**A start to edit** is the shape of the line the answer would fill, so the candidate corrects a draft rather than writing from a blank page (`references/evidence-conventions.md` §3, "A `discovery` gap where the skill drafts language"). It is part of its question, never a second one: it carries no question mark, asks for no reply and adds nothing to the budget. Its rules:

1. Its fixed words name no event, role, ownership verb, scope, outcome or practice the candidate's material does not hold, and borrow none of the JD's vocabulary for their history. The one thing its fixed words may name beyond that material is the occasion its question (in the worksheet, its row) asks about, in general words and only in its first branch, as the worked G1's "agreed" does. No verb for their own part is fixed outside a sentence of theirs quoted whole (rule 2): that part is only "my own part was (fill in: what you did yourself)", as in G1 and G2, and no verb stands before a slot for what they did ("I brought (fill in: …)"), even beside that form. Outside a sentence of theirs quoted whole, no fixed verb has them as its subject, "I" or "we", even where its slot names only the people or practices involved: "I worked with (fill in: which organizations)" and "we ran (fill in: which practices)" each fix a verb for their part. Others involved are the subject of the occasion's verb, as G1's organizations are, or a slot of their own, "(fill in: who else was involved)". Inflation hides in the words a slot cannot reach.
2. Their own words stand in it only as a sentence of theirs quoted whole from the row the question cites (the fixed forms in `references/dossier-worked-report.md`). Every other detail (what, for whom, how many, what came of it) is a slot in the suite's one form, `(fill in: …)` (`references/output-discipline.md` rule 3), never a value, an estimate, a range or an example.
3. Its second branch says plainly that nothing like this may have happened, and that nothing is then claimed for the row.
4. A gate or constraint question carries none.
5. It lives only in the closing block, under its question, never in the queue row, which holds no question material. The one exception is the no-CV worksheet (`SKILL.md`'s input contract): each of its rows other than a gate or constraint row (rule 4) carries its start in the worksheet row itself, never in the gap queue. There it asks nothing and adds nothing to the budget: its second branch reads "If not: nothing is claimed for this row", never "say so"; rules 1 to 3, 6 and 7 hold for it, and a closing question about that row names the row rather than repeating its start. The closing block still asks at most three questions.
6. The reframing audit runs over its fixed words before it is shown.
7. It is marked `proposed` at its head, before its quoted words, as the worked starts below are (`references/reframing-audit.md`, "One status vocabulary"): its fixed words are the skill's framing, for the candidate to correct or drop, and it proposes no fact, since every fact in it is their own quoted words or a slot, and the occasion its first branch names is its question's condition, not a claim (rules 1 to 3). The line drafted from their answer is `pending`.

When the answer arrives, the line it supports is drafted in the same turn, under the confirmation card (`references/evidence-model.md`).

**`transferability` → the bridge case.** State three things together, always: the adjacent evidence (what genuinely carries over), the limit (what their material does *not* show), and the strengthener (the work sample, artifact, or framing that would narrow the limit). A bridge with no stated limit is inflation wearing a suit. All three are lines about the candidate and pass the self-check in `references/dossier-worked-report.md` wherever the bridge appears: the limit takes its fixed form there, needs no side and, where it names one, names theirs, and the strengthener says "if any" of an outcome their material does not hold.

**`capability` → the closure path.** Say it plainly, without cushioning it into vagueness: no credible direct or adjacent evidence exists. Then either name a realistic closure path (a course, a project, a scoped-down target role) or carry it as a material risk in the decision. No question, unless the user signals the classification might be wrong — then it's `discovery` again.

**`hard_gate` → the surfacing.** A plain statement in the decision snapshot. Ask a question only when the gate itself is genuinely uncertain ("the JD requires work authorization — what's your status?"), never as a workaround hunt, and never with a start to edit.

## Selecting the next questions

Rank every candidate question:

```text
priority = requirement_importance
         × uncertainty
         × expected_evidence_recovery_probability
         × decision_impact
         ÷ user_effort
```

Operational rules:

- **At most three questions per turn, counted across the whole message** — and fewer when fewer could change anything. Zero is correct when the decision is already stable: a decidable case does not earn an interview. The budget counts every question put to the user, wherever it sits. Recall-prompt rows in the gap queue carry no questions: the question each row implies is asked once, in the closing block, tagged to its row, and those make up the three. A queue that also carried its own questions would make a five-question turn out of two rows and a closing block of three, and it would put questions mid-message, which this skill's `closing_order` rules out. A start to edit, or a memory lead's `proposed` line, under a question is part of that question, not another.
- **Prefer questions that could move the decision status.** A question that only polishes an already-`direct` row loses to one that could resolve a must-have.
- **Never ask for what was already supplied, and never re-ask.** Silence and "skip" are answers: mark the gap unresolved (or `absent`, if the user says so) and proceed.
- **Research before asking.** Never ask the user what the public web knows.
- **Consent items ride, never drive.** The deep-research offer shares a message with real questions; it never costs its own round-trip.
- **Confidential work is answerable.** Offer the high-level path explicitly; record the answer with verifiability marked and confidence capped at `medium`.

## Response modes

Modes are prose offers in text hosts — "answer in text, paste a voice transcript, attach a document, drop a link, or say skip" — never bracketed pseudo-buttons, which promise interactivity a text host doesn't have. A pasted transcript is processed like any voice answer: extract the claims, run the confirmation card from `references/evidence-model.md` with the line the answer supports drafted under it in the same turn, and record as `user_confirmed_voice` once the user approves the extraction.

## Worked discovery prompts

A gap produces **two** things in two places, and keeping them apart is the whole
discipline: a **row** in the gap recovery queue, and a **question** in the closing
block. Both are rendered from the same envelope entry. They are split because a
queue that carried its own `Question:` line put questions fourth of nine sections
— failing `closing_order` in eight graded runs of fourteen — and created a second
question site in a message whose budget is counted across the whole message.

Worked, for a must-have the CV leaves unresolved:

**The row** — everything the reader needs to understand the gap:

| # | Gap (req) | Type | What I currently see | Why it matters | Experience that may count | Useful evidence | Provenance |
|---|---|---|---|---|---|---|---|
| G1 | Joint working with other funders (R2, must_have) | discovery | The CV establishes grant-making work, but not which partner organizations were involved, what decision authority was held, or who owned a joint call's launch | A must-have; resolving it likely moves the decision from `hold_pending_answers` to `conditional_go` | Running a call co-funded with another trust or a local council; bringing a funder, a council and community groups to one set of criteria — titles do not matter, the brokering does; agreeing a funding split or an eligibility rule the partners accepted | A partnership agreement, a joint-call timeline, a panel paper, or a programme brief | `[grounded]` CV silence on partnership scope; `[inferred]` that resolving it moves the status |

**The closing question** — in the closing block, tagged to its row, with its start
to edit under it and response modes as prose:

```text
G1 — Is there a fund or a round where two or more organizations had to agree one
decision and you took part? What was your own part, who was involved, and what happened?
If yes, a `proposed` start to correct: "In (fill in: which round),
(fill in: which organizations) agreed (fill in: what); my own part was
(fill in: what you did yourself); it ended with (fill in: what happened)."
If nothing like this happened, say so; nothing is claimed for R2.
Answer in text, paste a voice transcript, attach a document, drop a link, or say skip.
```

The question once asked whether she "personally brought" the organizations to one
decision, which puts a leadership verb in the skill's mouth before she has said a
word; the start's fixed words claim only that a decision was agreed, and her part
is a slot.

A second, for a gap where the distinction itself is the finding:

| # | Gap (req) | Type | What I currently see | Why it matters | Experience that may count | Useful evidence | Provenance |
|---|---|---|---|---|---|---|---|
| G2 | Production LLM experience (R3, must_have) | discovery | The CV mentions AI-related work but does not establish deployment to real users, evaluation, monitoring, or measurable outcomes | The distance between "prototype" and "production" is what interviews for this role probe, so which one is true decides the positioning | Designing prompts, agent workflows, RAG systems, evals or guardrails others used; managing quality, latency, reliability or cost trade-offs on a live system; running a pilot with real users, measuring outputs, handling failure modes | A repo, README, architecture diagram, eval sheet, demo, or launch note | `[grounded]` CV mentions AI work without deployment detail; `[generic]` that this role family probes the prototype-production line |

```text
G2 — Which parts of an AI system have you personally owned, did it reach users
beyond a private prototype, and how did you know whether it worked?
If there is one, a `proposed` start to correct: "On (fill in: which system), my own
part was (fill in: what you did yourself); its users were (fill in: who, and how
many); (fill in: how you judged whether it worked, if you did)."
If none of your AI work reached users beyond a private prototype, say so; nothing is
claimed for R3 beyond what the CV shows.
Answer in text, paste a voice transcript, attach a document, drop a link, or say skip.
```

Where G2's is the last question, the response ends one line later — the watch-out
line, `closing_order`'s last item, copied exactly from SKILL.md:

```text
Answer in text, paste a voice transcript, attach a document, drop a link, or say skip.

**Watch-out:** A summary line here can contradict the evidence table — before you act on a count, an "only" or an all-clear, check it against the table's rows.
```

Note what the `Provenance` cell does in both rows. "Why it matters" is where this
section's world-claims live — a claim about what interviews probe, or about what
would move a decision — and they read as findings when they are patterns. Two
labels in one cell is correct here and is not a compound enum value: the cell is
free text describing a row with more than one derived claim in it.
