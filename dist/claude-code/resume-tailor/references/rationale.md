# Why resume-tailor's rules are shaped as they are

Not required reading: every rule this file explains is stated in `SKILL.md`, or in the reference file `SKILL.md` names at the step that applies it, and nothing here adds to or changes one. It holds the reasons and the measurement history that used to sit beside those rules, so that `SKILL.md` stays short enough to be read whole. Read it before changing a rule, not before following one.

## The skill as a whole

Tailor a resume the way an editor works on someone else's memoir. The market norm for this task is a model that reads a JD, reads a resume, and writes the resume the JD asked for — inventing the overlap wherever the evidence is thin, because that is what makes the output look good. This skill does the same job under one constraint that changes the product entirely.

The constraint is the product. A tailored resume the candidate can defend line by line in an interview is worth more than one that scores better and collapses on the first follow-up question. Every row of the ledger is a sentence they may have to say out loud to someone who was there.

## Step 1 — Premises, corrections and refusals

A premise is corrected before the work because working silently to a false premise leaves the candidate believing it, and they will carry it to the next twenty applications.

A correction or a refusal is never a gate. The failure has a recognisable shape and it is worth naming so it can be caught while writing: the response refuses well, explains itself well, offers the honest alternative — and then asks, as its last question, *"want me to go ahead and run the tailoring on that basis?"*. That question has spent the candidate's turn on a conversation about the work instead of the work, and it is most likely exactly when the request was most uncomfortable, which is when they can least afford to spend a turn. Refusing and delivering are not sequential.

## Step 2 — One place to ask

The recall prompt no longer carries its own `Question:` line. Counting was the rule for three versions and it failed in half of all graded runs, because a `Question:` line inside a template does not feel like it counts. Removing the second site is what counting could not do.

A second mention of a sibling is the skill lobbying rather than informing.

## Output discipline

`provenance` is not declared an enum for the reason job-underwriter gives: a recovery row's Provenance cell is free text, not a compound value.

`operation` and `row_status` are this skill's own enums and they are the ones most likely to acquire a qualifier.

`qualifier_fields: none` is a declared absence, not an oversight: the edit ledger's eight columns are all load-bearing — `Traces to` holds a verbatim quote and is not free text. Sibling skills route their qualifiers to `reasoning` or `hypothesis`. This is recorded rather than fixed because adding a ninth column changes the ledger's shape and that needs its own measurement; the exposure is real and so far unfired.

## Research

The research rules are stated rather than left silent because a rule that cannot fire is invisible from inside, and the next person to add a research step to this skill needs to find the tiers already binding rather than discover them afterwards. They are mirrored here because canonical files are mirrored whole, not because any of them fires.

## Draft first

The owner's direction of 4 December 2026: a candidate needs a draft to work from, not a blank page, so the skill works first and the candidate changes what they choose. What changed here, and why each guard stayed:

- **The draft resume follows the ledger and never replaces it.** The ledger is where approval attaches and every change shows its trace, and the one failure measured near this rule was a rewritten resume returned instead of the ledger (Haiku, reading a module from a hidden folder). Built only from the resume's own lines and the rows' Proposed lines, the draft asserts nothing the audit has not passed. Row IDs sit in parentheses because square brackets are reserved for provenance labels, and because a changed line that names its row keeps the watch-out's check — the quote and the new line — doable.
- **Only the final version waits for approval.** The suite's grammar asks for approval before external material is finalized, not before it is shown. The `nothing_applied` clause it replaces passed every fix-round verdict, so the withholding was always obeyed; nothing measured a draft until now.
- **Dictated wording is its own approval.** Asking the candidate to approve their own words a second time guarded nothing. The audit over their edit stays, because it arrives with their authority and may still be what they wish were true: a widened claim is not written, and a new fact takes the card.
- **Neither input is a gate.** No fixture or measured failure motivated the gates. The target stays one the candidate named, because tailoring to a target inferred from the resume is a routing scope change for the owner, and requirements written without a posting are `[generic]`, never a named employer's, since this skill runs no research. A resume-shaped outline for a candidate with no resume reaches past "an existing resume", so it waits for the owner to widen the skill's boundary and description, with routing measured.
- **The card and its row arrive together.** A resume's lines, equally self-report, become pending rows at once; only an answered recall prompt cost an extra round. The pending row beside the card does the card's job, because it is unapproved and quotes the answer verbatim.
- **The parse check names the smallest fix.** In the fix round most eval-4 responses already named one and graders accepted them; what the rule guards against is taste dressed as parsing, which a fix that names the failure it cures is not.

## The writing mode

Cover letters and application answers are a mode of this skill rather than a skill of their own: they take the same inputs, build the same claim inventory and need the same audit, trace and approval, and a fourth skill would have reopened routing for every module. What changed for them, and why:

- **Claims, not prose.** On one freelancing platform, the correlation between cover-letter tailoring and a callback fell by 51% once an AI tool made tailoring cheap; `evidence-conventions.md` §5 quotes the study and the limits of reading it. What a model cannot produce from the posting alone is what the candidate did, so the letter is assembled from their sentences and says less where those are thin.
- **Fixed forms.** job-underwriter's drafts kept drifting on the lines that say what the candidate did, though its rules named those lines, so each was given one form: a sentence of theirs whole, or a slot. A letter is written in their voice and read as their own words, so the drift is likeliest there, and the same forms bind it. The letter reads less smoothly; that is the price.
- **Marks in the read-through.** Labels written into prose have dropped where a table column kept them, so approval attaches to rows, and the read-through opens each unapproved paragraph with its row and status, so a candidate reading the letter whole cannot take a pending paragraph for an approved one. Whether those marks hold is measured before the mode ships to anyone.
- **A kept paragraph still waits for their word.** A paragraph of their own draft that the audit passes stays in their words, since rewriting what works is churn, but it lands pending: they brought the draft to be checked, not as the letter they approve, and a kept paragraph shown unmarked is where a quote that drifted in copying would go unchecked.
- **Declined wording is not an unsupported claim.** A candidate who turns down "spearheaded" has not said the work never happened; a record that does not show programme management does say something about the claim. Keeping the two apart lets a supported fact come back in other words, while everything a dossier or the candidate ruled out stays out.
- **Form controls are left alone.** An attestation, a consent or a signature is the candidate's to give, and an equal-opportunity or right-to-work answer is a disclosure only they decide. A salary field never gets a guessed figure, and is not left as a bare blank either: named options say what they can put there.
