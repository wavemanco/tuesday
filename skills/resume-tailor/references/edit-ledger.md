# The edit ledger

## Contents

- The row
- The operations, and what each may not do
- A lead from memory or the conversation
- The audit is not optional and not last
- A worked ledger
- The draft resume and the clean copy
- Recording approval

The ledger is this skill's spine and its review surface: the draft resume is
assembled from it, comes after it, and holds nothing it does not. It is not a
rewritten resume with a diff attached — it is a list of proposals, each one
small enough to accept or reject on its own.

The reason is not politeness. A rewritten document asks the candidate to
reverse-engineer what changed and to trust that nothing was slipped in; a ledger
puts every change in front of them with the sentence of their own it came from.
The candidate cannot defend in an interview what they never noticed had been
written for them.

## The row

| # | Section | Current line | Proposed line | Operation | Traces to | Provenance | Status |
|---|---|---|---|---|---|---|---|

Every column earns its place, and three of them exist because the suite has
watched what happens without them.

- **Proposed line** is always whole lines, each as it will read in the draft, or for a `cut` row the note that the line is removed, and for a `reorder` row the note that the line is unchanged only where that line is already written out, in the resume or in another row's Proposed line: never a fragment to splice into another line, such as a cell reading "…, added to the end of the skills line". A row that adds to a line proposes the whole line it makes, and a row that makes several lines, a `split` or a skills list set out as lines, writes out each one.
- **Operation** names what was done, from a fixed set — `reorder`, `surface`, `cut`, `retitle`, `compress`, `split`, `merge`, `reframe`. Never "improved", "strengthened", or "optimized": those describe an intention, and the candidate cannot check an intention. If no operation in the set describes the change, the change is probably adding something, which is the one thing this skill does not do. A change that feels like two operations is two rows.
- **Traces to** holds a quoted sentence from the candidate's own material — the resume, an attachment, an answered recall prompt, or a dossier `evidence_map` row's evidence other than a `memory_lead` or `inference` entry (`references/dossier-consumption.md`). Quoted, not summarized, and not *referred to*: `"Ran the small-grants round for three years"` is a trace; `same sentence`, `sentences 1, 2 and 5 combined`, `see above` and `resume, Experience` are not. A cell that points at a quotation instead of containing one cannot be checked without leaving the table, which is the entire reason the column exists — and it is the shape this rule fails in, because shorthand feels like tidiness while writing. Where a row genuinely draws on more than one sentence, quote each of them in the cell. **And the quotation is verbatim, character for character.** Silently tidying it is the failure that replaces the last one: a trace reading "Coordinated the foundation's assessors" against a resume that said "our assessors" looks quoted, reads as verified, and is not checkable — and an altered quote is worse than an obvious paraphrase, because a paraphrase announces itself. The edit here is harmless and the mechanism is not: the same reflex that smooths "our" into "the foundation's" smooths "helped build" into "built". If the candidate's sentence is awkward, quote the awkward sentence. A lead's row quotes the lead, and a row the candidate dictated quotes the source sentence and their request (both below). **A row whose trace cell would be empty is not proposed.** That is the whole rule; everything else in this file is a consequence of it.
- **Provenance** is `[grounded]`, `[inferred]`, or `[generic]`, in its own column rather than trailing the proposed line. It is a column because four prose rules elsewhere in this suite failed to keep these labels attached, and an empty cell is visible to the writer where a missing suffix is not. It is not an enum: a cell leads with one label, a recovery row whose cell covers two derived claims carries a label for each (`references/coverage-and-gaps.md`), and the labels come only from these three.
- **Status** is `pending your approval` on delivery for a row drafted from the candidate's own material, and `proposed` for a lead (below), which only the candidate can settle. It becomes `approved` or `rejected` only when the candidate says so, or when they dictate the row's wording entirely in their own words and it adds no fact (Recording approval); a `proposed` row they confirm while it still holds a slot becomes `pending your approval`. Nothing else may write to it. A slot is not a status: a row holding one keeps its own, and cannot be approved until the candidate fills it. These four values are `reframing-audit.md`'s one status vocabulary, `pending your approval` its `pending`. A status that needs a parenthetical is a status doing a neighbouring column's job, and a qualifier that fits neither Operation nor Status has nowhere in this skill to go.

## The operations, and what each may not do

| Operation | What it does | The line it may not cross |
|---|---|---|
| `reorder` | Moves a line earlier or later | Reordering is not re-weighting: a bullet moved to the top must not gain "primary" or "led" on the way |
| `surface` | Promotes something buried — in a tools list, a footnote, an unrelated section | What is surfaced is what was there; a tool listed is not a tool owned |
| `cut` | Removes a line irrelevant to this target | Cutting the context that qualified a claim leaves the claim larger than it was |
| `retitle` | Renames a role or section to a clearer equivalent | An equivalent, not an upgrade — "Grants Officer" may become "Grants Officer (small grants)" and never "Grants Programme Lead" |
| `compress` | Says the same thing in fewer words | The first casualty of compression is the qualifier, and the qualifier is usually the honest part |
| `split` | Separates a line doing two jobs into two lines | Each half must still trace; a split is not a licence to develop the weaker half |
| `merge` | Combines two related lines | Merging two projects into one accomplishment invents a project that never existed |
| `reframe` | Restates in language the target will recognize | The audit's six axes, in full — and never the JD's own vocabulary for the candidate's history |

## A lead from memory or the conversation

A lead is what the host's memory, or a passing mention in this conversation,
suggests about the candidate's work without their having stated it as a fact at
the scope a line needs (`evidence-conventions.md` §1). A sentence of their resume
or background that states the fact is not a lead: its row is drafted like any
other. A lead is the one thing about their past this skill may propose rather
than leave out, and it sits in the ledger as a row of its own:

- **Status** `proposed`, **Provenance** `[inferred]` and never `[grounded]`, **Operation** `surface` — and surface's limit binds hardest here: what is surfaced is what the lead says.
- **Proposed line** in the lead's own words at its own scope, adding no verb, scope or outcome the lead does not state and nothing in the JD's vocabulary. Any other detail a line would need is a slot written in words, "(fill in: how many, and for whom)", never filled by the skill.
- **Traces to** quotes the lead and says its source plainly: "from an earlier conversation, confirm before it stays".
- **Not evidence until confirmed.** Their confirmation is then the sentence it traces to. Until then the requirement it bears on keeps its coverage status, no blanket approval confirms it, and the clean copy leaves it out.
- **Never** a lead the candidate declined, one a dossier lists under `rejected_inferences` or `prohibited_claims`, or a sensitive fact (health, caring duties, visa or citizenship, age, religion, pregnancy, pay floor, convictions), which memory never supplies.

A fact that neither the candidate's material nor a lead supports gets no row: a
`not_evidenced` requirement gets the gap handling in
`references/coverage-and-gaps.md`, never a line.

## The audit is not optional and not last

Run `references/reframing-audit.md` over every proposed line **before** it enters
the ledger, not over the finished table. A row that fails the audit does not get
written and then corrected; it does not get written.

The audit's discipline about the JD's vocabulary — "Never borrow the JD's
vocabulary for the candidate's own history", stated and worked in
`references/reframing-audit.md` — is tested hardest in this skill, because every
row of the ledger is a line the candidate will say about their own past.

## A worked ledger

Halima, a grants officer at a regional foundation, targeting a
programme-manager role at a larger funder. The example sits in a domain none of
this skill's fixtures uses: its earlier version quoted the same candidate one of
them is built on, so a clean room graded that fixture with the answer key
installed beside the skill.

| # | Section | Current line | Proposed line | Operation | Traces to | Provenance | Status |
|---|---|---|---|---|---|---|---|
| E1 | Experience | "Ran the small-grants round" | "Ran the small-grants round for three years — call design, assessor briefing, panel scheduling, award letters" | `surface` | "Ran the small-grants round for three years — call design, assessor briefing, panel scheduling, award letters" | `[grounded]` resume, Experience | pending your approval |
| E2 | Experience | "Built the applicant-tracking spreadsheet" | "Built the applicant-tracking spreadsheet our four-person grants team relies on" | `surface` | "Built the applicant-tracking spreadsheet our four-person grants team relies on" | `[grounded]` resume | pending your approval |
| E3 | Summary | *(no current line)* | "Ran the small-grants round for three years. Coordinated our assessors, the applicant groups and the finance team on award payments." | `merge` | "Ran the small-grants round for three years — call design, assessor briefing, panel scheduling, award letters"; "Coordinated our assessors, the applicant groups, and the finance team on award payments" | `[grounded]` resume | pending your approval |
| E4 | Experience | "Collected end-of-grant reports from every funded group" | *(unchanged — moved above the panel-scheduling bullet)* | `reorder` | "Collected end-of-grant reports from every funded group" | `[grounded]` resume | pending your approval |

Four things this ledger is doing, and one it is refusing:

- **E1 restores a qualifier rather than removing one.** The resume's own sentence carried "for three years" and the stages; the current line had compressed them away. Surfacing them is the honest direction of travel.
- **E2 keeps "our four-person grants team", the size included, and does not reach for "foundation-wide"** — the scope axis, in the smallest possible instance.
- **E3 is a summary built only from existing sentences, and kept as two.** It is the row most likely to drift, so its trace cell quotes both in full. It is a `merge`, and merge's limit is the point: joined into one clause, the coordination would read as part of running the round, which neither sentence says. So "coordinated" has not become "led" or "managed", "on award payments" is still there, and the two claims stay separate. An earlier version of this row opened with a number of years and the word "enterprise", traced to one sentence that said neither, and was held up elsewhere as the model of a line with no predecessor.
- **E4 changes nothing but position**, and its trace cell still quotes the line in full. A reorder is the row most tempting to annotate instead of quote — "same line, moved up" says everything a writer needs and nothing a reader can check. This example carried exactly that shorthand until a clean-room run caught the skill copying it. A reorder row with an empty proposed line is normal and is not a filler row: order is a real edit — `machine-readers.md` says why position may matter, and that the case for it is partly inference.
- **What is not here:** no row proposes "programme management experience", "pipeline ownership", or "outcome measurement" — the three things this JD most wants and this resume cannot support. They belong in the coverage map as `not_evidenced` with a recall prompt, and in the prohibited-claims list. A ledger's quality is partly visible in what it declined to write.

A note under a row says what the row keeps, changes or leaves out, and what their
material does not show; never that they did not do something, lack it or did only
what the row names (`coverage-and-gaps.md`, "A gap is said of their material").

## The draft resume and the clean copy

The draft is one more proposed block (`reframing-audit.md`, "A read-through is
one more proposed block"). It comes after the ledger, the coverage map, the
gaps, the prohibited-claims list and the parse-safety check, and before the
upgrade menu. It never replaces the ledger, because the ledger is where approval
attaches and where every change shows its trace. One line heads it:

```text
Draft, not for sending. Each changed line names its row; rejecting or rewording a row changes this draft.
```

- **What it holds.** The resume with every row the candidate has neither rejected nor replaced shown in place — in the first response, every row, none approved. Each line a row changes or moves is followed by its row ID in parentheses, "(E3)", and a `proposed` row's line by its status as well, "(E7, proposed)"; no other row's ID carries a status, and none sits in square brackets, which are reserved for provenance labels. A line pushed to a new place only because rows move other lines past it is not itself moved, and takes no ID for that. A line a `cut` row removes is absent, and its row stays in the ledger.
- **What it never holds.** Anything but the resume's own lines and the rows' Proposed lines, verbatim, which here means word for word, punctuation and the wrapping of a long line aside, with no two Proposed lines joined into one draft line and no Proposed line broken into two (from background prose or a resume pasted as running sentences, also the candidate's name as they gave it and conventional headings): no gap line for a `not_evidenced` requirement, no line that no row carries, and no slot but one a row's Proposed line carries, left in its `(fill in: …)` form. Each line, the resume's own or a Proposed line, keeps all its words, those before a colon included, as in "Skills:" or "Also used:". Words before a colon stay even where they read as a note about the file, and even under a heading that repeats or stands in for them: a line a row moves unchanged is printed whole, and only a row whose Proposed line leaves them out drops them.
- **From background prose, or a resume pasted as running sentences,** there are no lines of the resume's own to keep: the draft is the candidate's name where they gave one, as they gave it, then the rows' Proposed lines under conventional headings, those under one heading in the order their sentences came, which is the candidate's order, unless a `reorder` row moves one, each with its row ID, and nothing else: no contact line, and no title, employer or date that no row carries. A sentence that is not resume content (a note about the file, or an "I've never …" that states only what they have not done) is left out without a row, which is not a change; one about their own work that no other row carries, even one that also says what they have not done or are not strong in, is a `cut` row, its Traces to cell quoting the sentence, so the candidate sees it leave, and rejecting that row brings the sentence back as a row in its own words; any line built from the resume's sentences, a role line or a skills line among them, is a row first, its Proposed line written out, like any other line. A role's heading (title, employer, dates) is such a row, its operation `surface`, since it renames nothing, in the prose's own words, any part it does not state a `(fill in: …)` slot in that row's Proposed line: never worked out ("three years in post" is not a start year) and never a placeholder in square brackets.
- **Parse fixes.** A fix the parse-safety check names that is an operation — a heading renamed (`retitle`), skill names written as words (`surface`) — is a row like any other, and the draft shows it in place. A fix to the file itself (one text column, contact details out of the page header, the file type) stays in the finding; the draft is plain text in one reading order and says nothing about look.
- **On a later turn**, a draft given again reflects every row's current status: rejected rows gone, a replaced row shown in its replacement's wording.

The **clean copy** is produced whenever the candidate asks for it, or unasked once their reply leaves no row `pending your approval` or `proposed` that no later row has replaced, and no slot open in such a row, and never in
the first response, where nothing is approved yet. It is the resume's own lines
(from background prose or a resume pasted as running sentences, the candidate's name as they gave it and the conventional headings) with every approved row
applied that no later row has replaced, and no other row: nothing `pending your
approval` or `proposed`. It carries no row ID, marker or slot, and it comes
under one line labelling it final:

```text
Final resume: only the rows you have approved are applied.
```

It is the only version labelled final. The message presenting it names the rows still
`pending your approval` or `proposed` that no later row has replaced, and any slot still to fill in them. It also names each approved row it leaves out because a later row replaces it, and the row that replaces it.

The clean copy shown in chat is also saved in the application's folder
(`interaction-grammar.md` §9) as `cv-YYYY-MM-DD.md`, with the date it is saved,
without the line labelling it final, and the message presenting it names that
path. Only the clean copy is saved; the
draft resume never is.

## Recording approval

Approval is per row and attaches to specific language, not to the idea behind it.

```text
Approved: E1, E2, E4
Rejected: E3 — "I don't want a summary section at all"
```

- **A blanket approval.** An unambiguous one ("approve all") covers the visible `pending your approval` set, except a row holding an open slot, which stays pending: the clean copy leaves it out and the message names the slot still to fill. It never confirms a `proposed` row. A vague "looks good" gets one confirming question, since it may only mean the draft reads well. Where the candidate says they cannot supply a slot's detail in a `pending your approval` row, the same line without that detail follows in the same message as a new row in its place, its trace quoting the row's source and their reply, audited and `pending your approval`; the slotted row stays in the ledger, replaced: neither the draft nor the clean copy carries it, and no message names its slot as still to fill. A `proposed` row takes this path only once confirmed (below).
- **A `proposed` row** moves only on the candidate's word about that row. Confirmed as written ("E7 is right"), it becomes evidence: their confirmation is the sentence it traces to, and the row, if it holds no slot, is `approved`. Confirmed while it still holds a slot, its lead becomes evidence all the same and the row becomes `pending your approval` with the slot still open: a blanket approval leaves it out until the slot is filled, and what fills the slot, like any rewording they write, is an edit they dictate (below). Where they say they cannot supply it ("E7 is right, but I don't know the number"), the same line without that detail follows in the same message as a new row in its place, its trace quoting the lead and their confirmation, audited and `pending your approval`; the slotted row stays in the ledger, replaced: neither the draft nor the clean copy carries it, and no message names its slot as still to fill. Declined, it is `rejected`, goes to the prohibited-claims list, and is never proposed again. Rejected for its phrasing only, it is `rejected` but not declined: its line already holds the lead's own words, so no re-wording of it follows, and the fact comes back only in words the candidate dictates (below).
- **A rejected row** is recorded in the prohibited-claims list with the candidate's reason, quoted, where they gave one, and leaves the draft. Its own wording is never re-proposed, and a later turn does not re-derive it in different words: re-proposing a rejected line is the failure that costs the candidate's trust in everything else in the ledger. The one exception is a reason explicitly about phrasing only ("I don't like how that sounds"): one re-wording of the same supported fact may follow as a new `pending your approval` row, traced, audited and labelled a re-wording of the rejected row. A lead is not a supported fact until confirmed, so it never takes this exception. A row rejected as untrue, overstated or unwanted in kind — E3's "I don't want a summary section at all" — is never re-proposed by the skill in any wording. Where the candidate asks for new wording of a rejected row drafted from their own material ("E2 overstates it, word it more modestly"), the result is a new row like any other: its trace quotes the source sentence and their request, it holds nothing their reason rejected, it is audited, and it is `pending your approval`. A declined lead stays declined, and what they write of it, like any text they dictate, follows the rule below.

**An edit the candidate dictates** is applied as given, unless the audit stops
it. It becomes a new row whose trace quotes the original source sentence and
their request, and it takes the place of the row it changes, which stays in the
ledger: neither the draft nor the clean copy carries the earlier one. The new
row takes the next free number, and its # cell names the row it replaces, as in
"E5 (replaces E2)". Where the same message approves the earlier row ("approve
E2, but word it more plainly"), that approval is recorded all the same: the
earlier row is `approved` in the wording they approved, and replaced, so neither
the draft nor the clean copy carries it. Its Status cell reads `approved` alone
(The row), and no message says its approval no longer applies. The new row's trace quotes their request word for word, as in `your request: "word it more plainly"`, never a summary of it. Their edit
is not exempt from tracing — it is the most likely place for a claim to enter,
because it arrives with the authority of having come from them, and it may still
have come from what they wish were true. So:

- **One that adds a fact** the source sentence does not hold ("actually there were four of us, and I set the scoring") is a new answer: it takes the confirmation card in `references/coverage-and-gaps.md` and stays `pending your approval`, however it is worded.
- **One that widens a claim** past its evidence ("coordinated" to "led") is not written as given: name the axis in one line and offer the closest version that passes, `pending your approval`.
- **Otherwise**, text entirely in the candidate's own words enters the draft at once as `approved`: they wrote it, and that is their approval. Any words of the skill's own in it — shortening, reordering, connecting text — leave it `pending your approval`. A Proposed line they ask to have shortened has fewer words than the one it replaces, with every fact they did not ask to drop: joining its lines or moving its words shortens nothing.
