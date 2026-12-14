# job-underwriter

A Claude skill that underwrites a specific job opportunity: it evaluates the role against your real evidence, recovers overlooked-but-truthful experience your CV omits, classifies each gap (a presentation problem, a discovery problem, transferable-adjacent work, a genuine capability gap, or a failed hard gate), independently assesses the opportunity itself for risks and red flags, and delivers a go / conditional-go / hold / no-go decision with an evidence-backed application plan. Never a single fit score, never an invented claim — every conclusion traces to a source or is labeled as inference.

Part of [Tuesday](../../README.md), job-hunt support from applications to interviews: Tuesday runs this module when a request needs it. It needs nothing else to give a complete result — Tuesday's shared artifacts (like the dossier) enhance it; they never gate it.

## Install

This module is part of Tuesday and installs with it: follow Tuesday's [Install section](../../README.md#install) for where you use Claude. Tuesday runs this module when a request needs it. In Claude Code, `/tuesday:job-underwriter` (the plugin) or `/job-underwriter` (a personal or project install) runs it directly; on claude.ai, Tuesday chooses the module for you. There is no separate install of this module.

## First prompt

You don't need to name the module — "is this one worth applying for?" with a JD is enough: Tuesday picks the request up and runs this module. The ideal first prompt front-loads what the skill would otherwise ask:

```
Should I apply to this? [JD pasted or attached]
My CV is attached. I'm at the [evaluating / applying / interviewing] stage.
Non-negotiables: [comp floor, location/remote, authorization, schedule].
[Optional: portfolio link, prior resume, "do the deeper research pass."]
```

The bare minimum also works — a JD and a fit question — you'll get a first-pass underwriting immediately, plus at most three questions aimed at whatever would most change the decision.

## What to provide

| Tier | Inputs | If missing |
|---|---|---|
| Core | The job description, or the role and employer named | Named without the posting, it looks for the posting, else reads the role provisionally from its family, never as this employer's requirements. Only a request naming no role, employer or invite, or whose attachment did not arrive, gets a question and nothing else |
| Sharpens | Your CV (or background in prose), your non-negotiables | Fit side runs on a dossier's verified evidence where there is one, else degrades to a self-assessment worksheet; hard-gate checks marked unknown |
| Optional | Portfolio, repos, prior resumes, reviews, work samples, a `tuesday-dossier.md` from an earlier session | Confidence stays where the evidence supports it — the upgrade menu says, row by row, what each artifact would change |

The skill asks at most three questions per turn, always alongside an updated analysis, and proceeds if you ignore them. It never re-asks, and "skip" is always an accepted answer.

**Privacy by design:** never upload government IDs — the skill won't repeat or use one. A professional license or registration counts as evidence, described by its kind, issuer, class, status and expiry, and its number never goes into a web search or page fetch. Candidate-side only; it declines employer-side screening use. Research on named people is public professional footprint only.

It's an AI assistant and can make mistakes. It points out warning signs in what you share, but it can't confirm who an employer, recruiter or sender really is. Please check before you act; the decision is always yours.

## The dossier

At the end, the skill offers (never forces) a `tuesday-dossier.md` — a human-readable underwriting report with a machine-readable envelope at the bottom, saved on a yes in `job-search/<employer>-<role>/`. A later mock-interview session finds it there in Claude Code, or in Cowork given the same folder; on claude.ai, attach it. The prep pack then starts from your verified evidence, your likeliest objections, and the risks worth validating live, instead of from scratch.

## What's in this folder

```
job-underwriter/
├── SKILL.md                            # the skill itself — instructions Claude follows
├── README.md
├── LICENSE
├── references/
│   ├── evidence-model.md               # evidence vocabulary, map row shape, confirmation card
│   ├── gap-taxonomy-and-questions.md   # five gap types, recovery patterns, question selection
│   ├── risk-and-decision.md            # signal classes, red-flag patterns, decision semantics
│   ├── dossier-emission.md             # emission rules for tuesday-dossier.md
│   ├── dossier-worked-report.md        # worked dossier, the report: every assessment's sections
│   ├── dossier-worked-envelope.md      # worked dossier, the JSON envelope
│   ├── rationale.md                    # why the rules are shaped as they are; not required reading
│   ├── evidence-conventions.md         # mirror of conventions/ — source types, bands, labels
│   ├── reframing-audit.md              # mirror of conventions/ — six drift axes, five disciplines
│   ├── interaction-grammar.md          # mirror of conventions/ — standalone invariant, research tiers
│   ├── output-discipline.md            # mirror of conventions/ — seven rules on a response's shape
│   ├── dossier-schema.md               # mirror of conventions/ — the shared dossier's schema
│   └── citations.md                    # mirror of conventions/ — sources behind the outside claims, verbatim
└── evals/
    └── evals.json                      # 11 test fixtures with verifiable expectations
```

`evals/` holds development fixtures and is left out of every build. `README.md` rides along in the Claude Code builds but is inert at runtime — Claude only loads files that `SKILL.md` points to.
