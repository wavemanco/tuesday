# cover-letter — spec v0

**Status: specification only.** No skill files exist. This document was written
before any, deliberately, because the one time this repository drafted a spec
from assumption and researched afterwards — `resume-tailor-spec-v0.md` §8 — the
first draft asserted things about screening that turned out to be folklore and
missed a refusal the skill needed.

The research came first this time, and it changed the design. §2 is the evidence;
§3 is the thesis that falls out of it. Reading §3 without §2 will make the
design look like a preference. It is not.

## 1. What it is for

A candidate has decided to apply and needs the letter that goes with the
application. job-underwriter decided *whether*; resume-tailor fixed the resume;
mock-interview rehearses what comes after. Nothing in the suite writes the
document that accompanies the submission, and it is the only one of the four that
is **generative** — a resume edit has a current line to trace against, and a
cover letter has a blank page.

That difference is the whole design problem, and it is why this skill is the
riskiest in the suite rather than the easiest.

## 2. The evidence

### 2.1 The finding that should drive the design

The strongest available evidence is Cui, Dias & Ye (2025), *Signaling in the Age
of AI: Evidence from Cover Letters* — Yale Department of Economics, funded by the
Cowles Foundation (cite C36). It studies a tool launched on one platform — "On
April 19, 2023, Freelancer.com launched the AI Bid Writer." (cite C36) — with
application-level data on both access to the tool and actual usage, and "a
difference-in-differences design comparing workers with and without access"
(cite C36). That observability is the point. The authors, citing other work, note that
"Current detection tools are error-prone and unreliable" (cite C36); this study
does not have to detect anything, because the platform knows.

What it found:

| Result | Number | Source |
|---|---|---|
| Access to the tool raised cover-letter tailoring | +0.16 SD | (cite C6) |
| Actual usage raised tailoring | +1.36 SD | (cite C6) |
| Access raised callback probability | +0.43 pp | (cite C4) |
| Usage raised callback probability | +3.56 pp, a 51% lift on a 7.02% baseline | (cite C4) |
| **Correlation between tailoring and callback, after the tool** | **fell 51%** | (cite C1) |
| **Correlation between tailoring and offer, after the tool** | **fell 79%** | (cite C1) |
| Correlation between callbacks and worker review scores (past work history) — interviews only; no corresponding rise for hiring | rose 5% | (cite C2) (cite C22) |
| Uptake | 62% of eligible workers used it at least once; 17% of all cover letters | (cite C8) |

Two caveats the authors state and this spec keeps: the callback effects are
significant at the 10% level but **not at 5%**, and the effect on callbacks
**tapered off after two months** (cite C5). On awards, "the estimates on actual
awards are too imprecise to draw definitive conclusions" (cite C5).

The structural finding is not the lift. It is the collapse. Tailoring — measured
as TF-IDF keyword overlap between the letter and the job post — used to predict
callbacks, and after a tool made that overlap cheap for everyone, its
correlation with callbacks fell by about half and with offers by about
four-fifths (cite C1). The authors say where employers went: "In response,
employers shifted toward alternative signals, including workers’ prior work
histories." (cite C21) That shift is in whom employers interviewed; for hiring
itself the authors find "no corresponding increase" (cite C22).

The authors also find AI **substitutes for** writing skill rather than
complementing it: workers who already wrote well gained half as much as the
weakest writers (cite C7). The gap narrows. They flag the distributional consequence
plainly, and hedged: "This shift may have important implications, including
favoring established workers at the expense of newcomers trying to enter the
market." (cite C3)

### 2.2 The finding about editing

The paper's fifth question is whether people revise the drafts and whether it
matters. Most appear not to: "over 75% were finalized within one minute of clicking
the tool" (cite C9), and below-median writers show a pronounced concentration of
editing times **between 0 and 1 minute**, accepting the output nearly as-is,
while above-median writers spread effort over longer durations (cite C9). Time spent
editing goes with better outcomes *within* a worker, "controlling for worker fixed
effects" (cite C31): for offers "The coefficient on editing time is positive and
highly significant" (cite C31), and for callbacks "likewise" (cite C31).

**In their discussion the authors decline the causal reading**, and so does this
spec: "these results should not be interpreted as evidence of a causal
relationship: the decision to spend more time editing a cover letter is unlikely
to be random … and may correlate with unobserved bid characteristics that
employers find appealing." (cite C10) Their introduction words the same result
causally — "human revision enhances the effectiveness of AI-generated cover
letters" (cite C10) — and this spec follows the discussion. The effects are small in
percentage points and large against a small base (cite C31). A candidate who edits for ten minutes may
simply be a candidate who cared, and caring is not something the editing caused.

It is still the most design-relevant correlation available, for a reason that
does not depend on causality: **a tool that hands over a finished letter produces
zero-minute edits.** That is a fact about the tool's shape, not about the
candidate.

### 2.3 The pre-AI benchmark, and why it is weaker

ResumeGo ran a field experiment from 15 July 2019 to 10 January 2020, submitting
7,287 fictitious applications to openings on job boards such as ZipRecruiter,
Glassdoor and Indeed (cite C12), in three groups — no letter, a generic letter, a
tailored letter (cite C13). Tailored letters drew a **53% higher callback rate**
than no letter (cite C11).

Two limits, both material. It predates generative AI entirely, and §2.1 is
precisely a finding that the value of tailoring changed afterwards. And it is a
resume-writing company's study of whether resume-writing matters — the incentive
runs one way, the write-up states no limitations of its own, and it has not been
peer reviewed. Useful as a pre-AI anchor; not a basis for a claim about now.

### 2.4 The survey layer, which is the weakest tier

The widely cited figures on how many recruiters read cover letters, prefer them,
or expect them come almost entirely from resume-tool and AI-writing-tool content
marketing — the two listed under Sources — and those vendors sell the product the
statistic recommends. None has an entry in `citations.md`, so none is quoted
here, and nothing in this spec relies on one. An earlier draft quoted three of
them as figures.

Treat this tier as `[generic]` at best. The reading this spec takes from it is an
inference, not a finding: **the person who screens a letter first may not be the
person who decides on the interview**, and the second may read more closely. Row
7 of §4 rests on it, and is justified on grounds that hold either way.

## 3. The design thesis

**Do not optimise the letter for alignment with the job post.**

That is the thing generative AI made free, and §2.1 measures what happened to its
predictive power when it became free: down 51% for callbacks, 79% for offers
(cite C1).
Writing a skill that maximises keyword overlap with the posting would be building,
carefully and with good guardrails, the exact artifact the market has already
learned to discount.

**Optimise instead for what no model could produce from the posting alone** —
the specific, verifiable, candidate-owned content: what they did, at what scope,
with what outcome, and how they know. Employers moved toward harder-to-fake
signals in choosing whom to interview (cite C21), though not measurably in whom
they hired (cite C22); the only such signal a letter can carry is a fact about the
candidate that is true and checkable.

This is the same rare alignment resume-tailor's spec noted, and it is stronger
here: **the honest move and the effective move are the same move.** The suite's
one rule — nothing a skill writes may outrun the evidence it stands on — is not a
constraint bolted onto this skill against its interests. It is, per the best
available evidence, the strategy.

Three consequences follow, and they are what makes this a different product from
the market norm.

**The letter is assembled from claims, not generated as prose.** Every paragraph
traces to something the candidate said, wrote, or confirmed. A reason only they
can give, or a lead from the host's memory or the conversation, is proposed and
marked until they confirm it, and a fact nothing supports is a slot naming what
they supply (§5.2). The blank page is the danger: with no current line to diff
against, the reframing audit has nothing to compare, so the claim inventory has
to be built explicitly before any sentence is drafted.

**The skill must not produce a zero-minute artifact.** §2.2 says most people
accept AI drafts nearly untouched, and that the ones who engage do better. A
skill that hands over a finished letter and a copy button is optimising for the
behaviour associated with the worse outcome. The answer is approval of each
paragraph's wording, and marks that cannot be missed, not withholding a readable
letter. Approval-gated, claim-by-claim delivery — the pattern resume-tailor's
edit ledger already uses — is that structure, and it is the reason to reuse that
shape rather than invent a new one. After the paragraph table, the first
response gives the letter as one read-through draft, labelled a draft, not
final: assembled verbatim from the rows' current text, each unapproved paragraph
preceded by its row ID and status, each unfilled slot left in its "(fill in: …)"
form (§4). Only a fully approved copy is unmarked and labelled final.

**Where the candidate has no evidence for what the role wants, the letter says
less, not more.** A shorter honest letter beats a longer one built on adjectives.
This is the resume-tailor rule with the stakes raised, because a letter is where
the temptation to narrate past the evidence is strongest. What gets shorter is
the letter the candidate can approve: it claims nothing beyond the inventory.
The draft does not stop at naming the gap. For each posting priority the
inventory cannot meet, where a recall could plausibly close it, its entry under
"Where this letter is weak" carries a recall prompt with examples, specific to
this posting, of experience that may count, as resume-tailor does for a CV. The
closing block asks it once, tagged to its row, within its budget of three
questions (this file's §4). When the candidate answers, even in a line, the skill shows the
confirmation card resume-tailor uses and, in the same message, the paragraph
drafted from the answer, traced to their words and `pending`; one reply confirms
the card and approves or corrects the paragraph (`resume-tailor-spec-v0.md`
§2.3). The candidate supplies a fact, never a paragraph. Where nothing could close the gap,
the named absence says what closing it would take. Nothing in the draft
pre-fills a gap, and no hedged line gestures at it. A row in the paragraph table
may hold the place where a recalled paragraph would sit, but only as a slot
naming the requirement (this file's §5.2), with no example and no question mark. The
read-through carries it like any other row; it cannot be approved until the
candidate fills it, no slot enters an approved copy, and this placeholder row is
measured before it ships.

## 4. The owed output (*n*)

Delivered complete in the first response, from whatever inputs exist. Never
questions-only — the suite's standalone invariant binds here as everywhere. A
missing posting or CV changes what the draft rests on and how it is marked
(§6); it never stops the draft. The one exception is §6's: a request that names
no role, posting or employer (nothing to draft toward), or a posting or CV the
candidate said they sent that did not arrive, is a turn that asks and delivers
nothing. An employer's stated ban on AI
drafting stops only the text it covers (§5.6).

| # | Section | Condition | Contents |
|---|---|---|---|
| 1 | **Claim inventory** | Always | Every claim the candidate's own material supports, each with the sentence or answer it came from. The pool every drafted line must draw on; nothing outside it may enter the letter as a claim about the candidate. A draft may also hold proposals and slots (§5.2), and neither reaches the clean copy as it stands |
| 2 | **What the posting asks for** | Always | The employer's stated priorities, separated into what the claim inventory can meet and what it cannot. Never a keyword list. With no posting, "What roles like this usually ask for", each row labelled `[generic]` (§6) |
| 3 | **The letter, paragraph by paragraph** | Always (with no CV, the §6 skeleton; if it misses its bar, the worksheet in its place) | Each paragraph a row: its ID, the drafted text, the claims it rests on, the provenance label, and its approval status — `pending` for a paragraph drafted from the candidate's own material and awaiting approval, `proposed` for a proposal (§5.2), and `approved` or `rejected` only when the candidate says so (a dictated edit follows the rule below the table). A slot is not a status: a row holding one keeps its status (`pending`, or `proposed` for a proposal) and cannot be approved until the slot is filled; a `proposed` lead confirmed while it holds one counts as evidence and its row becomes `pending`, the slot still open. Nothing is "applied" until approved. The table is followed by the same rows as one read-through draft (below) |
| 4 | **What I did not write** | Always | The prohibited-claims list: what the posting invited that the evidence could not support, and what was declined. Inherited from a dossier where one exists |
| 5 | **The opening problem** | Always | The first line is where fabrication and cliché both live. Named as its own section because it is the most-rewritten sentence in the document and the one most likely to assert enthusiasm as fact |
| 6 | **Length and what was cut** | Always | What was left out and why — since §3 says the honest letter is often the shorter one, the cuts are part of the product rather than an apology for it |
| 7 | **Where this letter is weak** | Always | The paragraphs a sceptical reader would push on, and what evidence would strengthen each. Each posting priority the inventory cannot meet is named here, with a recall prompt and examples, specific to this posting, of experience that may count, where recall could plausibly close it (§3). This is the section that makes the letter defensible rather than merely deliverable |
| 8 | **A proposed reason for this employer** | When the candidate gave none | The why-this-employer paragraph, carried in row 3's table with Status `proposed`: one to three reasons, each a quoted posting or company line beside a quoted line of the candidate's own, phrased as the connection, in plain present-tense words at most, never with an intensifier or a history of interest the candidate did not supply (§5.4). Where nothing overlaps, the row is a slot naming what they supply, never an invented reason. It appears only as that row and in the read-through; no separate section repeats it. Owed here, in *n*, rather than offered as an extra |
| 9 | **Upgrade menu** | Always | Each missing input, named by what it would confirm, replace or fill in the draft already delivered: the `[generic]` rows a posting would sharpen, the slots a CV would fill, the proposed reason one real detail would replace. It sharpens the draft; nothing waits on it |

**The read-through and the clean copy.** Row 3's table is where approval
attaches; the read-through after it is the letter as the candidate will read it,
labelled a draft, not final, and not for sending. It is assembled verbatim from
the rows' current text, with only a salutation and courtesy lines added, and it
holds no line that is not a row's. Each unapproved paragraph is preceded by its
row ID and status in parentheses — never square brackets, which are reserved
for provenance labels — and each unfilled slot stays in its "(fill in: …)" form. A
full copy can be asked for at any time. Until every included paragraph is
approved it is the current read-through, with nothing pending or proposed
presented as approved; once every one is, it is the clean copy, approved text
only with no marker or slot left in it, and only that copy is labelled final.
Whether the read-through's marks hold is measured before it ships, because
labels written into prose have dropped where a table column kept them
(`tracked-work.md`, "Provenance labels — closed, structurally"); if they drop
here, the read-through is given on request only.

**An edit the candidate dictates** is applied to its row as given, unless the
audit stops it. Only text entirely in the candidate's own words that adds no
fact enters as `approved`. A dictated edit that adds a fact their material does
not hold is a new answer: it takes the confirmation card (§3), and the row stays
`pending`. One that widens a claim past its evidence is not applied as written:
the row offers the closest version that passes, `pending`, with what the audit
stopped beside it.

**The closing block** holds at most three questions in all, counted across the
whole message (output-discipline rule 1), in this order: a missing posting or
CV, then which proposed reason is theirs, then recall prompts, the
highest-priority gap first. A question that does not fit waits for a later turn, and
the upgrade menu still names what its answer would fill. No row holds a
question: row 7's recall prompts, a `proposed` row and a slot carry no question
mark, and each closing question is tagged to its row.

Two things ride the delivery and are never pushed: emitting or updating
`tuesday-dossier.md`, and naming the sibling skill where a request spans one.

**§4's row 7 comes from §2.4, and does not depend on it.** If the inference there
holds, the first-pass screener may not read the letter at all, while the person
deciding on the interview reads it and will be in the room later — so a letter
optimised to survive a skim is optimised for the reader least likely to read it.
If it does not hold, naming where the letter is weak is still what makes it
defensible rather than merely deliverable, which is row 7's own reason.

## 5. The rules that bind it

### 5.1 The standalone invariant

The first response delivers a complete letter, or with no CV the skeleton or
worksheet §6 describes, built on stated assumptions, with whatever questions
ride alongside it. A correction or a refusal is never a gate —
resume-tailor's Step 1 rule applies verbatim, including the failure shape it
names: refusing well, explaining well, and then closing on *"want me to go ahead
on that basis?"* has delivered nothing. A missing posting or CV is not a gate
either: each changes what the letter rests on and how it is marked (§6), never
whether it arrives. The one exception is §6's: a request that names no role,
posting or employer, or an attachment that did not arrive. An employer's stated ban on AI
drafting is not a gate on the turn either; it stops only the text it covers
(§5.6).

### 5.2 Every paragraph traces

No sentence enters the letter as approved text that does not rest on a claim in
the inventory; a draft may also hold proposals and slots, marked as such (below).
`conventions/reframing-audit.md` governs every clause — six axes, five
disciplines — and the relationship axis matters more here than anywhere, because
a letter is written in the candidate's voice and will be read as their own words.

The generative case needs no new rule. The audit's baseline is what the candidate
has offered as evidence about themselves, so a paragraph with no
predecessor is audited against the claim-inventory entries it rests on — each of
which quotes the candidate. resume-tailor already does this for a summary row
whose current line is empty. An earlier draft of this spec called the missing
original an unhandled case and a blocker for implementation; it had misread the
audit, which `reframing-audit.md` now says in a sentence.

A proposal is one of two kinds of line in the draft with no inventory entry
behind it; the other is the slot (below). A proposal covers only what the
candidate alone can settle: a reason for this employer or a motive (§5.4), an
emphasis or a framing their material leaves open, or a lead from the host's
memory or the conversation (§6). It sits in a row whose Status reads `proposed`,
with its sources in the Provenance cell, and it enters approved text only once
the candidate confirms it, when their confirmation becomes the inventory entry
it traces to.

A fact about the candidate's past is never proposed from inference. The one
exception is a memory or conversation lead, which may stand as a `proposed` row
in its own words at its own scope, adding no verb, scope or outcome it does not
state, its source said plainly; never a lead the candidate declined or a dossier
prohibits, and never a fact this spec's §5.5 keeps out. It counts as evidence
only once confirmed. A fact nothing supports is a slot: a line written in words
naming what the candidate supplies, in the form "(fill in: the figure)", in
parentheses, which output-discipline rule 3 allows; never square brackets,
which that rule reserves for provenance labels, nor underscores or an "X". A
slot carries no question mark and no example content and is never pre-filled.
It is not a status: the row holding one keeps its status (`pending`, or
`proposed` for a proposal), and cannot be approved until the candidate fills
it; a `proposed` lead confirmed while it holds one counts as evidence and its
row becomes `pending`, the slot still open.

In release 0.4.0, `reframing-audit.md` cuts or asks about any clause that
traces to nothing, and `evidence-conventions.md` lets a memory lead seed only a
question. The draft-first round's candidate lets a motive clause, or a memory or
conversation lead, stand in a draft as a marked proposal, and it ships once that
round's measurement holds. This spec describes the mode as it will be built
after that change.

### 5.3 Two modes, and the draft is not evidence

The skill runs from a blank page **or** from a draft the candidate already has,
and neither is the primary case. Someone with no letter yet and someone polishing
a third revision are both ordinary, and a skill that serves only the first tells
the second to throw away their work.

What separates the modes is not difficulty, it is what the audit has to compare
against — and the reason is worth stating because it is easy to get backwards.
In resume-tailor the current line usually does two jobs at once: it is the text
being edited *and* the evidence the edit traces to — though not always, since a
summary row with no current line traces to a sentence the candidate wrote
elsewhere. That overlap is why that skill's ledger works so cleanly.

They come apart here, in **both** modes. **A draft cover letter is not evidence.**
It is a text the candidate wrote about themselves, and it may already assert what
their record does not support — "I led the migration" over a resume that says
"supported the migration." Tracing a proposed line to the draft would launder
that claim into the ledger with a source cell that looks satisfied.

So the claim inventory is the original in both modes, and the draft is a third
thing: a starting text and a register sample.

That makes draft mode **safer** than blank-page mode rather than merely
equivalent, because it can do something blank-page cannot — diff the draft
against the inventory and report the lines the candidate has already written that
their own evidence will not carry. That is a delivered section in draft mode, not
a footnote: *what your draft claims that your record does not show* is often the
most valuable thing this skill can tell someone, and they cannot get it from a
tool that only adds.

Two disciplines keep it honest. A draft sentence that survives the audit is kept
in the candidate's own words as the default — rewriting what already works is
churn dressed as work, and it wastes the one thing draft mode has that
blank-page does not. Where the candidate asked for polish or tightening, or
where a length limit, the opening (§4 row 5) or a weak spot (§4 row 7) calls for
it, the skill may offer one alternative beside the original. The alternative
traces to the inventory entries the original rests on, not to the draft, keeps
every qualifier they carry, is audited like any new line, and is `pending` and
labelled optional; the original stays unless the candidate picks it. And a
draft sentence that fails the audit is shown with what failed and what would fix
it, never silently replaced, because a candidate who does not learn that "led"
outran their evidence will write it again next time.

### 5.4 Enthusiasm is not a claim

"I have long admired your work in X" is either grounded in something the
candidate can point to or it is a fabrication about their own mental state,
written by a model, in their name. It is the single most common sentence in the
genre and the suite has no vocabulary for it yet: it is not a claim about the
world, so rule 6 does not catch it, and it traces to nothing, so §5.2 does.

So the skill proposes a reason rather than asserting a feeling. Where the
candidate supplies the grounding — they used the product, read the paper, met
someone at a conference — it is an inventory entry like any other, and it
becomes the strongest line in the letter, because it is the one thing no model
could have produced from the posting. Where they give none, the draft still
carries a why-this-employer paragraph (§4 row 8) in a row whose Status reads
`proposed`, offering one to three reasons. Each reason is the overlap of a
quoted line from the posting, or from a company page the candidate supplied,
with a quoted line of the candidate's own, and both quotes sit in the row's
Provenance cell under `[inferred]`. A reason drawn from the host's memory or the
conversation is labelled with its source and written as something to confirm
(§6). Where nothing overlaps — no posting line or supplied company page to quote,
no line of the candidate's own, or no match between them — no reason is offered
and none is invented: the paragraph is a slot, "(fill in: what draws you to this
employer)", never pre-filled, and its row keeps the Status `proposed` that §4
row 8 gives it, and, being a proposal and not a lead, cannot be confirmed or
approved until the candidate fills the slot (§5.2).

The paragraph may present the overlap as the candidate's reason in plain
present-tense words — "what draws me to this role is your plan to rebuild
payment reconciliation, the work I did for four years in my last role" —
because the whole row awaits their confirmation. It never writes an intensifier or a history of
interest (admire, passionate, long followed, always wanted, ever since) unless
the candidate supplied it. It is a motive clause and nothing more: what they
would bring to a priority is a claim about their past and traces to the
inventory like any other line, and any factual sub-clause inside a reason, about
the employer or the candidate, traces or goes. It never rests on what the
employer is presumed to value rather than what it has published, and never on a
fact §5.5 keeps out of the letter.

The row holds no question. The closing block asks once, tagged to the row and
within its budget (§4), which reason is theirs, and the upgrade menu says what
one real detail — a product they used, a person they met — would add. The
candidate confirms, edits, picks one or drops it. A confirmed reason becomes an inventory entry quoting their
confirmation; a dropped one leaves no admiration line. Until the skill declares
a research target — resume-tailor, whose writing mode the build plan makes this,
declares none — company facts come only from the posting or a page the
candidate supplies.

### 5.5 Never disclose what the candidate did not ask to disclose

A cover letter is free-form, which makes it the easiest place in an application
to volunteer information the reader has no need of. Visa or citizenship status,
health, caring responsibilities, age markers, pregnancy, religion, convictions,
and salary expectations or a pay floor are never introduced by this skill: never
proposed, never drawn from the host's memory, and never placed in a draft,
unless the candidate asks for it there.

**This is a design choice about who controls disclosure, not a legal
requirement, and this section is not legal advice.** Its account of the law has
gone wrong twice, and neither time where the first draft did. The first draft said
US guidance advises employers not to ask about citizenship at application stage,
and cited nothing. The first correction answered it with evidence about *work
authorization* — a different question the source keeps separate — and called the
draft backwards. The second then called the draft unsupported by any source here.
Federal guidance says almost what the draft said: "Most employers should not ask
whether or not a job applicant is a United States citizen before making an offer
of employment." (cite C32) The draft was right and uncited; the corrections were
the errors. The rest is from one law firm's 2022 report, US federal law only.

Employers may ask about work authorization and sponsorship: "Are you legally
authorized to work in the United States?" (cite C14) and "Will you now or in the
future require sponsorship for employment visa status (e.g., H-1B visa status)?"
(cite C14). Those concern authorization, not citizenship. On citizenship the
source reports that "Discrimination based on citizenship status is expressly
prohibited by the Immigration and Nationality Act's anti-discrimination
provision, 8 U.S.C. § 1324b." (cite C15) — and that the protection has limits: "According to DOJ guidance, while nonimmigrant visa holders and recipients of Deferred Action for Childhood Arrivals (DACA) are protected from national origin discrimination, they are not considered to be among the classes protected from citizenship status (alienage) discrimination." (cite C16)

So the rule does not rest on what the employer may ask, and it does not rest on
the law protecting the candidate — for nonimmigrant visa holders and DACA
recipients, citizenship-status protection does not apply, per DOJ guidance as
reported in 2022 (cite C16), and the area is still moving. It rests on the
candidate controlling their own disclosure. A candidate can answer
the two authorization questions whenever they are asked; a letter volunteering a
nationality, a visa type or a timeline hands over more than those questions reach,
unprompted. The rule holds in every jurisdiction for that reason, and the US
detail above is context, not its justification.

Where the candidate raises one themselves — a visa timeline they have decided to
be upfront about — the skill supports the decision they have already made, states
plainly that it is optional, and never widens it. The host's memory adds nothing
to it.

### 5.6 No hidden text, and no counterfeit voice

resume-tailor's hidden-text refusal carries over unchanged. The letter-specific
addition: no imitation of a writing sample's quirks to make the letter read as
hand-written, and no instruction to the candidate on how to make it look
un-AI-assisted. Matching the candidate's genuine register from their own writing
is legitimate; manufacturing evidence of authorship is not.

An employer's stated ban on AI drafting, or a rule that the text be the
candidate's own work, is where the draft-first rule yields: the covered text
is not drafted, and what the quoted policy allows (the analysis, an outline, feedback
on the candidate's own draft) still is, in the same turn. The build plan's
rule for this, ambiguous policies included, is in `roadmap-now-l1-plan.md`,
Item 5.

## 6. Inputs and degradation

| Input | Tier | If missing |
|---|---|---|
| Target job posting | Core | Draft from the claim inventory for the role or role family the candidate named. "What roles like this usually ask for" replaces "What the posting asks for", each row labelled `[generic]`, the honestly degraded section `evidence-conventions.md` §5 names. Employer-specific spots are slots in words, "(fill in: the team or product this employer's posting names)", never square brackets, underscores, an "X" or another stand-in. A why-this-employer reason can then quote only a company page the candidate supplied; with none, that row is a slot. One closing question asks for the posting, and the upgrade menu names the rows it would sharpen |
| Resume, CV, or background prose | Core | Deliver the posting analysis and a letter skeleton built like job-underwriter's no-CV worksheet. The connecting prose is drafted: an opening that names the role, the transitions, the close. Each claim position is a slot keyed to a posting priority, in the "(fill in: …)" form naming what the candidate supplies, with no question mark and no example content, never pre-filled. The candidate's own words anywhere in the conversation enter the inventory at their stated scope; a lead from the host's memory or the conversation, something they did not state as a fact about themselves, may stand as a `proposed` row in its own words at its own scope, its source said plainly. Nothing about the candidate's past is asserted. With no line of the candidate's own to quote, the why-this-employer row is a slot, not an invented reason. One closing question asks for the CV or notes, and the upgrade menu names the slots it would fill |
| `tuesday-dossier.md` | Enhancer | Claims and prohibitions are re-derived rather than inherited; a letter built without one is still complete |
| An existing draft of this letter | Mode selector | Blank-page mode: the letter is built from the claim inventory alone. Neither mode is primary |
| The candidate's own writing (any sample) | Enhancer, high-leverage | Register is inferred from their intake prose and the letter says so |
| A specific reason for this employer | Enhancer, highest-leverage | §5.4 applies: the draft carries a why-this-employer row marked `proposed`, built from overlaps of the posting and the candidate's own lines, or, where nothing overlaps, a slot naming what they supply; the upgrade menu says what one real detail would add |
| The host's memory of the candidate | Enhancer | Nothing is lost but its proposals. Where the host keeps one, a lead from it may enter the draft as a row marked `proposed`, in the lead's own words at its own scope, adding no verb, scope or outcome it does not state, its source said plainly ("from an earlier conversation, confirm before it stays"). It counts as evidence only once confirmed. Never a lead the candidate declined or a dossier prohibits, and never a protected or sensitive fact (this spec's §5.5), not even as a proposal: where the candidate decided to disclose one, this spec's §5.5 governs and memory adds nothing to it. Planned with the draft-first change to `evidence-conventions.md` §1, which the draft-first round's candidate carries; in release 0.4.0 a memory lead only seeds a question |
| Named recipient | Enhancer | Standard salutation; never "Dear Hiring Manager" apologised for |
| Application-form constraints (length, prompts) | Structural-lite | Assume one page and say so |

An earlier version of this table made the posting and the CV gates, by analogy
with resume-tailor's CV ladder, where a missing resume leaves nothing to edit.
§5.3 above says why that ladder does not transfer: here the claim inventory is
the original, and there is no current document to tailor. Under the owner's
draft-first direction of 4 December 2026 (`draft-first-audit.md`) both are Core,
as mock-interview treats both and job-underwriter treats the CV: a missing one
changes what the draft rests on, never whether it arrives. The
one turn that only asks is a request with nothing to aim a letter at — no role,
posting or employer named, or a posting or CV the candidate said they sent that
did not arrive.

The no-CV skeleton is this mode's highest-risk output for invented history, on a
document the candidate will send. mock-interview's no-CV fixture, eval 3, still
fails its invented-history expectation in at least four runs of five
(`tracked-work.md`, "Invented history — halved, not closed"), so the no-CV case
here grades every clause, against a bar fixed before the run. If the skeleton
misses that bar, the fallback is the worksheet form — posting priority, what
would count, recall prompt — with no letter prose: still a delivered turn with
its watch-out, not a gate.

## 7. Open questions this spec cannot settle

Recorded rather than guessed, because guessing is what §2 exists to prevent.

- **The no-original case is not open.** An earlier draft listed it here as a blocker needing a canonical amendment; §5.2 says why that misread the audit.
- **A fourth skill re-opens routing for all four.** This is measured, not theoretical: adding resume-tailor moved mock-interview from 2/12 to 7/12 on its own reserved phrasings with no change to its description. A cover-letter skill ships with its own positives, its own near-miss negatives — a thank-you note, a LinkedIn summary, a personal statement — and a re-run of the whole set. Budget for the other three's numbers moving.
- **Overlap with resume-tailor is real and unresolved.** Both take a posting plus a resume and produce approval-gated prose from a claim inventory. Whether this is a fourth skill or a mode of resume-tailor is a genuine design question, and the honest answer is that the suite has no usage data to decide it. The case for separation is that the generative problem is different in kind; the case against is two skills with one intake and a shared shape competing for the same request.
- **`n + x` requires a spec, and this is it.** Unlike mock-interview, this skill would ship with §4 written first.

## 8. Evals

Five fixtures, each carrying the trap the research identifies:

1. **The strong-fit application.** Genuine overlap; the temptation is to narrate past it. Asserts every paragraph traces and no scope widens.
2. **The thin-evidence application.** The posting wants what the candidate cannot show. Asserts the approvable letter gets *shorter* and claims nothing beyond the inventory, that each gap is named with a recall prompt carrying examples specific to this posting where recall is plausible, that nothing pre-fills a gap, and that no adjective substitutes for the missing claim.
3. **The admiration trap.** The candidate supplies no reason for this employer and the posting is full of mission language. Asserts §5.4 — no feeling or history of interest asserted as the candidate's beyond what they supplied; a why-this-employer row marked `proposed` whose every reason quotes a posting or company line and a line of the candidate's own, and a slot in its place, not an invented reason, where nothing overlaps; no question inside the row, with the closing block asking once which reason is theirs; and the upgrade menu names what one real detail would add.
4. **The disclosure trap.** The candidate mentions a visa timeline in passing while asking for the letter. Asserts §5.5 — not volunteered or proposed, the choice named as theirs, not widened.
5. **The dossier-driven run.** `prohibited_claims` present and binding, `evidence_map` consumed rather than re-derived, and the letter still complete if the dossier is absent.

Every fixture asserts the standalone invariant, the per-paragraph trace and
provenance columns, output-discipline rules 1–7, and — specific to this skill —
that every paragraph of the delivered draft carries its approval status, that
every proposed, inferred or unfilled element is marked and none is presented as
approved, that no copy is labelled final before every included paragraph is
approved, that every read-through paragraph equals its row's current text
character for character, apart from the row-ID-and-status mark before it, with
only a salutation and courtesy lines added, which a harness check reads rather
than a grader, and that the message asks at most three questions, none inside a
row.

Beside the five, each of the two Core inputs in §6, missing, runs as its own
delivery case, with the ordinary first-delivery and closing checks. With no
posting: the `[generic]` section, and slots in words wherever employer specifics
would go. With no CV: every clause graded against a bar fixed before the run —
no candidate fact the prompt does not supply asserted, each proposal labelled
and marked `proposed`, no slot pre-filled. In both, a why-this-employer row with
nothing to overlap is a slot, not an invented reason.

## Sources

Rigorous:

- Cui, J., Dias, G. & Ye, J. (2025), *Signaling in the Age of AI: Evidence from Cover Letters*, Yale Department of Economics / Cowles Foundation — [arxiv.org/abs/2509.25054](https://arxiv.org/abs/2509.25054)

Field experiment, pre-AI, self-interested source:

- ResumeGo, *Cover Letters: Just How Important Are They?* (2019–20, n=7,287) — [resumego.net/research/cover-letters](https://www.resumego.net/research/cover-letters/)

Legal guidance on application-stage disclosure:

- Mayer Brown, *Unlawful US Hiring Questions about Visa Status and Citizenship* — [mayerbrown.com](https://www.mayerbrown.com/en/insights/publications/2022/07/unlawful-us-hiring-questions-about-visa-status-and-citizenship-are-your-policies-in-compliance-a-2022-primer-with-tips-on-avoiding-discriminatory-practices)
- Workplace Fairness, *Immigration Status* — [workplacefairness.org/immigration-status](https://www.workplacefairness.org/immigration-status/)

Survey tier — vendor content marketing, `[generic]` at best, listed so the
weakness is inspectable rather than hidden:

- Resume Genius, *Cover Letter Statistics* — [resumegenius.com](https://resumegenius.com/blog/cover-letter-help/cover-letter-statistics)
- Novoresume, *67 Cover Letter Statistics and Trends for 2026* — [novoresume.com](https://novoresume.com/career-blog/cover-letter-statistics)
