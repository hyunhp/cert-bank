# Question pool expansion pipeline

Target: 5 full exams per certification (65-question exams 325, 75-question exams 375, AIB-C01 425).

```bash
python3 tools/qgen/qgen.py report                 # every exam: pool vs target, multi-answer %, answer positions, longest-correct %
python3 tools/qgen/qgen.py plan AIB-C01           # gaps per domain and task statement
python3 tools/qgen/qgen.py check <batch.txt>      # validate only
python3 tools/qgen/qgen.py ingest <batch.txt>     # validate, then write data/*.json
```

Batches live in `tools/qgen/batches/<EXAM>/bNN.txt` and are the source of truth for added questions
(format in the docstring of `qgen.py`). `tools/qgen/ingested.json` maps each block to its question id, so
re-ingesting an edited batch updates questions in place and keeps their published choice order.
Use `I: Qxxxxxx` inside a block to keep the id when rewriting its stem.
`tools/qgen/writers.json` records the ingest order of every batch file and, per question rewritten by more than one
file, the file that last wrote its stem/options (`stem`) and its explanation (`explanation`). `check`/`ingest` refuse a
block of an older file ("superseded by <file>; edit that file or pass --force"), so re-ingesting an old batch cannot
revert a later fix; the latest writer can always re-ingest. Backfill (2026-12-01, git order in which the files were
added): `tools/qgen/oneoff/writers_backfill.py`.

Checks that reject a batch:
- schema: header fields, 4 choices (single answer) or 5 (multi-answer, stem ends with "(Select TWO)"),
  a reason for every wrong choice, no duplicate choices
- near-duplicates of existing questions in the same exams (cosine ≥ 0.72 on stem + correct answer; 0.55+ is a warning)
- length bias: correct answer much longer than every distractor in >25% of questions, or simply the
  longest option more often than chance allows
- superseded: the block's question was rewritten by a batch file ingested later (writers.json; `--force` overrides)

Warnings (data-driven; `python3 tools/qgen/qgen.py lint` runs them over the published bank, which is clean):
- a stem or option uses an old service name that the exam's current guide no longer uses
  (`cues/renames-2026-11.json` `_check`, the machine-readable form of `_wording`; keep the two in step)
- a correct option names a closed/sunset service while the stem does not say the customer already uses it
  (`cues/closed-keys-2026-12.json` `_check`; questions with an audit row ok / note-added / borderline are exempt)

On ingest the correct answer is placed in the least-used position for that exam, the explanation is
assembled in the site's three-part format, shared questions (`+SOA-C03:D2`) are written to every exam
file and to `data/exam-domains.json`.

After ingesting: run `node tools/tests/mock_unit_test.mjs`, `python3 tools/tests/mock_e2e_test.py`, and for
structural questions consider a diagram (`tools/diagrams/`).
