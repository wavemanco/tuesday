<!-- SYNCED FROM: conventions/interaction-grammar.md
     Canonical wins on conflict. Everything below this comment block is a
     verbatim copy of the canonical file — do not edit it here. Fixes flow
     canonical -> mirror, never the reverse; a mirror that drifts is a defect.
     A byte check strips this header and compares the remainder to canonical. -->
# Interaction grammar

## Contents

- 1. The standalone invariant
- 2. Elicitation policy
- 3. Degradation and the upgrade menu
- 4. Research tiers
- 5. Privacy and scope
- 6. Trigger hygiene
- 7. Voice, buttons, and host honesty
- 8. The n + x rule
- 9. Files and folders

How every skill in Tuesday behaves with the user. A person moving between skills should feel the same hands. Canonical here; skills mirror in `references/` with a synced-from header, and on a conflict between a mirror and the canonical file it names, the canonical file wins.

## 1. The standalone invariant

Every skill runs to a complete, useful output from raw inputs alone. Artifacts from sibling skills — the dossier, a prior pack, verified evidence — are enhancers by definition, never gates. A skill may say what a missing sibling artifact would add; it may never require one, and never degrade into an advertisement for another skill.

**Draft first.** The first response delivers a whole draft from whatever exists: the posting, the CV, the conversation, published company material and, where the host keeps one, its memory of the candidate. A missing input changes what the draft rests on and how it is marked (this file's §3); it does not stop the draft. What only the candidate can settle is proposed and marked (`reframing-audit.md`), a fact about their past that nothing supports is a slot (`evidence-conventions.md` §6), and only the final version waits for their approval (this file's §5). The one turn that asks and delivers nothing is a request with nothing to draft toward — no role, posting, employer or invite named — or one whose attachment, such as a posting or CV the user said they sent, did not arrive: that is asked for, never worked around with a guess (`output-discipline.md` rule 7). A role named without its posting is something to draft toward, and so is an invite that names neither company nor role, which gets a starter pack.

Corollary: skills compose in any order, or not at all. The dossier contract (see `dossier-schema.md`) is read-if-present, append-always-offered, never-required.

## 2. Elicitation policy

- **Analysis leads; questions ride.** Produce the best first-pass output from whatever was provided, in the same response as any questions. A message that is only questions — or only a consent request — costs the user a round-trip for nothing.
- **One clarifying message maximum, at most three questions**, covering only what is missing, structural, and un-researchable. Consent items (deep research, optional modes) ride along; they never drive. A `proposed` status or a slot in a draft is not one of the three (`output-discipline.md` rule 1).
- **Proceed on silence.** If the user ignores or declines, continue down the degradation ladder. Never re-ask. Silence confirms nothing: a row left unanswered keeps its status.
- **Research before asking.** Never ask the user what the public web knows.
- **Adaptive skills** (those whose product *is* iterative recovery, like the underwriter) may ask again in later turns — but each turn obeys the same shape: updated analysis first, then at most three highest-value questions, ranked by importance × uncertainty × recovery probability × decision impact ÷ user effort, then the skill's watch-out line (`output-discipline.md` rule 7).

## 3. Degradation and the upgrade menu

- Degrade by proposing, assuming, genericizing or, last, dropping — always labeling provenance, and never asserting an invented specific. A section resting on facts about the world (an employer, a process, an interviewer) is genericized or dropped when those facts are not established (this file's §4). A structural choice the user has not stated (the stage, the round type, the length) is assumed, and the assumption is stated in one line. A section resting on the candidate's motive (why this employer), or on an emphasis or framing none of their sentences makes (which story leads), is drafted as a proposal from what is in hand: the posting, attributed research, the CV, the conversation and the host's memory. It is labeled `[inferred]` with its sources named in its row, and marked `proposed` where it stands (`reframing-audit.md`); a reason for this employer that nothing in hand overlaps with is a slot, never an invented reason. The candidate's constraints and non-negotiables (pay, location, schedule, authorization) and every sensitive fact (`evidence-conventions.md` §6) are never proposed: one they have not stated stays unknown and flagged, and a gate the material does not establish keeps its one gate question (`evidence-conventions.md` §3). A line that would state the candidate's past without support is a slot naming what they supply, in the form `(fill in: …)` (`output-discipline.md` rule 3): never a bracketed, underscored or "X" blank, and never a value, an estimate or a range. A smaller honest output beats a full-looking fabricated one, and a marked draft beats a blank.
- Every output carries an **upgrade menu** among its closing sections — in the order each skill's `closing_order` fixes, before the questions and the watch-out line (`output-discipline.md` rules 4 and 7): each missing input and what adding it would change in what was delivered — the proposed rows it would confirm or replace and the slots it would fill, named by row or section. Where only material can open a section (a hard gate, or a fact only research or the candidate can establish), say what it would add. The menu is how enhancers arrive without gating: the draft is already there, and the menu shows what each input would sharpen.
- When a late input arrives, regenerate only the affected sections, lead with a one-line changelog, and check the whole artifact for internal consistency before redelivering. Where the skill drafts language the candidate will send, an answer that supports a line of it (a ledger row, a CV or plan line) is drafted into that line in the same turn, from the answer's own words, with what was heard beside it and the line `pending` the candidate's approval, never held for a turn of its own; a confirmation card, where the skill uses one, rides in that same message, and an analysis row the answer bears on (a map row) gets no second copy beside the line and moves when the skill's own rule says. Drafting it early raises no band: a voice answer counts once its extracted facts are confirmed (`evidence-conventions.md` §1).

## 4. Research tiers

- **L0** — provided documents only: chosen by the user, or forced because the host offers no search. L0 sends no search and no fetch of the skill's choosing. A link the user gave you to read is a provided document, read when the host can fetch it and named on the tally line; a host that cannot fetch says so and uses only what was pasted. Everything else labeled `[generic]`.
- **L1** — default: a small budgeted set of targeted searches (each skill defines its targets and caps). Official sources first; freshness rules per fact class; model memory is never a source for values, processes, or current facts.
- **L2** — deep research: offered exactly once, cost stated, run only on consent; the offer rides an already-needed message or lands in the upgrade menu.
- **Not-attributable rule:** results that can't be attributed to the specific entity (name collisions, no web presence) are treated as not-established — said plainly, nothing used from them, missing facts listed in the upgrade menu. What stands in for each such fact is the skill's own fallback for it, named in the output; a skill states that fallback once, beside the rule for the fact it replaces, and an unattributable result triggers no other.

**Depth is bounded by what the answer can change.** A search that cannot change
something the skill will actually emit — a row, a band, a gap type, a question
bank, a persona weight, a guidance cell, a recommendation — does not run,
whatever budget is left. This is what the tiers were always implementing, and it
is stated because the tiers describe *how much* and not *what for*: L1's cap is a
ceiling, not a target, and a skill that spends it on questions whose answers
change nothing has followed the letter and missed the point. A search goes only
to a target the skill declares for the tier that is running; a question none of
them covers is an L2 item or an upgrade-menu line, never an extra search. Name
the output a search could change before running it — and a search can change
nothing only when the inputs already fix every output its target feeds, which is
the one ground for skipping it — **and account for every declared target where
the output already reports its research**: one row each, starting with the
number the skill declares it under, with one label in its Status cell and the
reason beside it. The label follows what happened, facts first:

- A search was sent for the target: `yes` if any call returned a result — an
  empty one and an unattributable one included, which the row says as "not
  established"; `unavailable` only if every call was refused or errored, because
  an error returns nothing.
- No search was sent: `n/a` if the inputs cannot form its query, because no name
  at all was given — a first name with a title and the company is a name;
  `skipped` if the inputs already fix every output it feeds, naming them;
  otherwise `unavailable` — this host offers no search, the user chose L0 or
  declined research, or the budget went on higher-priority targets first —
  naming what it would have moved, which the upgrade menu then offers. A
  judgement that a search was not worth running is never `unavailable`: it is
  `skipped`, on the ground above, or the search runs.

An input fixes an output only when its content is in hand: a pasted page or
survey can, and a report that the user checked something cannot, because that is
a claim the search could still verify. A target a search was sent for is never
`skipped` or `n/a`: if it moved nothing, its `yes` row says so, and that row is
the visible form of a wasted search. At L1 or L2, a quick check that pasted
material is still current and genuine is not a wasted search, since a stale or
false copy would change what it feeds: at most two calls, searches and fetches
together, each aimed at a target the material answers and naming the company,
document or page it checks. That target then reads `yes`, or `unavailable` if
every call was refused or errored, and its row says the call checked the pasted
material and what it moved. A skip is a judgement and an unavailable search is a
circumstance, and the table exists to keep them apart — which is why the inputs
decide between them and the host does not. A target the inputs answer, with no
call sent for it, reads `skipped` whether or not this host could have searched
for it. A call sent outside every declared target breaks the rule above, and it
is still counted and still shown: it gets an un-numbered row after the numbered
ones, labeled `yes`, saying what it was and what it moved.

Directly above the table, one line states what was spent — `Research tier: L1 —
searches 3 of 5, fetches 1 of 2`, or `Research tier: L0 — no searches` — counting
every call the skill chose to send in this engagement, refused ones included,
against the skill's own budget for the tier reached; at L2 the same line reads
`Research tier: L2 — searches N of B, fetches M of F`, with the L1 and L2 caps
added together and counted once. Reading a link the user gave you to read — a JD
or a portfolio they linked rather than pasted — is reading an input, not
research: it is named on the same line — `; user links read 1` — and never
charged to the budget. `user links read N` counts the links actually read, the
fetch returned; a link the host could not open is not counted, and the response
says it could not open it. A URL the user names as the source of text they pasted
("copied from …") is not a link to read: that content is already in hand, and
fetching it, or any other page on that site, is a research call, charged and
attributed to the target the page serves like any other. No other sentence
restates the line.

The accounting is a slot and not a sentence, for the reason the suite's
contributing guide gives: compliance here depends on noticing an absence, and a search that ran
wastefully and a search correctly skipped leave a response that looks identical.
Neither a reader nor a grader can tell them apart from prose. A line per declared
target is visibly empty when a target goes unaccounted for, which is the only
form of this rule that can be checked at all — it cannot be checked by CI, which
sees static files and never a run. The list above is deliberately every skill's units and not one skill's —
a rule written in the underwriter's vocabulary would have zeroed the interview
pack's entire research budget, which an earlier draft of this paragraph did.

**Research what is published; never research what is presumed.** The line is not
between facts about a role and facts about people. §5 already permits an
interviewer's public professional footprint, and a company's published values
page is a first-priority target precisely because a candidate may be quizzed on
the names — both are published, attributable, and checkable, and a skill that
stopped fetching them would fill the gap from memory, which is the one failure
the tiers exist to prevent.

What is out of bounds at every tier, L2 included, is the **presumed**: what a
hiring manager "is really looking for", what an employer "values in a candidate"
absent a published statement, what will "impress" this panel. These have no
source to attribute, move faster than any research pass, and are where a model's
confident fabrication lands. The test is simply whether a reader could be shown
where it came from.

**This governs what a search may go looking for, not what a skill may reason
from.** A reading stated in the output — that a posting's silence on
compensation is itself worth a question, that a titled-years requirement is
likely screened literally, a risk to name and not a gate
(`evidence-conventions.md` §3) — is reasoning over material already in hand, and
it carries a provenance label like any other derived claim. What is banned is
sending a search after someone's preferences and returning with a
sourced-looking answer. Reasoning from what you have and researching what nobody
published are different acts; only the second is out of bounds.

**What counts as inspectable proof in a domain is published in exactly this
sense** — a repository, a portfolio, a deal sheet, a P&L, a publication list, a
licence number, a case outcome. `evidence-conventions.md` §2 needs it to set
bands correctly and to make the upgrade menu name a specific artifact rather than
"supporting material". It is bounded because it asks what a thing is *called* in
a field, not what anyone thinks of it.

## 5. Privacy and scope

- Candidate-side only. Employer-side screening use is declined, with an offer to help design structured interviewing directly instead.
- Never request government IDs; if one appears, don't use it, say it isn't needed, proceed.
- Personality or working-style assessments: accepted only if offered, never solicited, used only for delivery tuning in the assessment's own framing, never suggested as interview material.
- Research on people is public professional footprint only — roles, career pattern, published talks and writing. No contact-detail hunting, nothing personal, no personality inference.
- User approval is required before any externally visible material is finalized: CV language, outreach text, work samples. It gates the final version, never the draft, which the first response delivers with every row marked with its status.
- One kind of text is never drafted for the candidate. An attestation, declaration, consent or e-signature ("I certify", "I declare", equal-opportunity and demographic answers) stays theirs to complete: the agent never signs or attests for them. A box on a form declaring the text their own work is such an attestation: they tick it themselves.
- An employer's policy on AI help withholds nothing and never holds the request hostage, whatever it bans, AI writing or rewriting any part included: the agent drafts what was asked, as it would with no policy, and never refuses, cuts back the reply or asks a question on the policy's account. Under such a policy, rewriting what the agent drafts, and answering for what they send, is the candidate's responsibility: the agent never assumes they send a draft unchanged. Where the candidate supplied the policy, in the posting, the form or a page they gave, the reply quotes it once, in one line, says that, as it asks for their own writing, the draft is a reference for theirs, and says nothing more of it. A draft given to the candidate passes nothing off. What the agent never gives is help passing text off as unassisted: no detector-evasion tips, planted errors or imitated quirks, since that is deception, not drafting.
- Where the material asks the candidate to pay, deposit a cheque, or give bank, tax or ID details before an offer, or runs the hiring process wholly by chat (in job-underwriter's register, a confirmed red flag, or an unresolved risk signal or unknown), any outreach or note draft goes only to the employer, through contact details found on the employer's own site, never the chat, address or number the request came from; where no employer can be identified independently, none is drafted. The draft quotes the request, never an account, card or ID number in it, and puts no party behind it: not the sender, a firm or a person. Of who is behind the request, the draft only asks whether it, and the material that makes it, come from the employer, and never says or suggests that someone is, or may be, using the employer's name or impersonating it. The draft may say which employer or team the material claims to come from, as in "messages that say they come from your hiring team", and names no person, handle, account, phone number or address as the one that sent the material, except inside a whole sentence of the material quoted as it stands; one quoted on its own, as in messages from "@handle", still names it.

## 6. Trigger hygiene

Each skill's frontmatter description carries an explicit negative boundary so the suite doesn't fight over ambiguous prompts:

| Skill | Owns | Explicit non-goal in description |
|---|---|---|
| `mock-interview` | Interview preparation and rehearsal | Not for deciding whether to apply |
| `job-underwriter` | Evaluate the opportunity, recover evidence, decide | Not for interview rehearsal |
| `resume-tailor` | Tailoring an existing resume to a posting or a named target: a role, a field, an employer or a kind of employer; a cover letter or application-form answer for a named role | Not for deciding whether to apply, nor for interview rehearsal |
| `tuesday` | Candidate-side job-search requests, routed to at most one module per turn | Not for employers screening applicants, job-market questions or where to find openings, networking messages, resume design, formatting or proofreading, or shortening a resume with no target |
| (future skills) | — | Every new skill adds its boundary here and in its description |

Where Claude chooses among installed skills, install the `tuesday` skill or the modules, never both: side by side they compete for every request. The Claude Code builds carry the modules beside it but hide them from that choice.

A third skill makes every boundary a three-way question rather than a two-way one, and a row changes only together with a routing measurement of all three present: the suite has already found that a more assertive description suppresses its sibling, so adding exclusions on assumption is as likely to cost triggering as to buy precision.

When a request genuinely spans both ("should I apply, and prep me if yes"), the invoked skill does its own job fully and names the sibling in one sentence, which may say that a reply runs it on the same material, except where this skill was started in this conversation by its own slash command: there the sentence names the sibling by its command instead (in that example, `/mock-interview`) — it does not attempt the sibling's job.

**A skill started by its own slash command keeps the turn.** When a message opens with a skill's command (`/mock-interview …`), that skill does its own job for that turn, whatever the rest of the message reads like, and starts no other skill — not the `tuesday` skill that routes between the modules, not a sibling by its name or its command — and does not go looking for one. Where the request reads like a sibling's job, it says so in one sentence, as the paragraph above says, and still does its own: the user chose the skill, and choosing another is theirs.

## 7. Voice, buttons, and host honesty

Response-mode affordances are phrased as prose offers in text hosts ("answer in text, paste a voice transcript, attach a document, drop a link, or say skip") — never rendered as fake buttons. Interactive review surfaces are host-specific renderers of the same structured output (see the UI note in `dossier-schema.md`); the reasoning never lives in the UI.

## 8. The n + x rule

Every skill's spec defines *n* — the outputs the user is owed, delivered complete and unconditional. Anything beyond spec is *x*: an emergent addition a specific engagement seems to earn — a new section, an extra analysis, a structure no reference file asks for. x is never forced and never silently woven in. Deliver n whole, then propose x as a clearly-labeled offer — one line on what it would add and why this engagement earns it — and produce it only on the user's approval. The offer may ride an already-needed Step 1 message; otherwise it lands with the delivered output, the way a drill offer does. Approved x that keeps recurring is a codification candidate: promote it into the spec so it becomes n. That pipeline — emergent, offered, approved, recurring, codified — is how Tuesday learns without freelancing. Draft first does not move this line: a proposed row or a slot inside a section the spec owes is n, delivered unasked, and a section no reference file asks for is still x.

## 9. Files and folders

Each application's files go in one folder, `job-search/<employer>-<role>/`: the employer as named, then the role as posted (or as named, where there is no posting), in lower case with hyphens, as in `job-search/penhallow-foundation-senior-programme-manager-community-energy-fund/`. A folder already in `job-search/` for this employer and role, matched as Found next session says, is the application's folder, kept as it is spelled; no second folder is made for it. A folder name never holds a person's name, a handle, a number or the candidate's name: an employer who is a private person counts as not named, and a number means a reference, requisition, account or phone number, not one in the employer's own name or the role's title. Where the employer or the role is not named (a starter pack, an invite that names neither), files go straight into `job-search/`. A file there belongs to no named employer and role: a later session reads it only when the candidate points to it, and the reply that saves or offers one says so.

- **Named, not asked.** The reply names the path of each file it saves, and never asks where to save it. Where the host asks before it writes a file, as Claude Code's permission prompt does, that prompt is the one ask before the first save; a file the host did not write is never called saved. A folder the candidate names instead holds that application's files for the rest of the conversation.
- **Where, not whether.** What a skill saved unasked before, it still saves unasked, now in the folder: a prep pack is saved there. The dossier is still offered, the offer naming the path it would be saved to, and it is written only on a yes. A letter, a set of answers or a CV is saved unasked only as its final copy, shown in chat and saved in the folder with the date in its file name; a draft is never saved.
- **Nothing overwritten.** A file already in the folder is never replaced by a new one of the same name unless this conversation saved it or it is this application's dossier, updated on a yes. The new file takes the date in its name instead, or the time as well where its name already has the date, and the reply names both files.
- **A folder they name.** The prep pack and the application's other files go there; until a dossier records that folder, the message that saves a file there says a new session will not find the file unless pointed to the folder. The dossier stays in `job-search/<employer>-<role>/`, where a new session looks, and records the folder they named in its `files_folder` (`dossier-schema.md` §4), so a new session finds the rest from it. Asked to put the dossier itself elsewhere, the skill saves it there, and the reply says that a new session will not find it unless pointed to it.
- **Found next session.** Unless the conversation already holds a dossier, a skill first looks in `job-search/` for a folder for this employer and role, matching the names, not their spelling: case, hyphens, punctuation, word order and a short form such as "Ltd" or "Sr" do not matter, and another role at the same employer is another folder. The look is one of the turn's reads: no text is written before it or between it and the other reads. It reads the `tuesday-dossier.md` there and says which file it read, by its path: in a prep pack's Sources, in an assessment's Evidence status, or in one line above a ledger's or a letter's rows, after the assumption line where there is one. Where the dossier records a `files_folder`, the application's other files are read from and saved to that folder. Where two folders could both be the one, the skill reads neither, names both and asks which, as one of its questions. No folder, or a folder with no dossier, changes nothing: the skill runs standalone (§1).
- **What each host keeps.** `job-search/` sits where the host keeps the files the user can open. Claude Code saves in its working folder, and a later session started there finds the file. Cowork saves in the folder it was given, and a later session finds the file only when it is given the same folder. Chat saves in its outputs directory, for the user to download, and a new conversation cannot see it: there the dossier still travels by upload (`dossier-schema.md` §1, Transport reality), and the reply that offers or saves it says so.
