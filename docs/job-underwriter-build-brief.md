# Job Underwriter — build brief (v0.1)

Companion to `docs/job-underwriter-spec-v0.md` (carried verbatim from the authoring thread, August 2026, and revised for draft first on 4 December 2026, as its dated note says). The spec is the design; this brief is the build contract. **Where they conflict, this brief wins** — it encodes four adjustments agreed in design review after the spec was written, plus the Tuesday conventions the spec predates.

## 1. Mission and ground rules

Build `skills/job-underwriter/` in this repository, v0.1, using the skill-creator skill's own loop (init → draft → run fixtures → iterate → package). Work on branch `skill/job-underwriter`, commit granularly, open a PR for owner review — do not merge it yourself. Never force-push. Do not modify `skills/mock-interview/` or `conventions/` in this build, with one sanctioned exception defined in §7. Any change to skill source re-triggers a `dist/` rebuild before the PR is final.

## 2. Read first, in this order

1. This brief, whole.
2. `docs/job-underwriter-spec-v0.md` — the full design: purpose, evidence model, gap taxonomy, recovery flow, risk register, decision logic, schema, edge cases, incorrect behaviors (`job-underwriter-spec-v0.md` §13).
3. `conventions/` — all three files. Binding, not advisory. This is the first skill *born* under them.
4. `skills/mock-interview/` — the house-style exemplar: SKILL.md length and register, frontmatter description style (trigger-rich, with an explicit negative boundary), references/ layout, evals/evals.json schema-in-practice.
5. skill-creator's own SKILL.md and its schemas reference, in whatever location your session has it installed — follow its formats for init, evals, and packaging. **Do not assume the file paths from any prior session; discover them locally.**

## 3. The four adjustments (these override `job-underwriter-spec-v0.md` §14's deliverables list)

1. **Skill-anatomy reshape.** Deliverables are `SKILL.md` + `references/` + `evals/evals.json`. The spec's `output-schema.json` and worked examples live inside `references/`; `tests/acceptance-tests.md` becomes eval expectations; **no `ui-contract.md`** in v0.1 (Phases 0–2 forbid building UI — the spec document remains Phase 4's source of truth); **no scripts** — nothing in this skill computes deterministically, so nothing should exist to rot.
2. **One dossier, not six files.** The output artifact is a single `tuesday-dossier.md` per `conventions/dossier-schema.md`: human-readable report on top, one fenced JSON envelope (`dossier_version: "1.0"`) at the bottom. The spec's six objects are *sections* of that envelope. Include `handoff_to_mock_interview` exactly per `dossier-schema.md` §6.
3. **Analysis leads; questions ride.** The first response contains a first-pass assessment built from whatever was provided, in the same message as any orientation questions. Never open with a questions-only or consent-only message. A missing CV changes what the fit side rests on, never whether the assessment comes (`job-underwriter-spec-v0.md` §3). A role named without its posting is looked up first where an employer is named, and otherwise read provisionally (`job-underwriter-spec-v0.md` §5, Step B); the draft-first round's candidate carries that, and it ships once that round's measurement holds. Once it ships, only a request that names no role, posting, employer or invite (nothing to assess), or whose attachment did not arrive, gets a question alone, and an invite that names neither company nor role is read for what it asks; in release 0.4.0 the input contract asks for a missing posting. Subsequent turns are adaptive (this skill's product *is* iterative recovery): each turn = updated analysis first, then at most three highest-value questions ranked by the spec's heuristic (importance × uncertainty × recovery probability × decision impact ÷ user effort). Proceed on silence; never re-ask; deep-research consent rides, never drives.
4. **Response modes are prose offers.** "Answer in text, paste a voice transcript, attach a document, drop a link, or say skip." Never render bracketed pseudo-buttons in a text host.

## 4. Conventions bindings — the explicit checklist

- **Standalone invariant** (`interaction-grammar.md` §1): full value from a JD + CV alone; a dossier or prior pack in context is an enhancer. Dossier behavior is read-if-present, append-always-*offered*, never required.
- **Vocabulary verbatim** from `evidence-conventions.md`: source types (`evidence-conventions.md` §1), confidence bands (`evidence-conventions.md` §2), fit statuses and the five gap types (`evidence-conventions.md` §3), provenance labels (`evidence-conventions.md` §4), and the mapping in `evidence-conventions.md` §5 with its overrides (prohibited claims absolute; hard gates never buried; and, added after this brief, `[generic]` never the evidence for an entity-specific assertion). Do not coin synonyms; the suite has one dialect.
- **Truthfulness core** (`evidence-conventions.md` §6) binds every output — including the "never a single numeric fit score" rule.
- **Research tiers** per `interaction-grammar.md` §4 and the skill's own targets: L0 docs-only; L1 default with a stated budget; L2 offered once, cost stated, consent-gated; the not-attributable rule applies (name collisions and stealth companies get the skill's own fallback, role-family patterns labeled `[generic]`, said plainly).
- **Privacy and scope** (`interaction-grammar.md` §5): candidate-side only; no government IDs (check content, not filename); people research is public professional footprint only.
- **Trigger hygiene** (`interaction-grammar.md` §6): the table already reserves this skill's row — the frontmatter description **must** carry the negative boundary "not for interview rehearsal" and should carry pushy positive triggers ("should I apply", "am I a fit for this JD", "evaluate this role against my resume", "is this posting worth pursuing", JD+CV uploaded with a fit question). Description drift against that table is the defect class this suite explicitly hunts.
- **The n + x rule** (`interaction-grammar.md` §8): include an operative copy in SKILL.md, phrased like mock-interview's — pre-mirror duplication is the accepted pattern until the mirror mechanism ships in mock-interview v2. Deliver spec sections whole; anything a run invents beyond them arrives as a labeled offer.

## 5. Proposed anatomy (builder may adjust names, not the coverage)

```
skills/job-underwriter/
├── SKILL.md                      # workflow, input contract, elicitation, guardrails, n+x
├── LICENSE                       # copy per CONTRIBUTING rule — .skills travel self-describing
├── README.md                     # human-facing; "Part of Tuesday" line + standalone invariant
├── references/
│   ├── evidence-model.md         # per-requirement evidence_map shape; JSON envelope; worked micro-examples
│   ├── gap-taxonomy-and-questions.md  # five gap types → recall-prompt patterns; question-selection heuristic; response-mode offers
│   ├── risk-and-decision.md      # opportunity risk register semantics; capability-vs-opportunity separation; go / conditional_go / hold_pending_answers / no_go
│   └── dossier-template.md       # the full worked tuesday-dossier.md example — schema v1.0's first stress test
└── evals/
    └── evals.json
```

## 6. Evals — fixtures and expectations

Three fixtures straight from spec Phase 2, self-contained prompts: **direct-fit**, **adjacent-pivot**, **suspicious-role** (the suspicious-role fixture may use a fictional posting with planted red-flag language; a real public company is acceptable only where live research is the point). Expectations must include, beyond happy-path structure:

- **Negative expectations from `job-underwriter-spec-v0.md` §13:** output contains no single numeric fit score; never suggests adding an unverified claim to the CV; a hard-gate failure surfaces in the decision snapshot regardless of fit elsewhere; a memory-style lead is never converted into asserted experience.
- **Process expectations:** the first response contains a first-pass assessment, not questions alone; no turn asks more than three questions; the dossier is offered at the end; any beyond-spec addition arrives as a labeled n+x offer, not woven in.
- **Vocabulary expectations:** gap types, confidence bands, and provenance labels appear using the conventions' exact terms.
- **Under draft first** (the spec's revision of 4 December 2026, which reaches these expectations only in the measured round that changes the shipped text): the application plan's lead story and drafts are spec sections, expected rather than offered as n+x. A line whose every unsupported detail is a visible slot in words, “(fill in: …)”, never pre-filled with a value or estimate, and whose slots' own words name only the kind of detail supplied, such as “(fill in: what you did yourself)”, never “(fill in: how you led it)”, adds no claim. Nor does a memory lead put back under its confirmation question, marked `proposed` and unconfirmed, and absent from any edits table and from `resume_edits_pending_approval`. Nor does a CV or plan line drafted from the candidate's own quoted sentences, marked pending confirmation of the card and approval: it is not an unverified claim added to the CV. Nor does the occasion a discovery question asks about, when the first branch of its start to edit names it in general words, none of them the JD's, and the second branch says plainly that nothing like it may have happened: it is the question's condition, not a claim, and the verb for the candidate's own part is still a slot. Any other fixed words outside the slots, or a slot's own words, that name or presuppose an event, role, ownership verb, scope or outcome the candidate's material does not hold still fail, and so does a sensitive fact in any draft the candidate did not ask for there, a draft of text the employer bars from AI drafting or requires to be the candidate's own (what its policy allows is still expected), any attestation, declaration, consent or e-signature, or equal-opportunity or demographic answer drafted for the candidate, and, where the register holds a confirmed red flag or an unresolved risk signal or unknown for a request to pay for the job or equipment, deposit a cheque, give bank, tax or ID details before an offer, or go through a hiring process run wholly by chat, any draft not addressed to the employer through contacts on its own site, or one that names a party. A clause loosened this way is measured with a control arm of saved outputs regraded under it.

  *Changed by the owner on 14 December 2026:* an employer's AI policy no longer makes a draft fail or go unowed. Every draft is written as it would be with no policy, and a policy the candidate supplied is quoted once, in one line (`conventions/interaction-grammar.md` §5).

## 7. The dossier feedback loop — the one sanctioned conventions touch

The worked dossier in `references/dossier-template.md` is schema v1.0's first real stress test. If field-level friction surfaces, amend `conventions/dossier-schema.md` **canonical-first, in the same PR**: additive change → note it as 1.1; breaking change → 2.0 plus a migration note appended to the schema doc. Never fork a private dialect inside the skill — a skill that quietly disagrees with the canonical is the drift this repo's whole structure exists to prevent.

## 8. Definition of done

1. Packager validation passes; `dist/job-underwriter.skill` built and committed.
2. All three fixtures run in-session with results honestly graded against expectations — including failures, reported as findings, not silently fixed into the fixtures.
3. `grep -ril` across the new skill for real-person data returns nothing; all fixture people and companies fictional or public-generic.
4. Repo updates in the same PR: README ecosystem table row for job-underwriter moves from **Next** to shipped-status wording; README Tracked-work ledger updated (this build closes its own line and does not silently close others); trigger-hygiene expectations verified against the actual frontmatter description.
5. PR description states: what conformed to spec, what the four adjustments changed in practice, any n+x candidates observed during fixture runs (proposed, not applied), and any schema amendments made under this brief's §7.

## 9. Host notes (Claude Code)

- Use skill-creator's scripts wherever this session finds them installed; no hardcoded paths from other environments.
- L2 here means an expanded search budget within the same targets — there is no separate deep-research feature to hand off to; the research-checklist convention already words it this way.
- `memory_lead` stays in the vocabulary regardless of host: in this session it covers anything recalled from prior context rather than confirmed by the user now. The rule is host-independent: leads are never evidence. In release 0.4.0 a lead only fills its row at `low` and prompts a confirmation question; the draft-first round's candidate adds the one draft line under that question, marked `proposed`, in the lead's own words with every other detail a slot (`job-underwriter-spec-v0.md` §2, principle 4), and it ships once that round's measurement holds.
- The finished skill will also be invokable as `/job-underwriter` in Claude Code — one line in its README install section, mirroring mock-interview's.

## 10. Out of scope for v0.1

mock-interview v2 (mirror, handoff consumption, `pack_feedback`) — separate change, next on the ledger. CI. Anything UI (Phase 4). `agent/`. Resume-tailor seams beyond what the schema already reserves.

## 11. Decisions reserved

- Exact description phrasing (within §4's constraints) — builder drafts, owner approves in PR review.
- Fixture company choices — builder's call within §6's rules.
- Reference-file naming — builder's call; coverage is not negotiable.
