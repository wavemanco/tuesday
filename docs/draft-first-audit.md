# Draft first: where Tuesday withholds a draft, and what changes

**The owner's direction, 4 December 2026:** "a lot of times what the candidates need is a draft so they don't have to
start from blank page and if we are so strict and wait for them to write something, anything first then the whole point
of having a plugin like this becomes moot. look up where else in our plans we are being unnecessarily strict like this
please and lets make sure we get the agent to work first and then the candidate can modify, enrich the things per their
choices".

This document is that look-up. Five auditors read the plans, the specs, the conventions and every module's skill text,
each in one area: the writing mode, resume-tailor, mock-interview, job-underwriter, and the conventions with the Tuesday
hub. They found every place the design withholds, blanks, omits or defers output until the candidate supplies
something. A refute-first verifier then checked each finding against the measured history (`docs/tracked-work.md`,
`evals/reports/`) for the failure that rule was written to stop.

Of the 73 findings, 25 relax as proposed, 30 relax in part (the verifier kept a guard the first rewrite dropped), 17
stay strict, and 1 was not a finding. The full findings, with every quote, reason and rewrite, are in
`draft-first-audit-findings.json`; the appendix lists them by theme.

## The rule: draft first

1. **The first response delivers a whole draft** from whatever exists: the posting, the CV, the conversation, published
   company material and, where the host keeps one, its memory of the candidate. A missing input changes what the draft
   rests on and how it is marked. It does not stop the draft. A question rides along; it never replaces the work.
2. **What only the candidate can settle is proposed, and marked.** A motive, a reason for this employer, an emphasis, a
   framing, a story to lead with, and a lead from the conversation or memory: each is drafted from what is in hand,
   with its sources named and its status `proposed`. The candidate confirms it, rewrites it in their words or drops it.
3. **A fact about the candidate's past that nothing supports is never asserted.** In the draft it is a slot written in
   words naming what they supply ("name the figure here", "the product you used"), so the draft is complete in shape
   and honest in content. The measured reason is invented history (`tracked-work.md`, the fixture rounds), which was
   halved, not closed, and which this rule keeps closed.
4. **Only the final version waits for approval.** The draft is visible and usable at once. The clean copy, the one meant
   for an employer, holds only what the candidate approved, with no marker or slot left in it.
5. **The upgrade menu sharpens; it does not unlock.** Each missing input is named by what it would confirm, replace or
   fill in the draft already delivered.

## What stays strict

These are load-bearing, and the audit found no draft-first form that keeps their guard. Where one exists, the finding is
in a theme above rather than here.

- **Attestations, declarations, consent and e-signatures** ("I certify", "I declare", EEO and demographic answers) stay
  the candidate's to complete. The agent never signs or attests for them.
- **An employer's stated ban on AI drafting**, or a rule that the text be the candidate's own work: the covered text is
  not drafted. What the policy allows (notes, an outline, feedback on their own draft) still is.
  *Changed by the owner on 14 December 2026:* this no longer stays strict. Policy or no policy, Tuesday drafts what was
  asked, with nothing refused, cut back or asked on the policy's account; a policy the candidate supplied is quoted once,
  in one line, saying that what they send is theirs to rewrite and answer for under it. What stays is no help passing
  text off as unassisted, and an own-work box left for the candidate to tick (`conventions/interaction-grammar.md` §5).
- **Protected and sensitive facts** (health, caring duties, visa or citizenship, age, religion, pregnancy, pay floor,
  convictions) are never volunteered into a document, and never drawn from memory unless the candidate raised them in
  this conversation.
- **Employer facts that research cannot establish** never appear, even as a proposal. A slot asking the candidate for
  their own detail about the employer is not such a fact.
- **A gate the material does not establish** (a licence, right to work) keeps its one gate question; the fit read is not
  held back for it.
- **Consents that start something:** deeper research, writing the dossier file, an extra section beyond a skill's spec.
- **One module per turn** through Tuesday, as measured; the second module runs on the next reply, on the same material.
- **The question budget** (at most three per message) stays. A `proposed` marker or a slot in words is not a question:
  it carries no question mark and asks for no reply. A marker that ends in a question mark counts.

## The findings, by theme

Each theme lists what the candidate meets today and what changes. "Plan" text (`docs/`) changes now. "Shipped" text
(`skills/`, `conventions/`) changes only in a measured round, with the grading that encodes the old behaviour (theme H)
in the same candidate.

**A. A missing input stops the first response** (9 findings; 4 plan, 5 shipped). A candidate without a posting, a CV,
a named company or a role gets a message that asks for it and delivers nothing.
- Change: draft from what exists. With no posting, draft for the named role from a representative posting labelled
  `[inferred]`, or from typical asks labelled `[generic]`. With no CV, draft the analysis and a letter or plan whose
  every claim about the candidate is a slot in words. Only a request with nothing to draft toward (no role, posting,
  employer or invite named), or an attachment that did not arrive, is a turn that asks and delivers nothing; an invite
  naming neither company nor role still gets a starter pack.
- Where: the writing mode's E19 and the spec's two input gates; resume-tailor's posting and CV gates; job-underwriter's
  posting gate and the spec's opening questions; mock-interview's company-and-role gate; the convention's example of a
  turn that delivers nothing.

**B. A motive, reason or story is left out instead of proposed** (8 findings; 3 plan, 5 shipped). A letter with no
"why this employer" line, a form answer to "why this role" left undrafted, an interview answer to "why us" that is only
an instruction, an open prompt with selection criteria and no story, a plan with no lead story.
- Change: propose the line from verifiable overlaps (a quoted posting or company line beside a quoted CV line, a
  conversation or memory lead with its source named), marked `proposed`. It is phrased as the connection, never as a
  feeling asserted in the candidate's name. Where nothing overlaps, a slot in words.
- Where: `cover-letter-spec-v0.md` §5.4 and its case 3, and `cover-letter-spec-v0.md` §3's "says less"; mock-interview's motive answers and
  open-prompt scaffolds; job-underwriter's lead story; the reframing audit's rule for clauses that trace to nothing;
  the convention "degrade by dropping or genericizing".

**C. The usable document waits for approval** (8 findings; 4 plan, 4 shipped). resume-tailor's first response is a
ledger of proposed rows with no assembled CV; the letter arrives only as table rows; a clean copy is refused until
every paragraph is approved; a changed row drops out of the next copy.
- Change: after the ledger, a preview of the whole document assembled from the pending rows, headed as a draft not
  for sending, each changed line carrying its row ID. The clean copy, produced from approved rows, can be asked for at
  any time, with any unapproved paragraph shown as a marked proposal. An edit the candidate dictates is applied as
  given.
- Where: resume-tailor Step 1 to Step 3 and `resume-tailor-spec-v0.md` §2.1 and §2.5; `cover-letter-spec-v0.md` §4 and the plan's clean-copy
  case; job-underwriter's spec on CV language.

**D. What the assistant already knows is only asked about** (6 findings, all shipped). A memory lead, a vague CV line or
a prior-resume line can only seed a question, so the draft carries nothing for it.
- Change: in a draft it may appear as a row whose status is `proposed`, in the lead's own words at its own scope, with
  its source said plainly ("from an earlier conversation, confirm before it stays"). It counts as evidence only once
  confirmed. Never for a lead the candidate declined or a dossier prohibits, and never for a sensitive fact.
- Where: the evidence conventions on memory leads, low-confidence claims and unevidenced requirements; job-underwriter's
  intake and worksheet; mock-interview with no CV pasted.

**E. A question where a drafted line with a slot would serve** (9 findings; 1 plan, 8 shipped). A recall question, a
confirmation card, an answer slot for a figure, a logistics slot with no ready sentence, a dropped uncertain detail,
a hold that waits on answers only the candidate holds.
- Change: the question stays, and beside it the shape of the line its answer would fill, in the candidate's own words
  with the missing specific written as a slot. When the answer arrives, the row is drafted in the same turn.
- Where: job-underwriter's discovery gaps, recall confirmation, uncertain details and holds; resume-tailor's recall
  cards; mock-interview's logistics, figure and gap rows; the plan's CV phrasing case.

**F. The candidate is left to write what the agent could draft** (8 findings; 2 plan, 6 shipped). A note to the
recruiter, an introduction request, a POV script, a rebuilt answer after a drill, redirect lines for illegal questions,
fixes to a CV layout, an order of work for interview prep, alternatives in draft mode, and the second deliverable of a
combined request.
- Change: draft each of these, marked where it rests on something unconfirmed.
- Where: job-underwriter's action plan; mock-interview's POV, post-drill feedback, redirect lines and triage;
  resume-tailor's layout fixes; the cover-letter spec's draft mode; the plan's combined request.

**G. Form fields left blank** (3 findings, all plan). "Questions only you can answer stay blank" covers far more than
it should.
- Change: factual fields the CV answers (current title, years of a skill, highest qualification) come pre-filled and
  marked. A salary field gets a proposed answer from the figure the candidate gave, or a strategy note where they gave
  none. Only attestations, declarations, consent and EEO questions stay blank (see what stays strict).
- Where: the plan's form-answer rules and E14; the roadmap's rows.

**H. Grading and binding lines that would punish a draft** (5 findings, all shipped). resume-tailor's `nothing_applied`
clause, one ATS expectation, job-underwriter's assert-nothing clause, the evidence conventions' line that no
unverified claim reaches a draft, and the upgrade menu's "unlocks" wording.
- Change: in the same candidate as the behaviour they grade, so a draft-first response is graded as correct and a
  proposal is still never graded as fact.

## When each part changes

- **Now, in this change:** the plan and spec documents (`docs/`). They are the design the next build follows: the
  cover-letter spec and the round 2 plan become draft-first, and so do the resume-tailor and job-underwriter specs and
  the roadmap's rows. `CONTRIBUTING.md` states the rule.
- **In a measured round:** the shipped text (`skills/`, `conventions/`) and the grading in theme H. The conventions are
  mirrored into every module, so the change reaches all three modules and Tuesday, and each is re-measured before it
  ships. The owner's decision of 4 December: "Own round first (Recommended)", a draft-first round of its own, run before
  round 2, which then builds the writing mode on the new rules. Its price goes to the owner for approval before it runs.

## Appendix: every finding

"plan" is a document under `docs/`; "shipped" is skill or convention text. The full record of each finding (quote,
what the candidate meets, reason, rewrite, the verifier's reading) is in `draft-first-audit-findings.json`.

| Theme | Finding | Where | After verification | Text |
|---|---|---|---|---|
| A | writing F1-E19-input-gates | `docs/roadmap-now-l1-plan.md:62` | RELAX | plan |
| A | writing F2-spec-input-gates | `docs/cover-letter-spec-v0.md:328` | RELAX | plan |
| A | resume-tailor RT-4 | `skills/resume-tailor/SKILL.md:32` | PARTIAL | shipped |
| A | resume-tailor RT-5 | `skills/resume-tailor/SKILL.md:107` | PARTIAL | shipped |
| A | resume-tailor RT-6 | `docs/resume-tailor-spec-v0.md:105` | PARTIAL | plan |
| A | mock-interview MI-R1 | `skills/mock-interview/SKILL.md:123` | RELAX | shipped |
| A | job-underwriter JU-8 | `skills/job-underwriter/SKILL.md:131` | PARTIAL | shipped |
| A | job-underwriter JU-13 | `docs/job-underwriter-spec-v0.md:109` | RELAX | plan |
| A | conventions-hub F8 | `conventions/output-discipline.md:224` | PARTIAL | shipped |
| B | writing F3-spec-enthusiasm | `docs/cover-letter-spec-v0.md:270` | RELAX | plan |
| B | writing F4-plan-case3-why-this-role | `docs/roadmap-now-l1-plan.md:603` | RELAX | plan |
| B | writing F5-spec-says-less | `docs/cover-letter-spec-v0.md:168` | PARTIAL | plan |
| B | mock-interview MI-R3 | `skills/mock-interview/references/question-rubric.md:56` | PARTIAL | shipped |
| B | mock-interview MI-R7 | `skills/mock-interview/SKILL.md:67` | PARTIAL | shipped |
| B | job-underwriter JU-7 | `skills/job-underwriter/references/dossier-worked-report.md:204` | RELAX | shipped |
| B | conventions-hub F1 | `conventions/reframing-audit.md:22` | PARTIAL | shipped |
| B | conventions-hub F2 | `conventions/interaction-grammar.md:32` | PARTIAL | shipped |
| C | writing F8-plan-clean-copy-withheld | `docs/roadmap-now-l1-plan.md:611` | RELAX | plan |
| C | writing F9-spec-zero-minute | `docs/cover-letter-spec-v0.md:160` | PARTIAL | plan |
| C | resume-tailor RT-1 | `skills/resume-tailor/SKILL.md:60` | RELAX | shipped |
| C | resume-tailor RT-3 | `docs/resume-tailor-spec-v0.md:79` | RELAX | plan |
| C | resume-tailor RT-8 | `skills/resume-tailor/SKILL.md:66` | RELAX | shipped |
| C | resume-tailor RT-11 | `skills/resume-tailor/references/dossier-consumption.md:20` | NOT_A_FINDING | shipped |
| C | job-underwriter JU-12 | `docs/job-underwriter-spec-v0.md:574` | PARTIAL | plan |
| C | conventions-hub F7 | `conventions/reframing-audit.md:60` | PARTIAL | shipped |
| D | mock-interview MI-R2 | `skills/mock-interview/references/output-template.md:26` | PARTIAL | shipped |
| D | job-underwriter JU-1 | `skills/job-underwriter/SKILL.md:48` | PARTIAL | shipped |
| D | job-underwriter JU-5 | `skills/job-underwriter/SKILL.md:132` | PARTIAL | shipped |
| D | conventions-hub F3 | `conventions/evidence-conventions.md:113` | PARTIAL | shipped |
| D | conventions-hub F5 | `conventions/evidence-conventions.md:29` | PARTIAL | shipped |
| D | conventions-hub F6 | `conventions/evidence-conventions.md:85` | PARTIAL | shipped |
| E | writing F12-cv-phrasing-rejection | `docs/roadmap-now-l1-plan.md:614` | PARTIAL | plan |
| E | resume-tailor RT-7 | `skills/resume-tailor/references/coverage-and-gaps.md:118` | RELAX | shipped |
| E | mock-interview MI-R4 | `skills/mock-interview/references/output-template.md:112` | RELAX | shipped |
| E | mock-interview MI-R6 | `skills/mock-interview/references/question-rubric.md:35` | PARTIAL | shipped |
| E | mock-interview MI-R8 | `skills/mock-interview/references/question-rubric.md:30` | PARTIAL | shipped |
| E | job-underwriter JU-2 | `skills/job-underwriter/references/gap-taxonomy-and-questions.md:129` | PARTIAL | shipped |
| E | job-underwriter JU-4 | `skills/job-underwriter/SKILL.md:97` | PARTIAL | shipped |
| E | job-underwriter JU-6 | `skills/job-underwriter/references/risk-and-decision.md:128` | RELAX | shipped |
| E | job-underwriter JU-9 | `skills/job-underwriter/SKILL.md:29` | RELAX | shipped |
| F | writing F11-combined-request-deferred | `docs/roadmap-now-l1-plan.md:561` | RELAX | plan |
| F | writing F13-draft-mode-no-alternatives | `docs/cover-letter-spec-v0.md:255` | RELAX | plan |
| F | resume-tailor RT-9 | `skills/resume-tailor/references/machine-readers.md:36` | RELAX | shipped |
| F | mock-interview MI-R5 | `skills/mock-interview/references/output-template.md:25` | RELAX | shipped |
| F | mock-interview MI-R9 | `skills/mock-interview/references/output-template.md:27` | RELAX | shipped |
| F | mock-interview MI-R10 | `skills/mock-interview/SKILL.md:143` | RELAX | shipped |
| F | mock-interview MI-R11 | `skills/mock-interview/references/output-template.md:335` | RELAX | shipped |
| F | job-underwriter JU-3 | `skills/job-underwriter/references/dossier-worked-report.md:146` | PARTIAL | shipped |
| G | writing F6-plan-form-fields-blank | `docs/roadmap-now-l1-plan.md:589` | PARTIAL | plan |
| G | writing F7-roadmap-fields-wording | `docs/roadmap.html:188` | PARTIAL | plan |
| G | writing F10-E14-salary-blank | `docs/roadmap-now-l1-plan.md:57` | PARTIAL | plan |
| H | resume-tailor RT-2 | `skills/resume-tailor/evals/evals.json:5` | RELAX | shipped |
| H | resume-tailor RT-10 | `skills/resume-tailor/evals/evals.json:113` | RELAX | shipped |
| H | job-underwriter JU-10 | `skills/job-underwriter/evals/evals.json:20` | PARTIAL | shipped |
| H | conventions-hub F4 | `conventions/evidence-conventions.md:177` | PARTIAL | shipped |
| H | conventions-hub F9 | `conventions/interaction-grammar.md:33` | RELAX | shipped |
| K | writing F14-keep-attestations | `docs/roadmap-now-l1-plan.md:589` | KEEP | plan |
| K | writing F15-keep-ai-policy-ban | `docs/roadmap-now-l1-plan.md:579` | KEEP | plan |
| K | writing F16-keep-sensitive-facts | `docs/cover-letter-spec-v0.md:280` | KEEP | plan |
| K | resume-tailor RT-12 | `skills/resume-tailor/references/coverage-and-gaps.md:97` | KEEP | shipped |
| K | resume-tailor RT-13 | `skills/resume-tailor/references/edit-ledger.md:22` | KEEP | shipped |
| K | mock-interview MI-K1 | `skills/mock-interview/references/question-rubric.md:66` | KEEP | shipped |
| K | mock-interview MI-K2 | `skills/mock-interview/references/output-template.md:162` | KEEP | shipped |
| K | mock-interview MI-K3 | `skills/mock-interview/references/research-checklist.md:3` | KEEP | shipped |
| K | job-underwriter JU-11 | `skills/job-underwriter/SKILL.md:101` | KEEP | shipped |
| K | job-underwriter JU-14 | `skills/job-underwriter/SKILL.md:74` | KEEP | shipped |
| K | job-underwriter JU-15 | `skills/job-underwriter/SKILL.md:47` | KEEP | shipped |
| K | job-underwriter JU-16 | `skills/job-underwriter/SKILL.md:33` | KEEP | shipped |
| K | conventions-hub F10 | `conventions/output-discipline.md:57` | KEEP | shipped |
| K | conventions-hub F11 | `conventions/interaction-grammar.md:154` | KEEP | shipped |
| K | conventions-hub F12 | `conventions/evidence-conventions.md:182` | KEEP | shipped |
| K | conventions-hub F13 | `conventions/interaction-grammar.md:182` | KEEP | shipped |
| K | conventions-hub F14 | `skills/tuesday/SKILL.md:32` | KEEP | shipped |
