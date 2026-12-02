"""One-off repair (2026-12-01): explanations rendered a single-answer reason written as "A=Name: why"
as "**B. A=Name (correct):**". qgen now strips the prefix; this removes it from published explanations.

    python3 tools/qgen/oneoff/fix_letter_prefix.py          # rewrite data/explanations/*.json, print counts
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[3]
PAT = re.compile(r"(\*\*[A-F]\. )[A-F]=\s*")
# older form: the name was not split off, so the line reads "**B. (correct):** C=Name: why"
PAT2 = re.compile(r"\*\*([A-F])\. \(correct\):\*\* [A-F]=\s*(.{2,120}?):\s+")


def main():
    total = 0
    for f in sorted((ROOT / "data" / "explanations").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        n = 0
        for k, v in d.items():
            new, c = PAT.subn(r"\1", v)
            new, c2 = PAT2.subn(lambda m: f"**{m.group(1)}. {m.group(2)} (correct):** ", new)
            c += c2
            if c:
                d[k] = new; n += c
        if n:
            f.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print(f"{f.name}: {n}")
            total += n
    print("total", total)


if __name__ == "__main__":
    main()
