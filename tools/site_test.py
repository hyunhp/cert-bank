#!/usr/bin/env python3
"""Static site pages (tools/site/build.py): up to date with the data, crawlable without JavaScript, links resolve,
sitemap lists only indexable pages, tool screens carry noindex, pages fit a phone."""
import html.parser, json, os, pathlib, re, subprocess, sys, urllib.parse
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(__file__))
from testkit import serve, Checker

ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE_URL = "https://hyunhp.github.io/cert-bank/"
C = Checker()

r = subprocess.run([sys.executable, str(ROOT / "tools" / "site" / "build.py"), "--check"], capture_output=True, text=True)
C.check("generated pages are up to date (run python3 tools/site/build.py)", r.returncode == 0, r.stdout + r.stderr)

# structured data: every JSON-LD block parses; hubs and guides carry a breadcrumb trail, guides an Article, home a WebSite
_ld_pages = [ROOT / "index.html"] + sorted((ROOT / "exams").glob("*/index.html")) + sorted((ROOT / "guides").glob("*/index.html")) \
    + sorted((ROOT / "ko" / "guides").glob("*/index.html"))
_bad = []
for _f in _ld_pages:
    _types = []
    for _blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', _f.read_text(encoding="utf-8"), re.S):
        try: _types.append(json.loads(_blk)["@type"])
        except Exception as _e: _bad.append(f"{_f.relative_to(ROOT)}: {_e}")
    _rel = str(_f.relative_to(ROOT))
    _need = {"WebSite"} if _rel == "index.html" else ({"BreadcrumbList"} if _rel.startswith("exams/") and _rel != "exams/index.html"
             else {"BreadcrumbList", "Article"} if "guides/" in _rel and _rel.count("/") >= 2 + _rel.startswith("ko/") else set())
    if not _need <= set(_types): _bad.append(f"{_rel}: has {_types}, needs {sorted(_need)}")
C.check("structured data (JSON-LD) parses and is where it belongs", not _bad, _bad[:5])

# share cards (tools/site/make_og.py): one per exam hub plus the site card
C.check("share card for the site exists", (ROOT / "assets" / "og" / "site.jpg").exists())
for _c in json.load(open(ROOT / "data" / "exam-specs.json")):
    if not _c.startswith("_"):
        C.check(f"share card for {_c} exists (run python3 tools/site/make_og.py)", (ROOT / "assets" / "og" / f"{_c.lower()}.jpg").exists())
for _p in ("index.html", "study.html", "support.html"):
    C.check(f"{_p} has og:image", 'property="og:image"' in (ROOT / _p).read_text(encoding="utf-8"))

# exams/: an exam whose lastDay has passed sits in the Archive table, not under its vendor (same rule as isRetired)
import datetime as _dt, re as _re
_specs = json.load(open(ROOT / "data" / "exam-specs.json"))
_page = (ROOT / "exams" / "index.html").read_text(encoding="utf-8")
_arch = _page.split('id="archive"')[1] if 'id="archive"' in _page else ""
for _c, _s in _specs.items():
    if isinstance(_s, dict) and _s.get("lastDay"):
        _gone = _s["lastDay"] < _dt.date.today().isoformat()
        C.check(f"exams/: {_c} {'in' if _gone else 'not in'} the Archive table", (f'>{_c}</a>' in _arch) == _gone)


class Links(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(); self.links, self.scripts, self.meta, self.canon, self.h1 = [], 0, {}, None, 0
    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "a" and a.get("href"): self.links.append(a["href"])
        if tag == "link" and a.get("rel") == "stylesheet": self.links.append(a["href"])
        if tag == "link" and a.get("rel") == "canonical": self.canon = a["href"]
        if tag == "script" and a.get("type") != "application/ld+json": self.scripts += 1
        if tag == "meta" and a.get("name"): self.meta[a["name"]] = a.get("content", "")
        if tag == "h1": self.h1 += 1


sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
urls = re.findall(r"<loc>([^<]+)</loc>", sm)
C.check("sitemap has home, exam list, every hub, about, contact and privacy", len(urls) >= 49 and len(urls) == len(set(urls)), len(urls))
pages = []
for u in urls:
    rel = u[len(BASE_URL):] if u.startswith(BASE_URL) else None
    f = ROOT / (rel + "index.html" if rel == "" or rel.endswith("/") else rel) if rel is not None else None
    if not f or not f.exists():
        C.check(f"sitemap url has a file: {u}", False); continue
    pages.append((rel, f))
C.check("every sitemap url is under the site and has a file", len(pages) == len(urls))

bad_links, no_canon, scripted, noindexed, desc = [], [], [], [], []
for rel, f in pages:
    p = Links(); p.feed(f.read_text(encoding="utf-8"))
    if p.canon != BASE_URL + rel: no_canon.append(rel)
    if p.scripts and rel: scripted.append(rel)   # the home page is the question bank (JS), its intro is static
    if "noindex" in p.meta.get("robots", ""): noindexed.append(rel)
    if not (50 <= len(p.meta.get("description", "")) <= 300) or p.h1 != 1: desc.append(rel)
    for h in p.links:
        if re.match(r"^(https?:|mailto:)", h): continue
        target = urllib.parse.urlsplit(urllib.parse.urljoin("/x/" + rel, h)).path   # resolve relative to the page
        target = (ROOT / target.lstrip("/")[2:]) if target.startswith("/x/") else None
        if target is None: bad_links.append((rel, h)); continue
        if target.is_dir() or str(target).endswith("/"): target = target / "index.html"
        if not target.exists(): bad_links.append((rel, h))
C.check("each page's canonical is its own sitemap url", not no_canon, no_canon[:5])
C.check("generated pages need no JavaScript (no <script>)", not scripted, scripted[:5])
C.check("indexable pages carry no noindex", not noindexed, noindexed)
C.check("each page has one h1 and a description of 50-300 chars", not desc, desc[:5])
C.check("every local link and stylesheet resolves", not bad_links, bad_links[:8])
C.check("study screens are noindex", 'name="robots" content="noindex"' in (ROOT / "study.html").read_text(encoding="utf-8"))
C.check("tool pages are not in the sitemap", not any(u.endswith(("study.html", "support.html")) for u in urls))
C.check("home page is in the sitemap", BASE_URL in urls)
con = (ROOT / "contact.html").read_text(encoding="utf-8")
C.check("contact page gives the e-mail address", 'href="mailto:koreanxpodcast@gmail.com"' in con)

hub = (ROOT / "exams" / "saa-c03" / "index.html").read_text(encoding="utf-8")
C.check("hub has weights, briefs, study order and tool links",
        all(s in hub for s in ("30%", "What to watch for", "A study order that works", "#mock=SAA-C03", "study.html#exam=SAA-C03")))
ret = (ROOT / "exams" / "sap-c02" / "index.html").read_text(encoding="utf-8")
C.check("retiring exam names its last day and its replacement", "2026-11-16" in ret and 'href="../sap-c03/"' in ret)
guide_urls = [u for u in urls if "/guides/guide-" in u]
C.check("published guides are in the sitemap in both languages", len(guide_urls) >= 2 and len(guide_urls) % 2 == 0, len(guide_urls))
leftover = [str(f) for f in list((ROOT / "guides").rglob("*.html")) + list((ROOT / "ko").rglob("*.html")) if "blogspot.com" in f.read_text(encoding="utf-8")]
C.check("guides keep no link to the old blog", not leftover, leftover)
blogword = [str(f.relative_to(ROOT)) for f in list((ROOT / "guides").rglob("*.html")) + list((ROOT / "ko").rglob("*.html"))
            if re.search(r"this blog|이 블로그", f.read_text(encoding="utf-8"))]
C.check('published guides never say "this blog" (edit the source copy)', not blogword, blogword)
g_en = (ROOT / "guides" / "guide-saa-c03-study-plan" / "index.html").read_text(encoding="utf-8")
g_ko = (ROOT / "ko" / "guides" / "guide-saa-c03-study-plan" / "index.html").read_text(encoding="utf-8")
C.check("guide pairs carry hreflang en/ko and lang", all('hreflang="ko"' in x and 'hreflang="en"' in x for x in (g_en, g_ko)) and '<html lang="ko">' in g_ko)
C.check("guide practice section points into the bank", '#exam=SAA-C03&amp;d=D1' in g_en and '#mock=SAA-C03' in g_ko)
sys.path.insert(0, str(ROOT / "tools" / "site"))
import json  # noqa: E402
from guides import Guides  # noqa: E402
specs = {k: v for k, v in json.loads((ROOT / "data" / "exam-specs.json").read_text(encoding="utf-8")).items() if isinstance(v, dict)}
src = ROOT / "content" / "guides"
en = sorted(f.stem for f in (src / "en").glob("*.html")); ko = sorted(f.stem for f in (src / "ko").glob("*.html"))
order = [l.strip() for l in (src / "ORDER.txt").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
C.check("every guide source has both languages and is in ORDER.txt", en == ko and set(order) == set(en), set(en) ^ set(ko) ^ set(order))
allg = Guides(str(ROOT), specs, lambda c: 1, lambda c: 1,
              lambda p: "\n".join(en) if p.endswith("PUBLISHED.txt") else (ROOT / p).read_text(encoding="utf-8"))
errs = []
for it in allg.items:
    for lang in it["lang"]:
        try:
            allg.render_body(it, lang, "../../")
        except Exception as e:
            errs.append(f"{it['slug']} {lang}: {e}")
    if not it["exams"]:
        errs.append(f"{it['slug']}: no exam in Tags")
C.check("every guide source (published or not) renders: exam tags, no blog link left", not errs, errs[:5])
C.check("hub lists its guides", 'href="../../guides/guide-saa-c03-study-plan/"' in hub)
C.check("index.html footer links the exam pages", 'href="exams/"' in (ROOT / "index.html").read_text(encoding="utf-8"))

srv, BASE = serve(str(ROOT))
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for scheme in ("light", "dark"):
        c = b.new_context(java_script_enabled=False, viewport={"width": 375, "height": 800}, color_scheme=scheme)
        q = c.new_page()
        for path in ("exams/", "exams/saa-c03/", "exams/pltr-aware/", "about.html", "contact.html", "privacy.html",
                     "guides/", "guides/guide-saa-c03-study-plan/", "ko/guides/guide-clf-c02-study-plan/"):
            q.goto(BASE + path)
            w = q.evaluate("document.documentElement.scrollWidth")
            C.check(f"[{scheme}] {path}: readable without JS, no horizontal scroll on a phone", w <= 375 and q.inner_text("h1"), w)
        q.goto(BASE)
        C.check(f"[{scheme}] home: static intro links the exam pages without JS", q.locator('header.top .intro a[href="exams/#aws"]').is_visible())
        q.goto(BASE + "privacy.html")
        bg = q.evaluate("getComputedStyle(document.body).backgroundColor")
        C.check(f"[{scheme}] page background follows the color scheme", (bg == "rgb(16, 21, 28)") == (scheme == "dark"), bg)
        c.close()
    # one site chrome on every page: same sticky header (stays at the top while scrolling) and footer
    pages = ["", "study.html", "support.html", "exams/", "exams/saa-c03/", "guides/", "guides/guide-saa-c03-study-plan/", "about.html"]
    for path in pages:
        f = ROOT / (path + "index.html" if path == "" or path.endswith("/") else path)
        t = f.read_text(encoding="utf-8")
        C.check(f"{path or 'index'}: shared header, footer and chrome.css", 'class="gh' in t and 'class="gf' in t and "assets/chrome.css" in t)
        C.check(f"{path or 'index'}: skip link to #main, named logo link (WCAG 2.4.1, 4.1.2)",
                '<a class="skip" href="#main">' in t and 'id="main"' in t and 'class="gh-brand"' in t and 'aria-label="cert-bank home"' in t)
    for w in (1280, 390):
        c = b.new_context(viewport={"width": w, "height": 800}); q = c.new_page()
        q.route("**/fonts.googleapis.com/**", lambda r: r.abort())
        for path in pages:
            q.goto(BASE + path); q.wait_for_selector(".gh")
            q.mouse.wheel(0, 1500); q.wait_for_timeout(300)
            top = q.evaluate("document.querySelector('.gh').getBoundingClientRect().top")
            C.check(f"[{w}px] {path or 'index'}: header stays at the top after scrolling", abs(top) < 1, top)
            C.check(f"[{w}px] {path or 'index'}: header nav fits (no clipped links)",
                    q.evaluate("(() => { const n = document.querySelector('.gh nav'); return n.scrollWidth <= n.clientWidth + 1; })()"))
        c.close()
    b.close()
sys.exit(C.exit())
