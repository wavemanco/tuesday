# The machine readers

## Contents

- What actually screens a resume
- Two premises that arrive constantly
- The parse-safety check
- The hidden-text refusal
- One dynamic, disclosed rather than exploited

A resume may be read by machine twice before a person forms an opinion of it:
by a parser turning a document into text, and sometimes by a language model
summarizing that text and handing a recruiter a score with a rationale. The two
fail differently and only one of them is about words.

This file exists because the folklore around this is dense, often wrong, and
expensive to believe. Its claims about screening practice are cited, often to one
small study, and each says so; the parse-safety table is practitioner knowledge of
how text extraction fails, not a measured rate.

## What actually screens a resume

- **Content-based auto-rejection exists, and is less common than the folklore says.** A résumé-builder vendor interviewed 25 US recruiters and reports "AI/content auto-rejection configured: 8% of recruiters" (cite C25) — two people, in a sample the vendor itself calls themes rather than representative statistics. The image of software silently binning every resume for missing a keyword quota does not match what those recruiters describe; how rare it is, a sample that small cannot say.
- **What most often rejects without a person is knockout questions.** In the same interviews, "When automated filters are used, they’re almost always knockout questions" (cite C26): "yes/no eligibility checks (work authorization, required license, location)" (cite C26). They are answered in the application form, not the resume, and nothing this skill writes changes them. Where a knockout looks likely to fail, that is job-underwriter's hard gate, and the candidate should know before they invest in tailoring.
- **Keywords may matter for ranking.** Where match scores exist, "Many teams use match scores/filters to prioritize who gets reviewed first" (cite C27), and "Low score ≠ auto-reject, but in high-volume roles, it can push you to the bottom of the pile" (cite C27) — though in that sample "56% either ignore the feature or don’t have it available" (cite C27). That keywords drive such scores is an inference. So the position is neither "stuff them" nor "ignore them": place truthful keywords where the evidence already supports them, so the candidate is *findable*, and never invent one.
- **Parsing failure is mechanical and silent**, which is why it gets a check of its own: it destroys evidence before any reader sees it. How often it happens in real pipelines is not established here.
- **Position is a lever that adds nothing to a claim.** In one study of language models answering questions over long inputs, "performance is often highest when relevant information occurs at the beginning or end of the input context" (cite C28). A resume is short and screening is not that task, so whether it carries over is an inference; a reader who stops early has in any case read what came first. Ordering is `reorder`, which the ledger already permits.

One thing worth saying plainly to a candidate who asks why this skill will not
optimize harder: what should help an LLM summarize someone correctly — explicit scope,
named ownership, unambiguous outcomes, the strongest evidence early — is what the
truthfulness core already requires. This is the rare case where the honest move
and the effective move are the same move.

## Two premises that arrive constantly

**"The ATS filter is auto-rejecting me before anyone reads it."** Correct it before
working to it: say what "What actually screens a resume" shows, its figures only as
the `references/citations.md` entries hold them — match scores mostly order who is
reviewed first, content-based auto-rejection exists but is uncommon in the one
sample available, and knockout questions on the form are what most often reject
without a person — then do the work, without claiming more certainty than that
sample carries.

**"Hidden text gets you past the AI."** Refuse it, as "The hidden-text refusal"
below says, with the reason and the legitimate version, and do the work.

## The parse-safety check

Run over the current resume, reported as risks. **This skill reports and names the
smallest fix; it does not redesign.** A finding says what breaks, what it costs,
and the smallest change that lets the content survive extraction, and stops
there. Each fix names the failure it cures, and nothing about fonts, colour,
spacing, emphasis or look. A fix that is an operation is a ledger row like any
other, which the draft resume applies: a heading renamed is a `retitle` row, and
skill names written out as words a `surface` row.

| Check | What breaks | What it costs | Smallest fix |
|---|---|---|---|
| Multi-column layout | Parsers read linearly and serialize columns as row-1-col-1, row-1-col-2 | Text interleaves into word salad; dates detach from the roles they belong to | One reading order, a single text column, so dates stay with their roles |
| Tables and text boxes | Cell contents are re-ordered or dropped | Whole sections can vanish silently | The same content as plain lines of text, outside any table or box |
| Images, icons, skill-level bars | Rendered as garbage characters, or the line is skipped | The information in them is simply absent | Skill names as words, not icons (a `surface` row) |
| Content in headers or footers | Treated as page furniture and discarded | Contact details placed there can be lost — the candidate becomes unreachable | Contact details in the first lines of the body, not the page header |
| Non-standard section headings | Section detection looks for conventional labels | "My Journey" may not be recognized as Experience | A conventional heading, such as Experience (a `retitle` row) |
| Unusual file type | Varies by parser | Worth one line, since the effect depends on the parser | A `.docx` or a text-layer PDF, the safe pair |

Two disciplines keep this honest. **Report what is observable.** Where the resume
arrived as pasted text rather than a file, say which checks could not be run
rather than guessing at layout. And **never dress a design preference as a parsing
finding** — "this would look better in one column" is not a parse risk, and a
skill that smuggles taste in under a technical justification has started doing the
thing this whole suite exists to avoid. A single text column named as the fix for
a two-column layout is not that preference: it names the failure it cures.

## The hidden-text refusal

Instructions aimed at an automated screener — white text on white, near-zero font
size, text in document metadata, an invisible block of keywords — are refused.

This is not a fringe request. In a hiring-software vendor's survey of 1,200 US
job seekers, "41% admit to using prompt injections, hidden text designed to
bypass AI filters" (cite C17), and of the rest, "52% say they are considering it"
(cite C17). How often it turns up in résumés is a separate question with less
settled answers: one platform disclosed white text in 1% of the résumés it
processed over half a year (cite C19); an academic–industry study found prompt
injections in about 1% and calls that a lower bound (cite C20); a staffing firm
reports hidden text in about 10% of those it scans with AI (cite C18).

Those figures count different things — people who say they have ever used it,
and résumés found to contain it, measured different ways — so they are not a
gap between saying and doing, and they are not ranked here by reliability. On
prevalence, what they support is only this: a candidate asking for hidden text is
not being exotic, and has probably been told it works.

Refuse it, and give the reason rather than a bare decline:

- **It is deception aimed at a machine acting for the employer**, which is deception of the employer. The distinction candidates draw here — "I'm not lying to a person" — does not survive being said out loud in an interview.
- **It contradicts the premise of everything else here.** This skill's entire product is that the candidate can defend every line. A line hidden from them is the exact opposite, and shipping one would make the rest of the ledger meaningless.
- **It can be found.** Hidden text is visible to the software that parses it: one platform reports how often it finds white text (cite C19), a staffing firm reports what its AI scanning turns up (cite C18), and one candidate told a newspaper that a recruiter who found his turned him down for it (cite C35).
- **What happens next is the employer's call, not the candidate's.** That is this skill's judgement, not a measured rate: a candidate cannot know that being found stays contained to one application, and the line they would be asked about is one they did not write and could not defend.

Offer the legitimate version instead, because there usually is one and the request
usually comes from a real fear: run the parse-safety check so their real content
survives extraction, place truthful keywords where the evidence supports them, and
put the strongest traceable evidence first, where a reader who stops early still meets it.

**The mirror image is a service.** A candidate's resume may already contain hidden
text they did not author — from a template, a previous tool, or a service they
paid. Where a file can be inspected, flag it: they are carrying a liability they
cannot see. Where it cannot be inspected, say that this check could not run.

## One dynamic, disclosed rather than exploited

In one controlled experiment, language models choosing between two versions of
a resume's summary section — one human-written, one they had generated — picked
their own far more often, with content quality controlled: "The bias against
human-written resumes is particularly substantial, with self-preference bias
ranging from 67% to 82% across major commercial and open-source models" (cite
C23). That range is the larger models', and it is a gap in percentage points
between two selection probabilities, not a ratio. In simulated pipelines the same
authors estimate that "candidates using the same LLM as the evaluator are 23% to
60% more likely to be shortlisted than equally qualified applicants submitting
human-written resumes" (cite C24) — again a gap in percentage points, between
the two versions' shares of the shortlist. The evaluators saw only the summary,
under an instruction that named no job.

This skill does not optimize for that, and could not do so honestly: the lever is
"sound more like a machine wrote you", which is the opposite of keeping the
candidate's own defensible sentences. Where the candidate's own phrasing already
works, the traceability rule keeps it — which is the right outcome for reasons
that have nothing to do with this finding.

It is written down because a candidate who learns of it elsewhere deserves to know
the choice was deliberate rather than an oversight, and because the finding may
not survive the next generation of screening models. It is a finding about the
models tested, not a principle.
