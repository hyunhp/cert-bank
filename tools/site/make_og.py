"""Share cards (Open Graph images, 1200x630 JPEG) for link previews on LinkedIn, Slack, X, KakaoTalk.

    python3 tools/site/make_og.py          # writes assets/og/site.jpg and assets/og/<code>.jpg (one per exam)

Cards carry no question counts, so they only need a rerun when an exam is added or renamed.
tools/site/build.py points each exam hub at its card (and every other page at site.jpg); site_test checks that
every exam has one. Needs Playwright with Chromium (preinstalled in cloud sessions); fonts Inter + JetBrains Mono if installed.
"""
import html, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "site"))
from build import exams_from_specs, LEVELS  # noqa: E402

OUT = ROOT / "assets" / "og"
VENDOR_COLOR = {"aws": "#FF9900", "palantir": "#9AA5B1", "azure": "#3B9BFF", "gcp": "#34A853", "databricks": "#FF5F46",
                "hashicorp": "#B88CFF"}

CSS = """
*{box-sizing:border-box;margin:0}
body{width:1200px;height:630px;background:#10151C;color:#E7ECF2;font-family:"Inter","IBM Plex Sans","DejaVu Sans",system-ui,sans-serif;
  display:flex;flex-direction:column;justify-content:space-between;padding:64px 72px;position:relative;overflow:hidden}
body::before{content:"";position:absolute;right:-180px;top:-180px;width:620px;height:620px;border-radius:50%;
  background:radial-gradient(circle,rgba(30,90,168,.55),rgba(30,90,168,0) 70%)}
.brand{display:flex;align-items:center;gap:16px;font-size:30px;font-weight:700;position:relative}
.mark{display:grid;place-items:center;width:52px;height:52px;border-radius:12px;background:#1E5AA8;color:#fff;font-size:24px}
.vendor{font-size:26px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;position:relative}
.code{font-family:"JetBrains Mono","IBM Plex Mono","DejaVu Sans Mono",monospace;font-size:92px;font-weight:700;letter-spacing:-.01em;line-height:1.05;margin-top:10px}
h1{font-size:50px;line-height:1.15;font-weight:700;letter-spacing:-.015em;max-width:1000px;margin-top:8px}
.site h1{font-size:66px;letter-spacing:-.025em}
.lv{font-size:26px;color:#95A1AF;margin-top:14px}
.foot{display:flex;gap:14px;flex-wrap:wrap;position:relative}
.pill{font-size:21px;font-weight:600;padding:9px 20px;border-radius:999px;border:2px solid #2A323D;background:#161D26;color:#CFE3FA}
.pill.free{background:#FFC65C;border-color:#FFC65C;color:#2A1D05}
"""


def card(inner, cls=""):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body class='{cls}'>{inner}</body></html>"


FOOT = ('<div class="foot"><span class="pill free">Free</span><span class="pill">Practice questions with explanations</span>'
        '<span class="pill">Timed mock exams</span><span class="pill">Study plans</span></div>')
BRAND = '<div class="brand"><span class="mark">cb</span>cert-bank</div>'


def main():
    from playwright.sync_api import sync_playwright
    exams, vendors = exams_from_specs()
    vname = dict(vendors)
    specs = json.loads((ROOT / "data" / "exam-specs.json").read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    pages = {"site": card(BRAND + '<div><h1>Free practice questions for cloud, data and AI certifications</h1>'
                          f'<p class="lv">{" · ".join(html.escape(v) for _, v in vendors)}</p></div>' + FOOT, "site")}
    for code, name, vid in exams:
        lv = dict(LEVELS).get(specs.get(code, {}).get("level"), "")
        col = VENDOR_COLOR.get(vid, "#CFE3FA")
        pages[code.lower()] = card(
            BRAND + f'<div><div class="vendor" style="color:{col}">{html.escape(vname.get(vid, vid))}'
            f'{" · " + lv if lv else ""}</div><div class="code">{html.escape(code)}</div><h1>{html.escape(name)}</h1></div>' + FOOT)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1200, "height": 630})
        for name, doc in pages.items():
            pg.set_content(doc)
            pg.screenshot(path=str(OUT / f"{name}.jpg"), type="jpeg", quality=86)
        b.close()
    print(f"wrote {len(pages)} cards to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
