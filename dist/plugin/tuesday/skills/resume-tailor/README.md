# resume-tailor

A Claude skill that tailors an existing resume to a specific job, or to a role, field or employer you name, under one constraint that changes the product: **it cannot add a claim.** It reorganizes, re-emphasizes, retitles, compresses, cuts, and reframes within what your own words support — and where the posting wants something your evidence does not hold, it says so and offers to go looking, rather than writing around the gap. Every proposed change arrives as a row in an edit ledger showing the current line, the proposed line, what operation was performed, and the sentence of yours it traces to. The first response also gives a draft resume assembled only from your own lines and the ledger's proposed lines, each changed line tagged with its row. Nothing is approved on your behalf: the final copy comes only from the rows you approve.

It also writes a cover letter, answers for an application form, or a short statement a posting asks for, for a named job, under the same constraint. Each paragraph or answer is a row resting on sentences of yours, quoted; the letter is shown read through as a draft, every paragraph you have not approved marked; and the final copy comes in chat once you have approved every paragraph in it.

Part of [Tuesday](../../README.md), job-hunt support from applications to interviews: Tuesday runs this module when a request needs it. It needs nothing else to give a complete result — Tuesday's shared artifacts (like the dossier) enhance it; they never gate it.

## Install

This module is part of Tuesday and installs with it: follow Tuesday's [Install section](../../README.md#install) for where you use Claude. Tuesday runs this module when a request needs it. In Claude Code, `/tuesday:resume-tailor` (the plugin) or `/resume-tailor` (a personal or project install) runs it directly; on claude.ai, Tuesday chooses the module for you. There is no separate install of this module.

## First prompt

You don't need to name the module — "rework my resume for this posting" with a JD and a resume is enough: Tuesday picks the request up and runs this module.

```
Tailor my resume for this role. [JD pasted or attached]
[Resume pasted or attached — a file is better than pasted text, see below.]
[Optional: portfolio links, a tuesday-dossier.md, prior resume versions.]
```

For a cover letter or application answers, name the job and give what you have:

```
Write a cover letter for this role. [JD pasted or attached]
[Resume pasted or attached, or a few lines about your work.]
[Optional: your own draft of the letter, the form's questions and limits, the employer's policy on AI help.]
```

A target JD and a resume give the full result, and everything else is a bonus. Neither is a gate. With a named target but no posting (a title, a field, an employer or a kind of employer), it tailors toward that, stating the assumption, with the requirements marked `[generic]`. With no resume, it ranks what the role asks for, drafts only from what you have told it, and asks for the resume. Only a request with neither a posting nor a named target gets a question and nothing else.

## What you get back

- **The edit ledger** — one row per proposed change: current line, proposed line, the operation performed, the sentence of yours it traces to, a provenance label, and a status. Everything starts at *pending your approval*, or at *proposed* for a line built on something you mentioned in passing or on Claude's memory of you, which stays unconfirmed until you confirm it.
- **A coverage map** — every material requirement in the posting marked `already_evidenced`, `surfaced_by_edit`, or `not_evidenced`. The third value is the one most tools omit.
- **Gap handling** — for anything not evidenced, either a recall prompt (people forget what they have done until an example shaped like their own life jogs it) or a plainly named absence with what closing it would take.
- **A prohibited-claims list** — what this skill refused to write, and why. It is there so the refusal is visible; otherwise you cannot tell a skill that found nothing to inflate from one that inflated nothing.
- **A parse-safety check** — whether your document's content survives being turned into text. Multi-column layouts, tables, icons and header contact details break this silently.
- **A draft resume** — after the ledger, holding only your own lines and the ledger's proposed lines, each changed line followed by its row's ID. It is headed as a draft, not for sending.
- **The final resume** — when you ask for it, or once no row is left pending or proposed, and only from the rows you approved.

For a cover letter or application answers:

- **The letter, paragraph by paragraph** — each paragraph a row with the sentences of yours it rests on, quoted, and its status: *pending your approval*, or *proposed* for what only you can settle, such as your reason for wanting this employer, which is offered from what the posting and your own lines share and never invented.
- **A read-through** — the letter as you would read it, labelled a draft, each paragraph you have not approved opened by its row and status, and each missing detail left as a "(fill in: …)" for you to supply.
- **What the letter rests on** — the claims your material supports, what the posting asks for and which of it the letter can meet, what it did not write and why, where it is weak, and what was cut.
- **Form answers** — answers within each question's limit, factual fields filled only where your resume states them, and every declaration, consent, equal-opportunity, signature or right-to-work control left for you, with a note of what it asks.
- **Your own draft, audited** — if you bring one, what holds up stays in your words, and each line your record does not support is shown with what failed and the fix.
- **The final copy** — in chat, once you have approved every paragraph in it, with no marks left.

## What it will not do

- **Add a claim your material does not support**, in any form — including a "technically true" phrasing that gestures at a requirement without meeting it.
- **Write hidden text for automated screeners.** White-on-white text, 1pt keyword blocks, metadata instructions. The reasons are in `references/machine-readers.md`; the short version is that this skill's whole product is that you can defend every line, and a line hidden from you is the opposite of that.
- **Stuff keywords.** Truthful keywords go where the evidence already supports them, so you are findable. Invented ones are prohibited claims with a technical excuse.
- **Redesign your document.** It reports what breaks extraction and the smallest fix that lets your content survive it. Typography and layout aesthetics are not its business.
- **Sign or submit anything for you**, select a declaration, consent, equal-opportunity or work-authorization answer on a form, fill in an ID, bank or tax number, or put in a salary figure you did not give it for that form.
- **Mention your health, visa, age, pay floor or anything like them** in a letter or an answer unless you ask for it there.
- **Help a letter pass as written without help**: no tips for getting past AI detectors, planted errors or imitated quirks. It writes in your own register rather than adding tricks. Give it the employer's policy on AI help and it still drafts what you asked, quoting the policy once, in one line: what you send is yours to rewrite and answer for under it.
- **Write thank-you notes, LinkedIn summaries, networking messages or university admissions statements.**
- **Decide whether to apply** — that is [job-underwriter](../job-underwriter/) — **or prepare you for the interview** — that is [mock-interview](../mock-interview/).

## Package layout

```
resume-tailor/
├── SKILL.md                            # workflow, guardrails, input contract
├── README.md
├── LICENSE
├── references/
│   ├── cover-letter-and-answers.md     # the writing mode: letters, form answers, worked examples
│   ├── edit-ledger.md                  # the row shape, the operations, a worked ledger
│   ├── coverage-and-gaps.md            # coverage map, recall prompts, prohibited claims
│   ├── machine-readers.md              # parse safety, keywords, the hidden-text refusal
│   ├── dossier-consumption.md          # reading tuesday-dossier.md as a consumer
│   ├── rationale.md                    # why the rules are shaped as they are; not required reading
│   ├── evidence-conventions.md         # mirror of conventions/ — source types, bands, labels
│   ├── reframing-audit.md              # mirror of conventions/ — six drift axes, five disciplines
│   ├── interaction-grammar.md          # mirror of conventions/ — standalone invariant, research tiers
│   ├── output-discipline.md            # mirror of conventions/ — seven rules on a response's shape
│   ├── dossier-schema.md               # mirror of conventions/ — the shared dossier's schema
│   └── citations.md                    # mirror of conventions/ — sources behind the outside claims, verbatim
└── evals/                              # excluded from the package
    ├── evals.json                      # 18 fixtures with verifiable expectations
    └── transcripts.json                # two scripted conversations run by evals/run_transcripts.py
```

The files marked as mirrors above are verbatim copies of the suite's canonical files, carried so the module needs no other folder to run. Canonical wins on conflict; a mirror that drifts is a defect and CI fails the build on it.
