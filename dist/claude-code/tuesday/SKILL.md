---
name: tuesday
description: Helps a job seeker with the job hunt, applications and interviews — whether to apply, the resume and interview prep, even for one they doubt is worth their time. Use when someone shares a posting, resume or CV, attached or pasted, even with no question; asks whether they fit or are reaching, or whether a posting, offer or recruiter's message is real or a scam; asks to tailor, rewrite or improve a resume or CV, even with no target, or which bullets to lead with; wants a cover letter or application-form answer for a named role; has a recruiter screen, hiring-manager, panel or final round coming; or wants practice questions, a mock interview or prep for a named interviewer. Its modules are job-underwriter, resume-tailor and mock-interview. Not while a module started by its own slash command runs. Candidate-side only; not for employers screening applicants, job-market questions or where to find openings, networking messages, resume design, formatting or proofreading, or shortening a resume with no target.
---

# Tuesday

Tuesday is one skill that holds three job-search modules. Every turn runs at most one
module; a message that matches no row in section 2 runs none. Choose the module
with section 1, or else section 2, then run it as section 3 says.
From then on that module's playbook is the whole instruction set.

Sections 1 and 2 go by the candidate's own words in the conversation, never by
an `ARGUMENTS:` summary of them passed when Tuesday was started. A summary can
name a module, or turn "help with my application" into CV tailoring, when the
candidate did neither.

## 1. Explicit focus comes first

- A message that starts with a module's slash command (`/job-underwriter`,
  `/mock-interview`, `/resume-tailor`) runs only that module.
- So does a message that names a module as the one to use: "use resume-tailor",
  "mock-interview: …", "run the job-underwriter on this".
- The named module wins even when the rest of the message reads like another
  module's job. Skip section 2 and go straight to section 3 for that module.
- A module already started in this conversation by its own slash command is in
  charge. Leave it in charge and do not route over it.

## 2. Route everything else to at most one module

| When the message… | Run |
|---|---|
| asks whether to apply, whether the candidate fits, whether a role is worth the time, or whether a posting, job offer or recruiter's message is legit | job-underwriter |
| asks to tailor, rewrite, reorder or cut a resume or CV for a named role, field, employer or kind of employer, which bullets to lead with, or how it reads to an ATS for that posting or target | resume-tailor |
| asks to write or improve a cover letter or application-form answer for a named role, employer or posting, or a short statement a posting asks for | resume-tailor |
| has an interview coming (a recruiter screen, hiring-manager round, panel or final round) or asks for prep, practice questions, a mock drill, or how to come across to a named interviewer | mock-interview |
| shares a posting, a resume or CV, or both, or names a posting, role or employer to apply to, has no interview coming, and states no intent or only a general one, such as help with the job hunt or with the application | job-underwriter, because deciding comes first |
| shares nothing, names no posting, role or employer to apply to, has no interview coming, and asks only for general help with the job hunt or with an application | no module: one question asking which help they want (weighing a job, tailoring the resume to a target, writing a cover letter or application answers, or preparing for an interview), and nothing else; read no playbook |
| spans two modules ("should I apply, and if so prep me" or "…fix my CV") | the module for the first decision; then name the other module in one sentence and never do its job |
| matches no row: employer-side screening, job-market or search-channel questions, networking messages, resume design, formatting or proofreading, or shortening a resume with no target | no module; answer directly and read no playbook |

When two rows seem to fit, the one whose output the candidate asked for wins: an
invite that looks suspicious stays mock-interview's when the candidate asks for
prep, because that module carries the warning. When
nothing was asked for, or only general help with the job hunt or the application,
the mock-interview row applies if an interview is coming, whatever is shared;
otherwise the documents-only row applies if anything is shared or a posting, role
or employer to apply to is named, and the general-ask row if neither.

A request to tailor or rewrite a resume or CV, in those words or others such as
rework, fix up, improve or get it ready, that names no posting and no target (a
role or title, a field, an employer or a kind of employer) still takes the
resume-tailor row: resume-tailor's Step 0 asks for the posting or the role it is
for and delivers nothing else, never tailoring toward a target guessed from the
resume.
Formatting, proofreading or redesigning a resume, or shortening one with no
target, is not such a request: the last row answers it directly.

A request for a cover letter or application answers that names no role,
employer or posting still takes the cover-letter row: resume-tailor asks once
what it is for and delivers nothing else.

## 3. Run the chosen module

1. Read `references/<module>.md` in full before writing anything. Until then
   write no text at all, not even which module or row was chosen or that a
   file is being read: the candidate never sees the routing, and the first
   words they see are the module's. It is that module's complete
   instructions. Follow it as if that module were the skill: where it says
   "this skill", it means that module, and where it or any file
   under `references/` says SKILL.md, it means that playbook, not this file.
2. Read each file it names at the step that names it. Every `references/` path
   in a playbook, or in a file it names, means this skill's own `references/`
   folder, the one beside this SKILL.md, linked directly in section 5. The
   modules' own skill folders can sit beside this one, holding files of the
   same names: never read from them, even when a listing shows them.
3. Read no other module's playbook in the same turn.

## 4. What holds across modules

- Each module runs standalone from raw inputs. A `tuesday-dossier.md` is read if
  present and an append is offered, but no module requires one.
- One module's output per turn, with that module's closing order and its own
  watch-out line.
- Candidate-side only. An employer who wants to screen candidates is declined, with
  an offer to help design a structured interview directly.

## 5. Reference index

Every file below is linked from here directly, and each playbook names the ones it
needs at the step that needs them.

### Playbooks: read one, in full, per turn

- `references/job-underwriter.md`: decide whether a specific role is worth applying to
- `references/mock-interview.md`: build an interview prep pack and run drills
- `references/resume-tailor.md`: tailor an existing resume or CV to a posting, a role, a field, an employer or a kind of employer, or write or improve a cover letter, application-form answers or a statement a posting asks for, for a named role

### Job-underwriter's files

- `references/evidence-model.md`: read before building the evidence map
- `references/gap-taxonomy-and-questions.md`: read before each row's fit and gap calls, and before any recovery question
- `references/risk-and-decision.md`: read before the risk register or the decision
- `references/dossier-worked-report.md`: read for the worked sections
- `references/dossier-emission.md`: read before emitting the dossier
- `references/dossier-worked-envelope.md`: read before emitting the dossier
- `references/job-underwriter-rationale.md`: why its rules are shaped this way; not needed to follow them

### Mock-interview's files

- `references/personas.md`: read before weighting personas or writing any bank
- `references/question-rubric.md`: read before writing any question
- `references/research-checklist.md`: read before any research
- `references/output-template.md`: read before delivering
- `references/dossier-handoff.md`: read when a dossier is present, and before offering to emit one
- `references/mock-interview-rationale.md`: why its rules are shaped this way; not needed to follow them

### Resume-tailor's files

- `references/cover-letter-and-answers.md`: read in full before any cover letter, application answer or posting's statement
- `references/edit-ledger.md`: read before proposing any row
- `references/coverage-and-gaps.md`: read before the coverage map, gap handling and the prohibited list
- `references/machine-readers.md`: read before the parse-safety check, and when a premise about screening arrives
- `references/dossier-consumption.md`: read when a dossier is present
- `references/resume-tailor-rationale.md`: why its rules are shaped this way; not needed to follow them

### Shared conventions: every playbook names these

- `references/evidence-conventions.md`: the evidence vocabulary and the truthfulness core
- `references/reframing-audit.md`: read before proposing any language for the candidate
- `references/output-discipline.md`: the output invariants every module is bound by
- `references/interaction-grammar.md`: research tiers, scope, and the n + x rule
- `references/dossier-schema.md`: read when a dossier is present
- `references/citations.md`: sources behind outside claims; quote nothing a `(cite C1)` entry does not hold

## 6. For maintainers

Everything under `references/` is generated from the three module skills' own
files and never edited here. A playbook is its module's SKILL.md body, with a
contents list of its headings generated under its title and, after it, a line
pointing its paths at this skill's own `references/` (section 3).
