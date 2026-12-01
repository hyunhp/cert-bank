"""One-off repair (2026-12-01): explanations rendered a single-answer reason written as "A=Name: why"
as "**B. A=Name (correct):**". qgen now strips the prefix; this removes it from published explanations.

    python3 tools/qgen/fix_letter_prefix.py          # rewrite data/explanations/*.json, print counts
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
PAT = re.compile(r"(\*\*[A-F]\. )[A-F]=\s*")


def main():
    total = 0
    for f in sorted((ROOT / "data" / "explanations").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        n = 0
        for k, v in d.items():
            new, c = PAT.subn(r"\1", v)
            if c:
                d[k] = new; n += c
        if n:
            f.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print(f"{f.name}: {n}")
            total += n
    print("total", total)


if __name__ == "__main__":
    main()
