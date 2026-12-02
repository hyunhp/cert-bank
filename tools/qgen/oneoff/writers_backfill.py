"""One-off backfill of tools/qgen/writers.json (2026-12-01): which batch file last wrote each question.

    python3 tools/qgen/oneoff/writers_backfill.py            # report only
    python3 tools/qgen/oneoff/writers_backfill.py --write    # (re)write tools/qgen/writers.json

Needs the full git history (`git fetch --unshallow` in a shallow clone).
- File order (the ingest sequence numbers in "files"): the order in which git added the batch files
  (commit order, then path). It matches "higher NN wins" inside a folder and settles e90 vs eNN and fix files of
  other folders that rewrite the same question.
- For every question written by two or more files, the latest file is its writer ("stem" for full blocks;
  "explanation" for explain blocks, full blocks with G:, and short full blocks whose explanation is published).
- Verification: the latest writer's block must reproduce the published stem/options (and explanation); the report
  lists every contested question where it does not.
"""
import collections, pathlib, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))   # tools/qgen
import qgen


def git_add_order():
    out = subprocess.run(["git", "-C", str(qgen.ROOT), "log", "--reverse", "--format=format:C", "--name-only",
                          "--diff-filter=A", "--", "tools/qgen/batches"], capture_output=True, text=True, check=True).stdout
    order, n = {}, 0
    for ln in out.splitlines():
        if ln == "C":
            n += 1
        elif ln.endswith(".txt") and "tools/qgen/batches/" in ln:
            order.setdefault(ln.split("tools/qgen/batches/", 1)[1], n)
    return order


def block_rows(key, path, state, pub):
    """(kind, qid, published content matches) for every block of one file."""
    rows = []
    for blk in qgen.parse(path):
        errs = []
        b = qgen.build(blk, errs)
        if not b or b.get("services_only"):
            continue
        if b.get("explain_only"):
            try:
                text = qgen.rich_explanation({k: b[k] for k in ("bg", "why", "wrong", "take", "why_by", "keys")}, list(b["choices"]))
            except KeyError:                  # its X: letters no longer fit the published choices
                text = None
            rows.append(("explanation", b["id"], text == pub[b["id"]]["explanation"]))
            continue
        qid = b["pin"] or state.get(b["hash"])
        q = pub.get(qid)
        if not q:
            continue
        same = q["stem"] == b["stem"] and qgen.same_choices(q, b)
        rows.append(("stem", qid, same))
        xm = False
        if same:
            by_text = {t: k for k, t in b["choices"].items()}
            try:
                xm = qgen.explanation(b, [by_text[c["text"]] for c in q["choices"]]) == q["explanation"]
            except KeyError:
                pass
        if b["bg"] or xm:                     # a short block that is not published left a detailed explanation alone
            rows.append(("explanation", qid, xm))
    return rows


def main():
    order = git_add_order()
    files = sorted((p.relative_to(qgen.BATCHES).as_posix() for p in qgen.BATCHES.rglob("*.txt")),
                   key=lambda k: (order.get(k, 10 ** 9), k))
    missing = [k for k in files if k not in order]
    state, pub = qgen.load_state(), qgen.published()
    writers = {"files": {k: n for n, k in enumerate(files, 1)}, "stem": {}, "explanation": {}}
    by = collections.defaultdict(list)
    for k in files:
        for kind, qid, match in block_rows(k, qgen.BATCHES / k, state, pub):
            by[kind, qid].append((k, match))
    stats, odd = collections.Counter(), []
    for (kind, qid), rows in sorted(by.items()):
        names = sorted({k for k, _ in rows}, key=writers["files"].get)
        if len(names) < 2:
            continue
        latest = names[-1]
        writers[kind][qid] = latest
        ok = any(m for k, m in rows if k == latest)
        stats[kind, "latest file published" if ok else "latest file NOT published"] += 1
        if not ok:
            odd.append(f"  {kind} {qid}: latest {latest}; published matches {[k for k, m in rows if m] or 'none'}")
    print(f"{len(files)} batch files ({len(missing)} not in git yet: {missing[:5]})")
    for k, n in sorted(stats.items()):
        print(f"  {k[0]:11} {k[1]}: {n}")
    print("\n".join(odd))
    if "--write" in sys.argv:
        qgen.save_writers(writers)
        print(f"wrote {qgen.WRITERS.relative_to(qgen.ROOT)}")


if __name__ == "__main__":
    main()
