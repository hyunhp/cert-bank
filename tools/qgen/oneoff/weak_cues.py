"""List weak 1-cue questions for the daily cleanup (A absolutes, L length, E stem echo).

python3 tools/qgen/oneoff/weak_cues.py [EXAM] [--top N]
Skips ids already listed in tools/qgen/cues/{g,c2-,c3-}*.json, pinned (I:) in any fNN.txt, or done in
cues/weak-progress.json. Score = strongest cue strength; exams ranked by count of hits with score >= 0.5.
"""
import json, re, sys
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[3]
CUES = ROOT / "tools/qgen/cues"
ABS = re.compile(r"\b(always|never|only|all|none|every|any|must|guarantee[sd]?|completely|entirely|fully|automatically|cannot|no)\b", re.I)
STOP = set("a an the of to for and or in on at by with from is are be it its this that which what when how use uses using company team needs need must should can will".split())

def words(t):
    return {w for w in re.findall(r"[a-z0-9][a-z0-9.-]{2,}", t.lower()) if w not in STOP}

def done_ids():
    s = set()
    for p in CUES.glob("*.json"):
        if p.name.startswith(("g", "c2-", "c3-")):
            for rows in json.load(open(p)).values():
                s |= {r[0] if isinstance(r, list) else r for r in rows}
    prog = CUES / "weak-progress.json"
    if prog.exists():
        for ids in json.load(open(prog)).get("done", {}).values():
            s |= set(ids)
    for f in (ROOT / "tools/qgen/batches").glob("*/f*.txt"):
        s |= set(re.findall(r"^I:\s*(Q\d+)", f.read_text(), re.M))
    return s

def score(q):
    ch = {c["key"]: c["text"] for c in q["choices"]}
    good = [ch[k] for k in q["correctKeys"]]
    bad = [t for k, t in ch.items() if k not in q["correctKeys"]]
    out = {}
    if not any(ABS.search(t) for t in good):
        n = sum(bool(ABS.search(t)) for t in bad)
        if n:
            out["A"] = n / len(bad)
    gl = sum(map(len, good)) / len(good); bl = sum(map(len, bad)) / len(bad)
    if gl > bl * 1.15:
        out["L"] = min(1.0, (gl / bl - 1) * 2)
    sw = words(q["stem"])
    ge = sum(len(words(t) & sw) for t in good) / len(good)
    be = max(len(words(t) & sw) for t in bad)
    if ge >= be + 2:
        out["E"] = min(1.0, (ge - be) / 4)
    return out

def main():
    args = sys.argv[1:]
    top = int(args[args.index("--top") + 1]) if "--top" in args else 0
    exams = [a for a in args if not a.startswith("--") and not a.isdigit()]
    skip = done_ids()
    specs = [k for k in json.load(open(ROOT / "data/exam-specs.json")) if not k.startswith("_")]
    hits, seen = {}, set()
    for ex in specs:
        p = ROOT / f"data/{ex}.json"
        if not p.exists():
            continue
        for q in json.load(open(p)):
            if q["id"] in skip or q["id"] in seen or q.get("examCodes", [ex])[0] != ex:
                continue
            s = score(q)
            if len(s) == 1:
                seen.add(q["id"])
                (c, v), = s.items()
                hits.setdefault(ex, []).append((q["id"], c, round(v, 2)))
    if not exams:
        rank = Counter({e: sum(v >= 0.5 for _, _, v in h) for e, h in hits.items()})
        print("total weak 1-cue:", sum(map(len, hits.values())))
        for e, n in rank.most_common():
            print(f"{e:12} strong {n:4}  all {len(hits[e])}")
        return
    for ex in exams:
        rows = sorted(hits.get(ex, []), key=lambda r: -r[2])
        for r in rows[:top or None]:
            print(*r)

main()
