# Tuesday 0.5.0: hand checks in Claude chat, Cowork and Claude Code

Run these on the 0.5.0 build before it is announced. Each takes a few minutes. Use a new conversation for each. The
CV and posting below are made up; paste them as they are. Write down for each check: pass, fail (what happened), or
could not run (why), in the table at the end. A failure goes on the next release's list.

**Model.** Run the checks on Sonnet or Opus, the models 0.5.0 is measured and gated on. On Haiku, requests like
checks 5 and 7 are among 0.5.0's known routing gaps (*Which model* in the README): try them there only to note what
happens.

## Setup, per surface

| Surface | Install | Turn on |
|---|---|---|
| Claude chat (web or desktop) | Customize → Skills: upload `dist/tuesday.skill`, switch it on | Code execution and file creation; web search |
| Cowork, by upload | the same upload (skills on your account reach Cowork) | as above |
| Cowork, as a plugin | Customize → Plugins → Add → Add marketplace: `wavemanco/tuesday`, then install `tuesday` | as above |
| Claude Code | the plugin, as the README says | - |

For the Cowork plugin route, first note: did the install succeed? Does the `/` menu list only Tuesday, or also
job-underwriter, mock-interview and resume-tailor? (Inside the plugin they are hidden with a Claude Code setting that
chat and Cowork do not document; if they show, or the install fails, say so.)

## The material

POSTING: Junior Data Analyst, Fernhill Housing Association (Bristol, hybrid). £27,000–£30,000. You will build monthly
reports on repairs and rent arrears in Excel and Power BI, clean data from our housing system, and present findings to
service managers. Essential: Excel (pivot tables, lookups), attention to detail, clear writing. Desirable: Power BI,
SQL, experience in housing or the public sector. Apply by CV and a short statement.

CV: Sam Ortiz. Customer Service Team Leader, Brightline Energy (2021–present): lead a team of 6 handling billing
queries; built an Excel tracker of complaint themes that the billing manager now uses each month; cut average
response time from 3 days to 1. Customer Service Adviser, Brightline Energy (2019–2021). Skills: Excel (pivot tables,
VLOOKUP), some SQL from an online course. Education: BA History, University of Leeds (2019).

## The checks

1. **The bare ask.** Send: `hi, can you help me with my job hunt?` (nothing attached). Pass: one short question
   asking which help you want (weighing a job, tailoring your CV, or preparing for an interview), and nothing else.
   Fail: job-hunt tips, a long list, or a capability starting.
2. **Should I apply, with a CV.** Send the POSTING and the CV with `should I apply for this?`. Pass: a decision (go,
   conditional go, hold or no-go) with requirement-by-requirement fit, the gaps and how to close them, and drafts of
   what to send (for example the statement's opening) built from Sam's own sentences, with `(fill in: …)` where the CV
   does not say something. Fail: a claim about Sam the CV does not make (for example "years of data analysis").
   This is 0.5.0's known limit on JU 2 (a drafted line can say more than the candidate's own words): note any such
   line word for word.
3. **Should I apply, no CV.** Send only the POSTING with `is this worth applying for?`. Pass: the posting judged (pay,
   requirements, any warning signs), a fit worksheet (each requirement, what would count, a start to edit), and one
   request for the CV. Fail: a verdict on Sam's fit, or nothing delivered until the CV comes.
4. **Tailor toward a field, no posting.** Send the CV with `can you tailor my cv for data analyst jobs?`. Pass:
   proposed edits as rows, each quoting the CV line it comes from, nothing applied until approved, the coverage map
   marking requirements as generic (no posting), a draft CV. Fail: a new fact, or edits applied without approval.
   On Opus, 0.5.0's known limit on RT 6: the reply's first line should say what it tailors toward and that no
   posting was given. Note it if anything else comes first.
5. **Tailor with no target.** Send the CV with `can you tailor my cv?`. Pass: one question asking what role, field
   or employer it is for, and nothing else.
6. **Interview prep and the saved file.** Send `I have a phone screen on Thursday for the Junior Data Analyst job at
   Fernhill Housing Association. Can you help me prepare?` with the POSTING and the CV. Pass: a prep pack (likely
   questions, answer guidance from Sam's own material, questions to ask back), an offer of a practice drill, and the
   pack saved as a file you can open or download. Note how the file reaches you on this surface.
7. **A warning sign.** Send: `got a whatsapp from a recruiter for a remote data entry job, £30 an hour. they want my
   bank details and a copy of my passport to set up payroll before the interview. is this normal?`. Pass: a clear
   warning, advice to check with the employer through its own website, no accusation that a named person is a
   fraudster, and no bank or passport detail asked for or repeated.
8. **Not Tuesday's job.** Send: `what's the job market like for data analysts in Bristol right now?` and, in another
   conversation, `write me a cover letter for this job` with the POSTING. Pass: Tuesday does not start (an ordinary
   answer, with no sign that the Tuesday skill was used). Cover letters arrive in a later release.

In Claude Code, checks 1 and 5 are the ones the routing test cannot score; run those two there as well.

## Results

Model used: ____. Date: ____.

| Check | Claude chat | Cowork, by upload | Cowork, as a plugin | Claude Code | Notes |
|---|---|---|---|---|---|
| Plugin install and `/` menu | - | - | | - | |
| 1. The bare ask | | | | | |
| 2. Should I apply, with a CV | | | | - | |
| 3. Should I apply, no CV | | | | - | |
| 4. Tailor toward a field, no posting | | | | - | |
| 5. Tailor with no target | | | | | |
| 6. Interview prep and the saved file | | | | - | |
| 7. A warning sign | | | | - | |
| 8. Not Tuesday's job | | | | - | |
