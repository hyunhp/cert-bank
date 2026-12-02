# cert-bank (formerly aws_qbank) — working notes for Claude Code

Static GitHub Pages site with original certification practice questions, grouped by vendor
(AWS, Palantir, Microsoft Azure, Google Cloud, Databricks, HashiCorp). The repo was renamed from `aws_qbank` on 2026-10-14; Pages now serves https://hyunhp.github.io/cert-bank/ and the old address no longer redirects. No build step: `index.html`, `js/*.js`, `data/*.json`, `diagrams/*.json`.
Explanations live apart from the questions: `data/<EXAM>.json` has none, `data/explanations/<EXAM>.json` is `{id: text}`
(qgen `load_exam`/`save_exam` merge and split them; the site fetches them on first reveal).
Shared questions (a question that belongs to several exams, e.g. SAP-C02 -> SAP-C03) sit in every exam file with the PRIMARY
exam's `domainCode`/`taskId`; the other exams' domain and task come from `data/exam-domains.json` and `data/exam-shared-tasks.json`.
So `data/SAP-C03.json` has questions whose raw `domainCode: D2` means SAP-C02 "Design for New Solutions", not SAP-C03 "Security".
qgen therefore stamps `examDomain` and `examTask` (this exam's own values) into every question of every exam file
(`python3 tools/qgen/qgen.py stamp`; ingest/share run it). Anything that reads the raw files (reports, exports, article
generators) must group by `examDomain`/`examTask`, never by `domainCode`/`taskId`. `tools/tests/data_scope_test.py` guards it.
Section filter chips (domain/task, `#exam=X&d=D4&t=T4.1`), per-domain accuracy (localStorage only, not in the bookmark
backup) and the mock exam "one section only" option read `data/exam-specs.json`, `exam-domains.json` and
`exam-tasks.json` (English task names; keep it in step with `tools/qgen/tasks.json`).
Exam list (one source, owner 2026-12-01): `exam-specs.json` gives each exam `name`, `vendor`, `level` (and `lastDay`; `estimated` = which of `questions`/`minutes` are our assumptions, not vendor-published); key
order = display order inside each vendor tab and level; `_vendors` = vendor tabs in order. `build.py` writes the
`// <exam-list>` block (`EXAM_LIST`, `LAST_DAY`, `VENDORS`) inline in index.html and study.html (no extra request before the
picker paints; never edit it by hand) and `?v=` stamps on `assets/site.css`/`chrome.css` in every page; site_test fails when stale.
Exam codes are globally unique (Palantir codes start with `PLTR-`), so links, bookmarks and stats carry no
vendor. Retired exams: once `lastDay` in `exam-specs.json` has passed, index.html (`isRetired`) and js/study.js move the exam to the `Archive` tab by itself; nothing is deleted. The static `exams/` list and hub move it at build time (`build.py` `retired`), so rebuild the day after a `lastDay` (site_test fails until then).
Keep the `aws_qbank_*` localStorage keys: renaming them would wipe every user's bookmarks and history.
Palantir exams publish a percent pass mark (`passingPct`) and no domain weights (`weightsAssumed`, equal weights).
**Before any `PLTR-*` work read `tools/qgen/PALANTIR.md`** (official facts and writing rules).
**Before any `AZ-*`, `AI-*` or `SC-*` (Microsoft) work read `tools/qgen/AZURE.md`** (for AI-901/AI-103/AI-300/AI-500 also
`tools/qgen/AZURE-status.md`); facts are checked on learn.microsoft.com only.
**Before any `GCP-*` (Google Cloud) work read `tools/qgen/GCP.md`**; facts are checked on docs.cloud.google.com and the
exam guide only (GCP-PAA also allows the official ADK/A2A/MCP/Antigravity hosts listed in GCP.md, owner 2026-12-02).
**Before any `DBX-*` (Databricks) work read `tools/qgen/DATABRICKS.md`**; facts are checked on docs.databricks.com and the exam guide only.
**Before any `TF-*` (HashiCorp Terraform) work read `tools/qgen/TERRAFORM.md`**; facts are checked on developer.hashicorp.com only.
**Before any `VLT-*` (HashiCorp Vault) work read `tools/qgen/VAULT.md`**; facts are checked on developer.hashicorp.com only.
Markdown notes (TODO.md, handoffs, PR bodies, reports) are written as compressed key summaries: follow `.claude/skills/md-summary/SKILL.md`.
Open work items are in `TODO.md` — read it at the start of a session, starting with its **Now** section (warm
start: what is in progress, on which branch, what comes next; keep it to ~10 short bullets of current state). Update
that section in every PR you merge; move superseded detail to `docs/TODO-LOG.md` (history, newest first).
Study guide: `study.html` + `js/study.js` read `data/study/<EXAM>.json` (day-by-day plans, edited directly,
not through qgen) and mark terms from `data/glossary.json` with tap/hover popovers (EN + KO). See
`tools/study/README.md` for the glossary rules and the planned (unbuilt) backend design.
Static site pages (crawlable, no JS): `exams/` (list + one hub per exam), `about.html`, `privacy.html`, `sitemap.xml`,
`assets/site.css`, all written by `python3 tools/site/build.py` from the data, `content/domain-briefs.json` (hand-written
per exam|domain) and exam-specs.json. Never hand-edit the output (also the `<exam-list>` blocks and CSS `?v=` stamps); qgen `stamp` (ingest/share) and `changes.py`
rerun it, and `tools/tests/site_test.py` fails when a page is stale. Indexable = sitemap pages only; tool screens (study.html)
carry `noindex`. Hosting stays GitHub Pages, no ads (owner 2026-11-13).
Guides: `content/guides/{en,ko}/<slug>.html` is the ONLY source of all 54 guides (owner 2026-11-13; blogger-publisher's
copy is frozen; EN from f3881bc, KO from 5406067), published in `content/guides/PUBLISHED.txt` order (~3 per PR, each
fact-checked; next slugs from `content/guides/ORDER.txt`; rules `content/guides/STYLE.md`; diagrams
`content/guides/diagrams/*.json` + `tools/site/make_diagrams.py`, EN only). `tools/site/guides.py` drops comment lines, maps old blog label links, and replaces the
blog's practice section with bank links; pages `guides/<slug>/` + `ko/guides/<slug>/` (hreflang pair). Edit wording that
says "this blog" in the copies.
Donations: `support.html` holds the payment links (`METHODS`; empty url = "coming soon"); the only other copy is the
Ko-fi badge in the Support section of `README.md` / `README.ko.md` (update all three if the Ko-fi page changes).
KakaoPay links only open in the phone app (404 in desktop browsers): the card shows `assets/kakaopay-qr.svg` and is a
link only on phones/tablets (user-agent check, not pointer type). If the
link changes, regenerate it (`segno.make(url, error="m").save(path, scale=1, border=2)`).
The header link, the sticky top bars (question bank exam bar, study day bar), the bottom card in `index.html`, the study
page header and the mock exam results all point to it.

Change log for the blog publisher (repo `hyunhp/blogger-publisher`, session `session_01Si5KVx8MgqrBHkp4YpUPFK`; it builds
practice-set posts from this bank and re-sends posts when a question changes): every PR that changes question data
(`data/<EXAM>.json`, `data/explanations/`, `data/exam-specs.json`) gets `data/changes/<PR>.json`. Open the PR, then run
`python3 tools/qgen/changes.py <PR> --note "why"` (diffs against origin/main; kinds: added, removed, stem, choices, answer, explanation, domain,
exam-added, exam-removed, lastDay, domains), commit the file to the same branch, merge. Entries marked `important` (stem, choices, answer, domain,
removed, any exam change) mean an old post is wrong or obsolete: after the merge send the publisher session a short `send_message`
(PR number + the important entries). Other kinds (added, explanation wording) get no message; the publisher reads `data/changes/`.
Question ids are never reused (qgen takes the next id above every id in the pool and in `tools/qgen/ingested.json`); fix a question
in place instead of delete + re-add. Announce a new `lastDay` (retired exam) as soon as it is known.

## Hard rules
- Reply to the owner in Korean (owner rule, 2026-11-08). Code, commands, paths, exam codes and quoted errors stay verbatim; committed files keep their own language (docs and batches in English).
- Never create files or folders the site reads whose names start with `_` (GitHub Pages/Jekyll
  drops them; `.nojekyll` is a safety net, not a license). Mock exam broke on 2026-09-26 because of this.
- Questions are added or changed only through batch files in `tools/qgen/batches/<EXAM>/bNN.txt`
  and `python3 tools/qgen/qgen.py ingest <file>`. Never hand-edit `data/<EXAM>.json`.
- `ingest` assigns question ids and rewrites shared data files: run it **one batch at a time,
  never in parallel**. Parallel work = writing batch files only.
- After editing `js/mock.js` or `js/study.js` run `python3 tools/stamp_version.py` (versions the script URL so a
  cached page and a new script, or the reverse, never meet).
- Never paste tokens into files or chat; push with the local git credential (gh auth / SSH).
- `main` takes changes only through a PR (branch, PR, merge via the REST API). Owner rule (2026-10-27): once all
  tests pass, merge without asking when nothing needs the owner's eye (bug fixes, small UI/text/doc edits), then
  report. Ask before merging bulk question adds or deletions, payment-link changes, data deletion, or anything not
  verifiable from the session (e.g. ko-fi.com and the live site are blocked by the network policy).

## Batch format (see tools/qgen/qgen.py docstring)
```
@ EXAM Dx Tx.x applied|advanced use-case|tradeoff|comparison|troubleshooting|definition [+OTHER:Dy]
S: stem (multi-answer stems end with "(Select TWO)")
A:..D: (E: for multi)   K: A  or  K: A,C
W: why correct   X: B=... | C=... | D=...   T: takeaway   V: services (optional)
G: background (detailed explanation; required style for all new and rewritten explanations)
```
Detailed explanations (see `tools/qgen/batches/ANS-C01/e01.txt` for the reference style):
- `G:` teaches the concept a learner needs first: `## Heading` lines, short paragraphs, `- ` bullets,
  `code` for CIDRs/ARNs/commands, a concrete example. `G:`, `W:`, `X:` may span lines.
- `W:` and each `X:` entry start with a short option name then a colon (`B=VPC peering: ...`) and give
  the real reason it works or fails; one `X:` entry per line. `T:` is the one-sentence key idea.
- Multi-answer questions: `W:` has one entry per correct option, one per line, like `X:`
  (`W: A=Name: why` / `D=Name: why`).
- Never refer to options by letter in the text ("option B"): ingest reorders choices.
- Service names (owner 2026-12-01): stems and options use the name the exam's current guide uses (a guide without the
  service: current docs name); explanations mention a rename once as `<guide name> (now <docs name>)`. Per-exam list:
  `tools/qgen/cues/renames-2026-11.json` `_wording`.
- Rewrite an existing question's explanation with an explain-only batch
  `tools/qgen/batches/<EXAM>/eNN.txt` using `@ Q001592 explain` blocks (G/W/X/T; X letters are the
  published letters). Ingest never replaces a detailed explanation with a short one.
Quality gates enforced by `qgen check`: schema, near-duplicates, length bias (correct answer
must not be clearly the longest option too often; write distractors as long and specific as the
answer), stem length. `python3 tools/qgen/length_bias.py <batch>` lists the questions to fix.

## Commands
- Plan gaps: `python3 tools/qgen/qgen.py plan <EXAM>`; status: `python3 tools/qgen/qgen.py report`
- Validate: `python3 tools/qgen/qgen.py check <batch>` (`--siblings` also compares with unpublished batches in the
  same folder); write: `... ingest <batch>`
- Docs for writers/reviewers: `python3 tools/learn_fetch.py [--grep "<terms>"] <url>` (shared text cache in
  ~/.cache/cert-bank-docs; batches list their pages as `# src: <url>` lines so reviewers reuse them)
- Tests (all must pass before commit): `python3 tools/run_tests.py` (every suite, 4 in parallel, ~80 s; a suite that
  fails is retried once alone and reported FLAKY if it then passes; `-j 1` runs them in order; words after it pick suites).
  The suite list lives in `tools/run_tests.py`. GitHub Actions (`.github/workflows/tests.yml`) runs the same on every PR,
  push to main and daily; add a new suite to `SUITES` there.
