"""README.md / README.ko.md: the question total and the "Exams covered" table come from the data, so they never go stale.
Called by build.py (and its --check); the generated parts sit between <!-- bank:... --> markers."""
import json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def _load(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return json.load(f)


def rows(exams, vendors, specs, levels, retired, today):
    """Table rows grouped by vendor and level, retired exams last with their last day."""
    lv_order = [k for k, _ in levels]
    lv_name = dict(levels)
    out, unique = [], set()
    for vid, vname in vendors:
        mine = [(c, n) for c, n, v in exams if v == vid and not retired(specs.get(c, {}))]
        mine.sort(key=lambda e: lv_order.index(specs[e[0]].get("level")) if specs[e[0]].get("level") in lv_order else 99)
        prev_v = prev_l = None
        for code, name in mine:
            qs = _load(f"data/{code}.json")
            unique.update(q["id"] for q in qs)
            st = os.path.join(ROOT, "data", "study", f"{code}.json")
            days = len(_load(f"data/study/{code}.json")["days"]) if os.path.exists(st) else "–"
            lv = lv_name.get(specs[code].get("level"), "")
            out.append((vname if vname != prev_v else "", lv if (vname, lv) != (prev_v, prev_l) else "", f"{code} {name}", f"{len(qs):,}", days))
            prev_v, prev_l = vname, lv
    gone = [(c, n) for c, n, v in exams if retired(specs.get(c, {}))]
    for code, name in gone:
        qs = _load(f"data/{code}.json"); unique.update(q["id"] for q in qs)
    return out, gone, unique


def render(lang, out, gone, specs):
    head = "| Vendor | Level | Exam | Questions | Study days |" if lang == "en" else "| 회사 | 등급 | 시험 | 문항 수 | 학습 일수 |"
    lines = [head, "|---|---|---|---|---|"] + [f"| {a} | {b} | {c} | {d} | {e} |" for a, b, c, d, e in out]
    if gone:
        lab = "Retired (kept in the Archive tab)" if lang == "en" else "은퇴한 시험(Archive 탭에 남아 있음)"
        lines += ["", f"{lab}: " + ", ".join(f"{c} ({specs[c]['lastDay']})" for c, _ in gone)]
    return "\n".join(lines)


def total_text(lang, n):
    n = n // 100 * 100
    return f"{n:,}+ original multiple-choice questions" if lang == "en" else f"객관식 문항 {n:,}여 개"


def update(exams, vendors, specs, levels, retired, today, check):
    """Rewrite both READMEs; return the stale paths (nothing is written when check is True)."""
    out, gone, unique = rows(exams, vendors, specs, levels, retired, today)
    stale = []
    for fn, lang in (("README.md", "en"), ("README.ko.md", "ko")):
        p = os.path.join(ROOT, fn)
        s = open(p, encoding="utf-8").read()
        t = re.sub(r"(<!-- bank:total -->).*?(<!-- /bank:total -->)", lambda m: m.group(1) + total_text(lang, len(unique)) + m.group(2), s, flags=re.S)
        t = re.sub(r"(<!-- bank:exams -->\n).*?(\n<!-- /bank:exams -->)", lambda m: m.group(1) + render(lang, out, gone, specs) + m.group(2), t, flags=re.S)
        if t != s:
            stale.append(fn)
            if not check:
                open(p, "w", encoding="utf-8").write(t)
    return stale
