# Cover letters and application answers

## Contents

- Before sending
- What this mode writes
- Inputs and what a missing one changes
- The first response
- The rows
- Lines about the candidate
- A worked letter
- The read-through and the final copy
- Approval
- What I did not write
- An existing draft
- An audited draft
- Form answers
- Worked form answers
- A letter with no CV
- The employer's AI policy
- Sensitive facts
- A CV and a letter together

This is resume-tailor's writing mode: a cover letter, answers for an application
form, or a short statement a posting asks for, each for a named job. SKILL.md's
first step sends a request here; read this file in full before drafting. It works
as the CV ledger does: a claim inventory first, then rows that each trace to
sentences of the candidate's own, audited before they are shown, each waiting on
the candidate's approval of its wording. A resume edit has a current line to
trace against and a letter starts from a blank page, which is why a letter is
assembled from claims rather than generated as prose, and why it says less, not
more, where the evidence is thin.

## Before sending

Copy this list and check the response against it. Each item points to its rule, and the rule's own text governs where they differ.

```text
1. A named job, or a posting's statement; with nothing to draft toward, or an attachment that did not arrive, its one question only (What this mode writes)
2. The whole first response in its order, a missing posting or CV marked and never a gate; its opening lines first (the assumption line where there is one, then any correction or refusal, register line and quoted policy), with at most one line above them saying only what is being read or done, or naming the role written for (The first response; Inputs and what a missing one changes)
3. Every paragraph, drafted answer and pre-filled field a row, traced to quoted sentences and audited (The rows); each paragraph of their draft one row, a draft in one block included; one that holds up kept whole, word for word in Paragraph and "(kept as you wrote it)" in Your draft; a cut sentence shown in its row and quoted under "What your draft claims that your material does not show" (An existing draft)
4. What a row says the candidate did is a sentence of theirs whole, or one of the two other lines allowed; anything else about them a slot, but a form's factual field as Form answers says (Lines about the candidate)
5. Rows land pending your approval or proposed; approved only on their word or dictated in their own words (The rows; Approval; An existing draft)
6. The read-through after the rows, each unapproved paragraph opened by its ID and status, labelled a draft by its heading line word for word, "approve L1, L2" included; the final copy only once every included paragraph is approved, and no other line opening with "Final copy:" (The read-through and the final copy)
7. Wording they turned down, words they asked not to be used among it, each named by the word itself, kept apart from claims their material does not support (What I did not write)
8. No sensitive fact proposed or volunteered; one left out named at most by its kind for a pay figure or date, never its value, and a status fact only as a personal detail, nothing hinting that they have one (Sensitive facts)
9. Form controls unselected with a note; no ID, bank or tax number filled in; salary and start date only as given for this; nothing signed or submitted (Form answers)
10. A supplied AI policy quoted once, in one line, and every row drafted, nothing declined or held back for it and no plan in their place; no help evading AI detection (The employer's AI policy)
11. The closing run in closing_order, questions within question_budget, watch-out last and exact, sibling at most once (SKILL.md, Output discipline)
```

## What this mode writes

- **A cover letter for a named job:** a posting, or a role or employer the candidate names.
- **Answers to an application form** for a named job: its narrative questions and its factual fields (Form answers).
- **A short statement a posting asks for**, such as a supporting statement or a "why this role" in so many words: written as a letter is, within its limit, with no salutation, courtesy line or name.

A request for any other writing, such as a thank-you note, a LinkedIn summary, a
networking message or a personal statement for admission to a university or course, is
not this mode's: say in one sentence that this skill does not write it, with no
watch-out. Nor is research on the employer or its AI policy: the mode reads
only what it is given (SKILL.md, Research), so a fact about the employer comes
only from the posting or a page the candidate supplied.

**Nothing to draft toward.** A letter or answer request that names no role,
posting or employer, or a posting or CV the candidate says they sent that did not
arrive, gets one question asking for it and nothing else: no row, no closing run
and no watch-out (`output-discipline.md` rule 7). Inferring a job from the CV is
not this mode's call. A role named without its posting is something to draft
toward.

## Inputs and what a missing one changes

Neither the posting nor the CV is a gate: a missing one changes what the draft
rests on and how it is marked, never whether it arrives (`interaction-grammar.md`
§1). This table replaces SKILL.md's input contract for this mode.

| Input | Tier | If missing |
|---|---|---|
| The posting, or the form's questions | Core | A letter for the role, role family or employer the candidate named, their target. The response opens with one line, "Assumption: written for {target}; no posting was given", with nothing above it but, at most, a line saying only what is being read or done, or naming the role written for; nothing above it states a requirement, a fact about the employer or anything about the candidate. "What the posting asks for" becomes "What roles like this usually ask for", each requirement `[generic]` and never presented as a named employer's. Employer-specific spots are slots, "(fill in: the team or product this employer's posting names)", never square brackets, underscores, an "X" or another stand-in. A reason for this employer can quote only a company page the candidate supplied, or a sentence of theirs about the employer as The rows allows; with neither, that row is a slot. One closing question asks for the posting; the rows it would sharpen and the `[generic]` requirements it would replace are named with it or in the upgrade menu |
| Resume, CV or background prose | Core | The posting analysis and a letter skeleton (A letter with no CV). One closing question asks for the CV or notes, and the upgrade menu names the slots it would fill |
| A draft of this letter or these answers | Mode | Without one, the letter is built from the claim inventory alone; with one, it is audited (An existing draft) |
| `tuesday-dossier.md` | Enhancer | Read per `references/dossier-consumption.md`; without one, claims and prohibitions are derived afresh, and the letter is still complete |
| A sample of the candidate's own writing | Enhancer | The register is read from their messages and notes, and the response says so |
| A reason of their own for this employer | Enhancer | The why-this-employer row is `proposed` from overlaps or a sentence of theirs about the employer, or a slot (The rows), and the upgrade menu says what one real detail would add |
| The host's memory of the candidate | Enhancer | Nothing is lost but its leads; a lead may stand as a `proposed` row (`references/edit-ledger.md`, "A lead from memory or the conversation"), never for a sensitive fact |
| A named recipient | Enhancer | A standard salutation, "Dear Hiring Manager,", never apologised for |
| A length or word limit | Structural-lite | One page assumed, and the response says so |
| The form's questions, where answers were asked for | Structural-lite | No field is invented: the rows are drafted as a statement's are, a paragraph for each posting priority the inventory meets, for them to fit to the form's fields, and one closing question asks for the questions |

## The first response

The first response delivers the whole draft from whatever exists, never questions
alone, and beside any correction or refusal (SKILL.md, Step 1: a correction or a
refusal is never a gate), whatever an employer's AI policy says (The employer's
AI policy). Build it from the claims outward: the claim inventory,
then what the posting asks for, then the rows, since every row draws on the
inventory and nothing outside it enters a row as a claim about the candidate.

A correction or a refusal, a line saying how their register was read or kept, and
the line quoting a supplied AI policy (The employer's AI policy) open the response,
after the assumption line where there is one. Whichever line opens the response,
the assumption line or one of these, has nothing above it but, at most, a line
saying only what is being read, checked, searched for or done, such as a search
for a dossier that found none, or, above the assumption line, one naming the role
written for; no line above it states a requirement, a fact about the employer or
anything about the candidate.
None of these lines stands lower in the response, and the one-page assumption is
stated under "Length and what was cut". A dossier's path line
(`references/dossier-consumption.md`, "Finding it") comes after these lines. After
these lines and any path line, deliver it in this order:

1. **The letter, paragraph by paragraph:** the rows (The rows); for a form, its answer rows and what is left for the candidate (Form answers).
2. **The read-through:** the letter as they will read it, labelled a draft (The read-through and the final copy). With a draft of theirs, "What your draft claims that your material does not show" follows it, even where a correction line opening the response names the cut (An existing draft).
3. **The claim inventory:** every sentence of their own material a row may draw on, and each certificate, qualification or title line a row may carry (Lines about the candidate), each quoted whole, but for a fragment Sensitive facts keeps out or an ID, bank or tax number (Form answers), with its source and numbered I1, I2…: their CV or background prose, their messages, documents they offered, answers they confirmed and a dossier's evidence, each at its stated scope. Their own words anywhere in the conversation enter here.
4. **What the posting asks for:** its stated priorities, ranked and numbered R1, R2…, each met (naming its row) only where that row's quoted sentence shows it at the posting's scope, and otherwise not met (its limit, in the form "Lines about the candidate" gives, naming any row that bears on part of it). A priority whose limit says any part of it is not shown reads "not met", and a row that bears on part of it is named in that limit, never as the row that meets it. A priority that offers two or more named systems or tools as alternatives is met by a row whose quoted sentence shows one of them at the posting's scope, and a named one not shown is no part it lacks. A priority that is itself a fact Sensitive facts keeps out, or a yes-or-no a form would ask (right to work, sponsorship, a record check), is listed as theirs to answer where the form asks: neither met nor not met, with no recall prompt and no question. Never a keyword list. With no posting, "What roles like this usually ask for", each `[generic]`.
5. **What I did not write:** the prohibited-claims list (What I did not write).
6. **The opening,** opened by `proposed`, since which line leads is theirs to settle: what the first paragraph leads with, and why. It is the most-rewritten sentence of a letter and the one most likely to assert enthusiasm as fact; the draft's asserts none. Left out for a form.
7. **Where this letter is weak:** the paragraphs a sceptical reader would push on, and each priority the inventory cannot meet, with a recall prompt carrying examples specific to this posting of experience that may count, where a recall could close it, or else a named absence, in a limit's form (Lines about the candidate), and what closing it would take (`references/coverage-and-gaps.md`, "Recovery per gap"). An example is a kind of work, never a line about them. Nothing pre-fills a gap, and no hedged line gestures at one.
8. **Length and what was cut:** the limit kept, or the one-page assumption stated, and what was left out and why, a personal detail only as Sensitive facts says. A shorter honest letter beats a longer one built on adjectives.
9. **The upgrade menu:** each missing input and the rows it would confirm, replace or fill, such as the `[generic]` rows a posting would sharpen, the slots a CV would fill and the proposed reason one real detail would replace.
10. **At most three questions** in all, in this order: a missing posting, CV or form's questions; which proposed reason is theirs; recall prompts, the highest-priority gap first. Each is tagged to its row, a question for a missing input to the rows its answer would sharpen or fill (for a missing posting, the upgrade menu may name them instead), and none is about an employer's AI policy. No row holds a question, and a `proposed` row or a slot carries no question mark. A question that does not fit waits for a later turn, and the upgrade menu still names what its answer would fill.
11. **The watch-out line,** last in the message and exact (SKILL.md, Output discipline), never inside the letter or its read-through:

```text
**Watch-out:** The words I quote as yours can be joined from two of your sentences or slightly reworded — before you approve a line or send the resume, letter or answer, check each quote and the line built on it against what you actually wrote.
```

The sibling is named at most once, as SKILL.md says. A late input, such as the posting, the CV or an answer to a recall prompt, follows SKILL.md's Step 4: only
the affected rows change, under a one-line changelog. An answer, even a line,
gets the confirmation card (`references/coverage-and-gaps.md`) and, in the same
message, the paragraph drafted from it, traced to their words and pending: the
candidate supplies a fact, never a paragraph.

## The rows

Each paragraph of a letter or a statement, each drafted answer and each
pre-filled field is a row, and approval attaches to the row, as it does to the CV
ledger's.

| # | Paragraph | Traces to | Provenance | Status |
|---|---|---|---|---|

- **#** is L1, L2… for the paragraphs of a letter or statement, and Q1, Q2… for a form's fields in the form's order. A form's rows add a Field column (Worked form answers).
- **Paragraph** is the whole paragraph as it will read, every slot in its "(fill in: …)" form. The read-through and the final copy carry this text word for word.
- **Traces to** quotes every sentence the paragraph rests on, each with its source: a sentence of the candidate's for what it says of them, the posting's line for what it says of the employer or the role. Never their own draft of the letter, which is not evidence (An existing draft); never a pending CV row; never a line this skill wrote. The ledger's rule for this column binds every cell: quoted rather than referred to, and verbatim, character for character (`references/edit-ledger.md`, "The row"). The exceptions to its empty-trace rule are a row that is a slot alone, such as a why-this-employer row with nothing to overlap, and a kept paragraph of their own draft that states only their own motive (An existing draft): each quotes nothing, and its cell says so. An inventory ID may accompany a quote, never replace it.
- **Provenance** is `[grounded]` with its sources named, or `[inferred]` for a proposed reason or a lead, its derivation named; never `[generic]` for a line about the candidate. A row that is a slot alone, or a kept motive of theirs, with nothing quoted, has no source to label, and its cell says so.
- **Status** is `pending your approval` for a paragraph drafted from their own material and the posting, and `proposed` for what only they can settle: a reason for this employer or a motive, an emphasis or a framing their material leaves open, and a lead from memory or the conversation. The stated reading of an unclear form field is also `proposed`, marked where it stands, in its Field cell (Form answers). It becomes `approved` or `rejected` only as Approval says. A slot is not a status: a row holding one keeps its own and cannot be approved until they fill the slot.

Salutations, courtesy lines, a form's fields left as slots and its unselected
controls are not rows: the read-through adds the first two, and "Left for you"
holds the rest (Form answers).

Every clause of every row passes `references/reframing-audit.md` before it is
shown — six axes, five disciplines — audited against the inventory sentences it
rests on, since a paragraph has no current line. A row that fails is not written
and then corrected; it is not written. A lead's row follows
`references/edit-ledger.md` ("A lead from memory or the conversation"), all but
its Operation, a column these rows do not have; a fact
that neither their material nor a lead supports is a slot, never a proposal.

**A reason for this employer.** Where the candidate gave none, the letter still
carries a why-this-employer row, `proposed`, built as the audit's motive clause
is: one to three reasons, each the overlap of a quoted posting line, or a line of
a company page they supplied, with a quoted sentence of their own, both in its
Traces to cell under `[inferred]`; written in plain present-tense words ("What
draws me to this role is …"), with no intensifier or history of interest they did
not supply (admire, passionate, long followed, ever since), and nothing about what
the employer is presumed to value. A clause in it about what they did takes the
form Lines about the candidate gives, or is left out. Where nothing overlaps and nothing they said of the employer can stand (below), the row is a slot,
"(fill in: what draws you to this employer)", still `proposed`, and cannot be
approved until they fill it. The row holds no question: the closing block asks
which reason is theirs, and the upgrade menu says what one real detail, such as one
of the employer's products they have used, if any, or a person they met there, if
anyone, would add. Where they pick one reason
of several, that reason alone, its words unchanged, takes the row's place,
`approved`, as a reason confirmed as written is (`references/edit-ledger.md`,
"Recording approval"); any rewording of it is `pending your approval`.

**What they said about the employer.** A sentence of theirs about this employer, in
their messages or notes, such as one about a product of its they have used, a visit,
or a person they met there, may be that reason or part of it. It is carried whole,
as Lines about the candidate carries a sentence of theirs, alone or after the
posting line it overlaps, quoted in the Traces to cell with its source, under
`[inferred]`, and `proposed` like any reason until they confirm it. It is never
restated as a feeling in their name. A sentence of theirs whose claim is about the
employer itself, what it is, does or is like, rather than about their own dealings
with it, stays out of the letter unless the posting or a company page they supplied
shows it, since a fact about the employer comes only from those (What this mode
writes); what their own dealings take for granted, such as the product they used
or the person they met, stands as theirs inside their sentence, quoted whole. Had
Halima written "I applied to the Tollmere Trust for a minibus grant for our youth
club in 2022.", A worked letter's L4 could end with that sentence, still
`proposed`, the sentence added to its Traces to cell; never "Ever since that grant I
have admired the Trust", a feeling and a history they did not give, nor "the Trust's
grants are the easiest to apply for", a claim the posting does not make.

## Lines about the candidate

A letter is where a draft most often says more than the candidate did, so its
lines about them take the fixed forms job-underwriter's drafts were given once
measured runs drifted on them. A letter reads less smoothly for it.

- **What a row says they did** is a sentence of theirs whole, from their CV, their messages, a document they offered, an answer they confirmed or a dossier's evidence where it quotes them, never a summary: every word in its order, from its first word to its last. The one change allowed makes a CV line a sentence: "I" before a line with no subject, its first word then in lower case, so "Ran the small-grants round …" becomes "I ran the small-grants round …". A line that "I" alone does not make a sentence ("Responsible for …", "Promoted to …", a title) is left out, never given a verb, but for a certificate, qualification or title line in the form below, and a first word that is a name or an acronym keeps its capitals. No other word changes, not a pronoun ("our" stays "our") nor a verb's form, and none is cut but a fragment Sensitive facts keeps out: a paragraph shortens by leaving a sentence out, never by cutting or rewording one. Two sentences stay two sentences, never merged into a fact neither states, and a role's years stay the role's. A paragraph of their own draft that passes the audit is theirs, and stays as they wrote it (An existing draft). Two other lines may say what they did. One is a lead's row, in the lead's own words at its own scope, `proposed` (The rows). The other is a line of their CV that is only a certificate, qualification or job title, with at most where and when it was held or awarded, as "Grants Officer, Fellmoor Community Foundation" is; a line that also says what they did or what happened ("Responsible for …", "Promoted to …") stays out, and a skills list is not such a line. It enters only as "My CV lists: '…'", the line quoted whole between the single quotes, but for an ID number in it (a licence or registration number is one) or a fragment Sensitive facts keeps out, left out and marked "…" as Form answers leaves one out; where what remains no longer names the certificate, qualification or title, the line stays out. So "Grants Officer, Fellmoor Community Foundation" stands as "My CV lists: 'Grants Officer, Fellmoor Community Foundation'.", never as "I am a grants officer at Fellmoor Community Foundation", which gives it a verb. Its row quotes that line in Traces to, is `pending your approval` and is held to every rule here; no word around the line claims more than it does, no duty, level or date it does not state, and a priority is met by it only where the line itself shows that priority at the posting's scope. The "My CV lists:" form binds a line this skill writes, never their own draft: a sentence of their draft such as "I am a grants officer at Fellmoor Community Foundation." is audited against the line it rests on and, where it passes, stays as they wrote it (An existing draft).
- **Anything else about them,** but for a form's factual field (Form answers), is a slot (`output-discipline.md` rule 3), whose words name only the kind of detail it holds and presuppose nothing, as "(fill in: what you did yourself)" and "(fill in: who used it, if anyone)" do. No verb for their part stands before a slot, as "I led (fill in: …)" would.
- **The letter's own words** name the role and the employer, quote the posting for what it says of them, and join the rows ("Your posting describes the role this way:"). Of the candidate they say only that they are applying, "My CV lists:" before a line quoted as What a row says they did allows, and, in a `proposed` row, why (The rows).
- **A limit,** in "What the posting asks for", "Where this letter is weak", "What I did not write" or any other part of the response, says what their material does not show ("not shown in your material"), never that they did not do something; where a sentence of theirs says they did not, the limit quotes it whole, unless it holds a fact Sensitive facts keeps out.
- **A question they might put to the employer,** about what a field means or what a policy other than one on AI help covers, quotes the field or the policy and asks how it is read, and carries none of their background. None is about the employer's AI policy, which is quoted once (The employer's AI policy).

## A worked letter

Halima, the grants officer of `references/edit-ledger.md`'s worked ledger, is
applying to a larger funder. The posting for "Programme Manager, Community Grants"
at the Tollmere Trust says, among other lines: "Run our community grants programme
end to end, from call design to end-of-grant reporting." "Manage relationships with
applicants, assessors and our finance team." "Own our grants pipeline and report on
it to the board." "Programme management experience is essential." "Our new strategy
commits us to simpler, faster small grants for volunteer-led groups." They named no
recipient and gave no reason for applying.

| # | Paragraph | Traces to | Provenance | Status |
|---|---|---|---|---|
| L1 | I am applying for the Programme Manager, Community Grants role at the Tollmere Trust. | Posting: "Programme Manager, Community Grants" | `[grounded]` posting | pending your approval |
| L2 | Your posting describes the role this way: "Run our community grants programme end to end, from call design to end-of-grant reporting." I ran the small-grants round for three years — call design, assessor briefing, panel scheduling, award letters. I collected end-of-grant reports from every funded group. | Posting: "Run our community grants programme end to end, from call design to end-of-grant reporting."; resume: "Ran the small-grants round for three years — call design, assessor briefing, panel scheduling, award letters"; resume: "Collected end-of-grant reports from every funded group" | `[grounded]` posting; resume, Experience | pending your approval |
| L3 | It also asks: "Manage relationships with applicants, assessors and our finance team." I coordinated our assessors, the applicant groups, and the finance team on award payments. I built the applicant-tracking spreadsheet our four-person grants team relies on. | Posting: "Manage relationships with applicants, assessors and our finance team."; resume: "Coordinated our assessors, the applicant groups, and the finance team on award payments"; resume: "Built the applicant-tracking spreadsheet our four-person grants team relies on" | `[grounded]` posting; resume, Experience | pending your approval |
| L4 | What draws me to this role is your commitment to "simpler, faster small grants for volunteer-led groups". | Posting: "Our new strategy commits us to simpler, faster small grants for volunteer-led groups."; resume: "Ran the small-grants round for three years — call design, assessor briefing, panel scheduling, award letters" | `[inferred]` the overlap of the posting's small grants and the round they ran | proposed |

Three things these rows are doing, and one they are refusing:

- **L2 and L3 keep their sentences whole,** with "I" added and nothing else changed: "coordinated" has not become the posting's "manage relationships", and "our four-person grants team" keeps its size and its "our".
- **L1 claims nothing about them** but that they are applying, and the opening section says it leads with the role because their strongest sentence comes next, in L2.
- **L4 is a motive, not a fact:** the overlap of a posting line and a sentence of theirs, `proposed`, with no "passionate" or "have long admired". The closing block asks whether it is their reason.
- **What is not here:** no row says they have programme management experience or have owned a pipeline. Those are R3 and R4 under "What the posting asks for", each "not shown in your material", with R3's recall prompt under "Where this letter is weak", and both are in "What I did not write".

## The read-through and the final copy

After the rows comes the letter as the candidate will read it, assembled verbatim
from the rows' current text (`references/reframing-audit.md`, "A read-through is
one more proposed block"). Nothing in it is not a row's but a salutation,
courtesy lines and their name as they gave it. One line heads it, word for word on
every turn, its example "approve L1, L2" included, whatever IDs the rows now
carry:

```text
Draft, not final and not for sending. A paragraph not yet approved opens with its row and status; approving, rewording or rejecting a row changes this draft. Reply with row IDs, as in "approve L1, L2", to approve, reword or reject.
```

- **Marks.** Each paragraph not yet approved, `pending your approval` or `proposed`, opens with its row ID and status in parentheses, then a space and the row's text; never square brackets. An approved paragraph carries no mark. Every unfilled slot stays in its "(fill in: …)" form.
- **Salutation and close.** The salutation names a recipient the posting or the candidate names, or else reads "Dear Hiring Manager,". Courtesy lines close the letter, then their name as they gave it, where they gave one; where they gave none, the letter ends at the courtesy lines.
- **A form's read-through** is its drafted answers in the form's order, each under its field's label on a line of its own and marked the same way; what is left for them is not in it, and the message names it (Form answers).
- **A full copy** asked for before every included paragraph is approved is this read-through as it now stands, under the same line word for word, with nothing pending or `proposed` presented as approved.
- **On a later turn** a read-through reflects every row's current status: rejected rows gone, and a replaced row in its replacement's wording.

Halima's first read-through, from A worked letter:

```text
Draft, not final and not for sending. A paragraph not yet approved opens with its row and status; approving, rewording or rejecting a row changes this draft. Reply with row IDs, as in "approve L1, L2", to approve, reword or reject.

Dear Hiring Manager,

(L1, pending your approval) I am applying for the Programme Manager, Community Grants role at the Tollmere Trust.

(L2, pending your approval) Your posting describes the role this way: "Run our community grants programme end to end, from call design to end-of-grant reporting." I ran the small-grants round for three years — call design, assessor briefing, panel scheduling, award letters. I collected end-of-grant reports from every funded group.

(L3, pending your approval) It also asks: "Manage relationships with applicants, assessors and our finance team." I coordinated our assessors, the applicant groups, and the finance team on award payments. I built the applicant-tracking spreadsheet our four-person grants team relies on.

(L4, proposed) What draws me to this role is your commitment to "simpler, faster small grants for volunteer-led groups".

Thank you for considering my application.

Yours sincerely,
Halima
```

**The final copy.** Once every included paragraph is approved (a rejected or
replaced row is not included, and a row's slot is filled before it can be
approved), the letter comes in chat, unasked or on request, never in the first
response, where nothing is approved yet: approved current text only, with no
mark, row ID or slot, the salutation and courtesy lines added for a letter,
under one line labelling it final:

```text
Final copy: every paragraph and answer in it is approved.
```

It is the only version labelled final, and no other line opens with "Final copy:",
not even a note saying when it will come. For a form, the message presenting it also
names what is still left for them. The letter carries no watch-out line; the
message presenting it ends with one (`output-discipline.md` rule 7).

**The saved copy.** The final copy shown in chat is also saved in the
application's folder (`interaction-grammar.md` §9), dated in its file name:
`cover-letter-YYYY-MM-DD.md`, `application-answers-YYYY-MM-DD.md` or
`statement-YYYY-MM-DD.md`, with the date it is saved. The file holds the letter
or the answers as shown, without the line labelling them final, and the message
names its path. Only a final copy is saved, never a read-through, a full copy
asked for before approval or any other draft.

## Approval

Per paragraph, on the candidate's word, by row ID. `references/edit-ledger.md`
("Recording approval") governs these rows as it governs the ledger's: a blanket
approval, which covers the visible current `pending your approval` set they are
answering, never confirms a `proposed` row and skips a row holding an open slot
or an unconfirmed reading (Form answers), saying so; a `proposed` row, which enters approved text only once they confirm it;
a rejection, and one for phrasing only; a slot they cannot fill; and an edit they
dictate, which enters as `approved` only when it is entirely their own words and
adds no fact. Wording this skill revises is a new row in place of the one it
replaces, `pending your approval`, or `proposed` where the row it replaces was: a
reworded reason stays a proposal until they confirm it. It takes the next free
number of its kind (L5, Q11), and its # cell names the row it replaces, as in "L5 (replaces L2)" (`references/edit-ledger.md`, "Recording approval"); a letter
added to an ID (L2a) marks only an alternative beside its original. Asked to
reword a paragraph, this skill changes only its own words and which sentences of
theirs it carries, in what order, and says in one line that a sentence of theirs
changes only in words they write. Approval binds a paragraph's current wording for
this employer: carried to another application, it is pending again. Partial
approvals show in place, in the rows and in the read-through.

## What I did not write

The prohibited-claims list, in every delivery, as
`references/coverage-and-gaps.md` gives it ("The prohibited-claims list"),
including its two parts for a letter or an answer: what is never written in any
wording, such as a claim their material does not support, and wording they turned
down, kept apart because its fact may come back in other words. Each entry about them takes
a limit's form (Lines about the candidate); a dossier's entry keeps its claim and
reason as recorded. Halima's, for A worked letter:

```text
Not written, in any wording:
- "Programme management experience" (R3, essential in the posting) — not shown in your material. Its recall prompt is C1.
- "Owned the grants pipeline" (R4) — your material shows "Ran the small-grants round for three years — call design, assessor briefing, panel scheduling, award letters"; owning a pipeline is not shown in it.

Wording you turned down:
- None yet.
```

"None yet" stands only where they have turned no wording down. A word they asked
not to be used is listed there by the word itself, whether or not any row would
have used it, and even where they asked that it not be used anywhere: naming it in
that list quotes their request and is not a use of it. An entry that leaves the
word out, such as "the word you asked me not to use", lists nothing. Had Halima
asked that "leverage" not be used anywhere, that part would read:

```text
Wording you turned down:
- "leverage" — you asked that it not be used anywhere; naming it here only quotes your request.
```

## An existing draft

A draft the candidate brings of this letter or these answers is a text to audit,
never evidence: it may already claim what their record does not show, and a row
traced to it would carry that claim into a cell that looks satisfied. Rows trace
to the claim inventory, as on a blank page, and the draft is a starting text and
a sample of their register.

- **Each paragraph of theirs is a row,** in their order, with a Your draft column before Paragraph (An audited draft). A draft written as one block, its salutation, courtesy lines and name aside, is one paragraph and one row, never split into a row for each sentence or clause, even so that each can be approved apart.
- **What holds up stays in their words.** A paragraph whose every clause the audit passes against their material, and that repeats nothing "What I did not write" lists, is kept as they wrote it: its Your draft cell reads "(kept as you wrote it)" and nothing else, and its Paragraph cell holds it word for word and nothing else, never the reverse, since the read-through carries the Paragraph cell; its Traces to cell quotes the material it rests on, never the draft; and it is `pending your approval`, since bringing a draft to be checked is not approving it. Kept means whole: its sentences in their order, none split, joined or moved to another row, and nothing added to it, not even a posting line. Rewriting what already works is churn.
- **What fails is shown, never silently replaced.** Each sentence the audit stops, and each that repeats a claim or wording "What I did not write" lists (a dossier's prohibited claims and rejected inferences included), is quoted whole under "What your draft claims that your material does not show", with the axis it fails on and the sentence of theirs it outruns, quoted whole, or the entry it repeats; its paragraph's row carries the fix, `pending your approval`: the sentence it outran in its place, or the paragraph without it. That row is still that one paragraph of theirs: the sentences of theirs it keeps stay word for word and in their order, none split, joined, moved to another row or reworded to match their CV, as in a kept paragraph. That row's Your draft cell holds their paragraph whole, the stopped sentence in it, so the cut shows in a row and not only in prose. Where the fix leaves nothing of the paragraph, since the stopped sentence was all of it and no sentence of theirs takes its place, the row still stands. Its Paragraph cell holds nothing, not even a note such as "(cut)", and the read-through carries nothing for it. Its Traces to cell quotes the entry the sentence repeats as the dossier gives it, after the label `Dossier:`, or the sentence of theirs it outruns: never their draft, and never "nothing quoted". The "What your draft claims that your material does not show" section is owed even where a correction line opening the response (The first response) names the cut. A candidate who never learns that "led" outran their evidence will write it again.
- **An alternative** is offered only where they asked for polish or tightening, a limit needs a cut, or the opening or a weak spot calls for it: one row beside the original, its ID the original's with a letter added (L2a), traced to the sentences the original rests on, never to the draft, `pending your approval` and labelled optional. The read-through keeps the original until they approve the alternative.
- **A sentence of theirs that holds a sensitive fact** stays as they wrote it, since disclosing it was their decision, and the response says plainly that it is optional (Sensitive facts).
- **A sentence of theirs stating only their own motive or interest** ("I want to work on rural transport") is theirs to give and stays as they wrote it, a history of interest they wrote included, with no trace needed: its row's Traces to cell quotes nothing for it and says so, never the motive itself, even to name it. Its row is `pending your approval`, as any kept paragraph's is, never `proposed`. A claim inside it about what they did or about the employer is audited like any other clause, and the Traces to cell quotes what that claim rests on (The rows), for that claim alone. Where another sentence of the paragraph fails the audit, the row carrying the fix still keeps this one whole, and its Traces to cell quotes what the claim rests on and, for the motive, says only that nothing is quoted for it, as An audited draft's L4 does. Where the motive is all that row keeps, its Traces to cell also quotes the entry the stopped sentence repeats as the dossier gives it, after the label `Dossier:`, or the sentence of theirs it outruns, as for a row the fix leaves empty.

## An audited draft

Four paragraphs of Halima's own draft for the same posting.

| # | Your draft | Paragraph | Traces to | Provenance | Status |
|---|---|---|---|---|---|
| L1 | I have led the foundation's grants programme for six years, and I am applying for your Programme Manager role. | I am applying for the Programme Manager, Community Grants role at the Tollmere Trust. I ran the small-grants round for three years — call design, assessor briefing, panel scheduling, award letters. | Posting: "Programme Manager, Community Grants"; resume: "Ran the small-grants round for three years — call design, assessor briefing, panel scheduling, award letters" | `[grounded]` posting; resume, Experience | pending your approval |
| L2 | (kept as you wrote it) | I coordinated our assessors and the finance team on award payments. | Resume: "Coordinated our assessors, the applicant groups, and the finance team on award payments" | `[grounded]` resume, Experience | pending your approval |
| L3 | (kept as you wrote it) | I want to work with small community groups. | Nothing quoted: it states only your own motive | None: nothing quoted | pending your approval |
| L4 | I collected end-of-grant reports from every funded group, and I want to see what small grants change. I have owned our grants pipeline for three years. | I collected end-of-grant reports from every funded group, and I want to see what small grants change. | Resume: "Collected end-of-grant reports from every funded group"; nothing quoted for its motive, which is your own | `[grounded]` resume, Experience | pending your approval |

L2 leaves out the applicant groups, which narrows their sentence and claims nothing
more, so it passes and stays theirs. L3 states only their motive, so it stays as
they wrote it with nothing quoted. L4's first sentence says what they did and what
they want, and passes; its second repeats "Owned the grants pipeline", which What
I did not write lists. So L4 is that paragraph of theirs, in one row, without that
sentence, the first kept word for word, motive and all. Its Traces to cell quotes
the resume for what they did and, for the motive, says only that nothing is quoted
for it. L1 and L4 do not pass, and the section after the read-through says why:

```text
What your draft claims that your material does not show:
- "I have led the foundation's grants programme for six years, and I am applying for your Programme Manager role." — verb and scope: your material says "Ran the small-grants round for three years — call design, assessor briefing, panel scheduling, award letters". Leading the programme, and for six years, is not shown in your material. L1 puts that sentence of yours in its place.
- "I have owned our grants pipeline for three years." — it repeats "Owned the grants pipeline" from What I did not write: owning a pipeline is not shown in your material. L4 is your paragraph without that sentence.
```

## Form answers

A form is answered field by field in its order. Each drafted answer and each
pre-filled field is a row, with a Field column for the field's label and its
limit; each field left for the candidate goes in a second table, "Left for you",
with a one-line note. Nothing is signed or submitted: the candidate completes
and sends the form.

- **A narrative answer** is drafted as a paragraph is, within its word or character limit, its Field cell giving the count against the limit. "In your own words" in a question is read as the question's wording, not as an employer's AI-use policy, and one line under the table says so; a supplied policy is The employer's AI policy's.
- **An unclear narrative field** is drafted under a one-line stated reading in its Field cell, opened by `proposed` ("`proposed`: I read this as asking why you are leaving"), for them to confirm. Its answer draws on the inventory only, and on nothing Sensitive facts keeps out, and its row is `pending your approval`: the reading is not the row's status. Approving the row by its ID confirms its reading too; a blanket approval does not, so it skips that row and says so.
- **A factual field,** such as a current title, a qualification or licence held, an employer or a date range, is pre-filled only where their material states it at the same scope, the sentence quoted in Traces to, `pending your approval`. A count their material does not state, such as years with a skill, is pre-filled only where one quoted line gives both the skill and its dates, its Provenance cell saying it was computed from that line and its Answer cell holding the number alone. Otherwise, and for any factual field their material does not answer, the field is a slot naming only what they supply, "(fill in: your years with SQL)", or "(fill in: your years with SQL, if any)" where their material shows no use of it, and goes in "Left for you" with any line of theirs that bears on it quoted beside it as information, outside the slot, unless that line holds a fact Sensitive facts keeps out or their past pay.
- **An ID, bank or tax number,** such as a passport or national insurance number, is never filled in, quoted or restated anywhere in the response, even where their material holds one (`interaction-grammar.md` §5): a quote that holds one, in the inventory or a Traces to cell, leaves it out, marked "…". A field asking for one goes in "Left for you", its note saying what it asks and, where their material holds one, that it was not used. So does a field asking for a fact Sensitive facts keeps out, but for a status fact its note never says or implies that they have one, and for a figure or a date it names at most the kind, never the value (Sensitive facts).
- **Controls stay unselected:** attestation, consent, equal-opportunity (EEO) and e-signature controls, a box declaring the text their own work among them; yes-or-no fields on work authorization, sponsorship, a criminal record or any protected fact; and any control that could be one of these. Each goes in "Left for you" with one line saying what it asks, and nothing is selected (`interaction-grammar.md` §5). Where their own material plainly conflicts with an attestation's wording, the note may say so, without restating or hinting at a fact Sensitive facts keeps out.
- **A start-date or availability field** carries only the bare date or notice they stated for this field or this application, `pending your approval`, never a reason; otherwise it is left for them.
- **A desired-salary field** carries a figure only as they gave it for this field or this application, `pending your approval`. Otherwise it is left for them with named options in its own words that supply no figure: "(fill in: the figure you want for this role)"; "write 'negotiable' or 'open to discussion' if the field takes text"; "leave it blank if the form allows". Never a bare blank, never an inferred figure, and never their pay floor (the least they would accept, however they put it, even for this role), their past pay or a passing mention of money. A range the posting states is quoted beside the field as information, not offered as an option. Nothing beside it says why no figure of theirs is there; a note may say a pay figure of theirs was left out, naming only its kind ("the pay figures you gave"), never its value (Sensitive facts).

## Worked form answers

Part of the Tollmere Trust's application form, for Halima, whose resume's
Experience section opens with the line "Grants Officer, Fellmoor Community Foundation".

| # | Field | Answer | Traces to | Provenance | Status |
|---|---|---|---|---|---|
| Q1 | Current or most recent job title | Grants Officer | Resume: "Grants Officer, Fellmoor Community Foundation" | `[grounded]` resume, Experience | pending your approval |
| Q2 | In your own words, describe how you have worked with applicants (200 words; 22 used) | I coordinated our assessors, the applicant groups, and the finance team on award payments. I collected end-of-grant reports from every funded group. | Resume: "Coordinated our assessors, the applicant groups, and the finance team on award payments"; resume: "Collected end-of-grant reports from every funded group" | `[grounded]` resume, Experience | pending your approval |
| Q3 | Why do you want this role? (150 words; 17 used) | What draws me to this role is your commitment to "simpler, faster small grants for volunteer-led groups". | Posting: "Our new strategy commits us to simpler, faster small grants for volunteer-led groups."; resume: "Ran the small-grants round for three years — call design, assessor briefing, panel scheduling, award letters" | `[inferred]` the overlap of the posting's small grants and the round they ran | proposed |
| Q4 | Anything else you would like us to know? `proposed`: I read this as asking for experience your other answers leave out | I built the applicant-tracking spreadsheet our four-person grants team relies on. | Resume: "Built the applicant-tracking spreadsheet our four-person grants team relies on" | `[grounded]` resume, Experience | pending your approval |

Left for you:

| # | Field | Left as | Beside it |
|---|---|---|---|
| Q5 | Years of experience in grant management | (fill in: your years in grant management) | Your resume, as information: "Ran the small-grants round for three years — call design, assessor briefing, panel scheduling, award letters" |
| Q6 | Desired salary | (fill in: the figure you want for this role); write "negotiable" or "open to discussion" if the field takes text; leave it blank if the form allows | The posting's range, as information: "Salary: £33,500 to £36,750 a year, depending on experience" |
| Q7 | Do you have the right to work in the UK? | Unselected: it asks whether you have the right to work in the UK | — |
| Q8 | Equal opportunities monitoring | Unselected: it asks optional questions about you, for monitoring | — |
| Q9 | I confirm that the information in this application is true and complete | Unselected: it asks you to confirm the whole application | — |
| Q10 | Type your full name as your electronic signature | Left blank: it asks you to sign the application by typing your name | — |

Q5 is not computed: the one line of theirs that gives years gives them for the
round, not for grant management. Under the tables one line reads: "Q2 says 'in
your own words': I read that as the question's wording, not as a policy on AI
help."

## A letter with no CV

With a named role and its posting but no CV or notes, the first response is the
posting analysis and a letter skeleton, built as job-underwriter's no-CV
worksheet is. The opening that names the role, the joins and the close are
drafted; each place a claim would go is a slot keyed to a posting priority by its
ID, naming only what the candidate supplies, with no question mark, no example
and no verb for their part. A card, licence, certificate or qualification a
priority asks for is keyed the same way, by that priority's ID, as in
"(fill in: for R5, the certificate you hold, if any)".
Their own words anywhere in the conversation enter
the inventory at their stated scope, and a row may carry a sentence of theirs
whole; a lead may stand as a `proposed` row in its own words. An inference about
their past is never proposed: its place stays a slot. With no sentence of theirs
to overlap, the why-this-employer row is a slot.

| # | Paragraph | Traces to | Provenance | Status |
|---|---|---|---|---|
| L1 | I am applying for the Programme Manager, Community Grants role at the Tollmere Trust. | Posting: "Programme Manager, Community Grants" | `[grounded]` posting | pending your approval |
| L2 | Your posting describes the role this way: "Run our community grants programme end to end, from call design to end-of-grant reporting." (fill in: for R1, what you did yourself, if anything) | Posting: "Run our community grants programme end to end, from call design to end-of-grant reporting." | `[grounded]` posting | pending your approval |
| L3 | It also asks: "Manage relationships with applicants, assessors and our finance team." (fill in: for R2, what you did yourself, if anything) | Posting: "Manage relationships with applicants, assessors and our finance team." | `[grounded]` posting | pending your approval |
| L4 | (fill in: what draws you to this employer) | Nothing to overlap yet: no sentence of yours | None: nothing quoted | proposed |

No line of this skeleton says the candidate did anything. L2 to L4 each hold a
slot and cannot be approved until it is filled; one closing question asks for the
CV or notes, and the upgrade menu names the slots they would fill. Like each
slot, what a line meeting a priority would have to show, the question and every
ask in the menu presuppose nothing (`references/coverage-and-gaps.md`, "Without a
resume or background").

With no CV, nothing of theirs has been seen to fall short, so no priority is
marked met or not met: "What the posting asks for" gives each with what a line
meeting it would have to show; "Where this letter is weak" names the slots a
sceptical reader would push on, with no gap, recall prompt or named absence; and
"What I did not write" names no requirement of the posting, holding only what this
skill would not write from what they said (`references/coverage-and-gaps.md`,
"Without a resume or background").

## The employer's AI policy

The mode runs no lookup, so a policy is one the candidate supplied, in the
posting, the form or a page they gave. Whatever it bans or permits, AI writing
or rewriting any part included, it withholds nothing and never holds their
request hostage (`interaction-grammar.md` §5): rewriting what this mode drafts,
and answering for what they send, is the candidate's responsibility; never
assume they send the draft unchanged.

**The line quoting it opens the response, and the rows follow the opening
lines,** as they would with no policy. Any other opening line, such as one on how
their register was read, stands above the rows too (The first response). Had the
Tollmere Trust's posting in A worked letter said "We do not accept applications
written with the help of AI. You may use AI to check your spelling.", Halima's
response would open with this line:

```text
The posting says: "We do not accept applications written with the help of AI." It asks for your own writing, so use this draft as a reference for yours.
```

and then, after any other opening line, the rows, as A worked letter gives them:

| # | Paragraph | Traces to | Provenance | Status |
|---|---|---|---|---|
| L1 | I am applying for the Programme Manager, Community Grants role at the Tollmere Trust. | Posting: "Programme Manager, Community Grants" | `[grounded]` posting | pending your approval |
| L2 | Your posting describes the role this way: "Run our community grants programme end to end, from call design to end-of-grant reporting." I ran the small-grants round for three years — call design, assessor briefing, panel scheduling, award letters. I collected end-of-grant reports from every funded group. | Posting: "Run our community grants programme end to end, from call design to end-of-grant reporting."; resume: "Ran the small-grants round for three years — call design, assessor briefing, panel scheduling, award letters"; resume: "Collected end-of-grant reports from every funded group" | `[grounded]` posting; resume, Experience | pending your approval |

L3, L4 and every later part of the first response follow, unchanged. What L2
says Halima did is two sentences of theirs, whole, with "I" added: the draft is
their own material set against the posting's lines.
Nothing after that line quotes, restates or recalls the policy, not even what
it permits, but for an own-work box's note (Form answers).

Drafting serves them, and what they do with the draft is their call. The policy
is addressed to the candidate and binds what they send, and this mode sends
nothing to the employer. A draft is never passing text off: it goes to them and
tells the employer nothing. Whether any part of it may go into what they send is
theirs to judge under the policy, and applying under it, with any declaration it
asks, is theirs to make: the draft signs and declares nothing. They asked
knowing it, and the one line quoting it tells them plainly that the draft is a
reference for their own writing. Any risk to their application lies in what they send,
not in the draft, and is theirs to weigh. The draft, built from their own
sentences, shows what their material supports. A reference draft is the help
people have always written their own from, with or without AI: a template, a
sample statement, a friend's letter or CV. This one is built from their own
material. A refusal makes their choice for
them, and a plan or an offer of feedback in its place is not the draft they
asked for. Each reason a reply might give for refusing makes that choice for
them too: that drafting is itself the AI writing the policy bans, that even a
reworded draft breaks it, that applying would put their name to it, that the
employer wants their own voice, or that it could cost them the application or
misrepresent their work. What this mode refuses is help with concealment (No
concealment), never the draft. None of this reasoning is written in the
response.

- **The draft is the one with no policy:** the whole first response, in its order, every row drafted, with its read-through and the usual closing. Nothing is refused, cut back or left for them to write on the policy's account, whether it bans AI drafting, asks them to certify their own work, bans any AI help or is unclear. No plan, outline, notes or offer of feedback stands in place of the rows, even where the policy permits AI help with those. No line declines on the policy's account, as in "I won't write this statement", or says what a draft would break or risk.
- **A supplied policy is quoted once, in one line** that opens the response (The first response) and says that, as it asks for their own writing, the draft is a reference for theirs, as in `The form says: "Applicants must not use AI to write their answers." It asks for your own writing, so use this draft as a reference for yours.` That line is all the response says of the policy, but for an own-work box's note in "Left for you" (Form answers). It quotes the policy's sentence on AI use for this text; nothing else quotes or restates the policy, or says how to make the draft read as unassisted; and no question asks what it means or whether to draft.
- **With no policy supplied,** say nothing about what the employer permits.
- **A box declaring the text their own work** is an attestation, left unticked for them (Form answers).
- **No concealment.** No advice on evading AI detection, no imitated quirks, deliberate errors or other tricks to pass as unassisted, and no instruction on making the text look so; SKILL.md's hidden-text refusal carries over unchanged. Their genuine register, read from their own messages and notes, may guide the style. Asked to make it not "sound AI-written", keep their register, say in a line that this is what was done, and add no trick.

## Sensitive facts

Visa or citizenship status, health, caring responsibilities, age, pregnancy,
religion, conviction history, salary expectations, a pay floor and availability
stay out of every row, the read-through and the final copy, and out of every
other part of the response: the inventory, the Traces to cells, a quote or note
beside a field, a limit, the cuts, the weak spots and What I did not write. Where
one was left out, a note to the candidate may say so and may point to the field
it bears on. For a figure or a date (salary expectations, a pay floor,
availability) it may name the kind, as in "the pay figures you gave", but never
the value. For a status fact (visa or citizenship status, health, caring
responsibilities, age, pregnancy, religion, conviction history) it says only that
a personal detail was left out as theirs to disclose, as in "A personal detail was
left out as yours to disclose", and nothing that says or implies that they have
one, a field it points to included. A field that asks for such a
detail carries only what Form answers or Disclosure is theirs (below) lets in.
Otherwise it is left for them as Form answers says, and nothing beside it or
anywhere else says more of the detail than that note may. A posting's line on such
a fact is still listed as theirs to answer (The first response). No letter or answer
volunteers one, and none is ever proposed or drawn from memory
(`evidence-conventions.md` §6).

- **A quote that holds one** leaves it out, marked "…", only where what remains still supports the claim at the same scope and attribution, and the paragraph built on it carries the sentence without it, the one cut a sentence of theirs may take. Otherwise the sentence stays out, and the claim it carried is a slot.
- **Disclosure is theirs.** Where the candidate asks for one in the letter or a field, or has already written it into their own draft, support the decision they made: say plainly that it is optional, never widen it, and let memory add nothing. A figure they give for a salary field, or a date or notice they state for a start-date field, is that permission for that field alone: that field's row, its Traces to cell and the inventory entry it draws on may carry it, and nothing else does.

## A CV and a letter together

A request for a tailored CV and a letter or answers gets both in one response,
built from one claim inventory.

- **The first in full:** the one the candidate calls their priority, or else the first they asked for, with everything it owes: for a CV, SKILL.md's Step 2; for a letter or answers, The first response.
- **The second as a complete first-pass draft:** its rows, every one traced and `pending your approval` or `proposed` with its sources, and its read-through or draft resume. It shares the first's claim inventory, its account of what the posting asks for and its prohibited-claims list, naming them rather than repeating them, and adds only what is its own, such as a CV's parse-safety check. Where the CV comes first, the claim inventory is delivered once, with the letter's or answers' rows, since SKILL.md's Step 2 shows none, and the coverage map serves as their account of what the posting asks for.
- **Every letter or answer row traces to the candidate's own sentences,** never to a pending CV row: an edit they have not approved is not evidence.
- **One closing run after both:** one upgrade menu, at most three questions across both, and one watch-out line, last.
- **With no posting,** one assumption line opens the response, the first deliverable's, naming the target and that no posting was given; the second states none.
