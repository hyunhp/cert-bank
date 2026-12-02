"""Support page and its entry points (Playwright, local server).

- support.html: KakaoPay opens as a link only on phones/tablets; computers (also touchscreen laptops) get a
  non-link card with a QR code, because KakaoPay links give a 404 in desktop browsers. Ko-fi is a plain link.
- English by default, even in Korean browsers; ?lang=ko or the toggle (remembered) switches to Korean.
  Methods with a link come first (Korean: KakaoPay before Ko-fi; English: Ko-fi before KakaoPay).
- The header link, the bottom card and the mock exam results point to support.html.
    python3 tools/tests/support_test.py
"""
import datetime, os, pathlib, re, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from testkit import serve, Checker

ROOT = str(pathlib.Path(__file__).resolve().parents[2])
srv, BASE = serve(ROOT)
C = Checker(); check = C.check

WIN = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
IPHONE = ("Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) "
          "Version/18.0 Mobile/15E148 Safari/604.1")
errs = []
KAKAO = "[data-method=kakaopay]"

with sync_playwright() as p:
    b = p.chromium.launch()
    def page(locale="ko-KR", **kw):
        pg = b.new_context(locale=locale, **kw).new_page()
        pg.on("pageerror", lambda e: errs.append(str(e)))
        return pg

    for name, kw in [("desktop", dict(user_agent=WIN)), ("touch laptop", dict(user_agent=WIN, has_touch=True))]:
        pg = page(viewport={"width": 1000, "height": 800}, **kw)
        pg.goto(BASE + "support.html"); pg.wait_for_selector(KAKAO + " .qr")
        check(f"{name}: KakaoPay card is not a link", pg.eval_on_selector(KAKAO, "e => e.tagName") == "DIV")
        pg.wait_for_function(f"document.querySelector('{KAKAO} .qr').complete", timeout=5000)
        check(f"{name}: QR image loads", pg.eval_on_selector(KAKAO + " .qr", "e => e.naturalWidth > 0"))
        check(f"{name}: scan hint", "QR" in pg.inner_text(KAKAO + " .go"))

    pg = page(viewport={"width": 390, "height": 844}, user_agent=IPHONE, has_touch=True, is_mobile=True)
    pg.goto(BASE + "support.html"); pg.wait_for_selector(KAKAO)
    check("phone: KakaoPay card links to the app", (pg.eval_on_selector(KAKAO, "e => e.getAttribute('href')") or "")
          .startswith("https://qr.kakaopay.com/"))
    check("phone: QR still shown", pg.locator(KAKAO + " .qr").count() == 1)
    check("phone: no horizontal scroll", not pg.evaluate("document.documentElement.scrollWidth > innerWidth"))

    check("Korean browser still defaults to English", pg.inner_text("h1") == "Support cert-bank", pg.inner_text("h1"))
    pg.goto(BASE + "support.html?lang=ko"); pg.wait_for_selector(".method")
    order = pg.eval_on_selector_all(".method", "els => els.map(e => e.dataset.method)")
    check("?lang=ko: KakaoPay first", order[:1] == ["kakaopay"], order)
    check("?lang=ko: Korean title", "후원" in pg.title())
    check("Ko-fi card links to the Ko-fi page", pg.eval_on_selector("[data-method=kofi]", "e => e.getAttribute('href')")
          == "https://ko-fi.com/hyunhopark")

    pg = page(locale="en-US", viewport={"width": 1000, "height": 800}, user_agent=WIN)
    pg.goto(BASE + "support.html"); pg.wait_for_selector(".method")
    order = pg.eval_on_selector_all(".method", "els => els.map(e => e.dataset.method)")
    kofi_live = pg.eval_on_selector("[data-method=kofi]", "e => !e.classList.contains('soon')")
    expect = ["kofi", "kakaopay"] if kofi_live else ["kakaopay", "kofi"]
    check("English: working method first", order == expect, order)
    pg.click(".lang[data-lang=ko]")
    check("language toggle switches to Korean", "후원" in pg.inner_text("h1"))
    pg.reload(); pg.wait_for_selector(".method")
    check("toggle choice is remembered", "후원" in pg.inner_text("h1"))

    pg.goto(BASE + "#exam=SAA-C03"); pg.wait_for_selector(".qcard")
    check("header support link", pg.get_attribute(".supportlink", "href") == "support.html"
          and " ".join(pg.inner_text(".supportlink").split()) == "☕ Support this site", pg.inner_text("header.top"))
    check("exam bar support button", pg.get_attribute("#examBarSupport", "href") == "support.html")
    check("bottom support card", pg.get_attribute(".supportcard a", "href") == "support.html"
          and pg.inner_text(".supportcard a").strip() == "☕ Support this site")
    pg.click("#mockBtn"); pg.wait_for_selector(".mk h2"); pg.click('[data-mode="short"]')
    pg.click('[data-act="start"]'); pg.wait_for_selector(".mkbar")
    pg.click('[data-act="grid"]'); pg.click('[data-act="ask"]')
    pg.click('[data-act="submit"]'); pg.wait_for_selector("#mockRoot .score")
    check("mock results support line", pg.get_attribute(".mk .support a", "href") == "support.html")
    pg.goto(BASE + "study.html"); pg.wait_for_selector(".supportlink")
    check("study header support link", pg.get_attribute(".supportlink", "href") == "support.html")

    # Header pills share one size on every page (and the support page's language toggle matches them).
    # (site navigation lives in the shared header; pills are page actions only: index 3, study 1, support = language toggle)
    for url, n in [("", 2), ("study.html", 1), ("support.html", 1)]:
        pg.goto(BASE + url); pg.wait_for_selector(".toplinks .pill:not([hidden]), .langseg")
        hs = pg.eval_on_selector_all(".toplinks .pill:not([hidden]), .langseg", "els => els.map(e => Math.round(e.getBoundingClientRect().height))")
        check(f"{url or 'index'}: header pills same height", len(hs) >= n and len(set(hs)) == 1, hs)
    # Blog link in the footnote: hidden before BLOG_FROM (or always while BLOG_FROM is ""), external and marked afterwards.
    blog_from = re.search(r'const BLOG_FROM = "([^"]*)";', open(os.path.join(ROOT, "index.html")).read()).group(1)
    def clock(day):
        return ("(() => { const D = Date, t = new D('%sT12:00:00Z').getTime(); "
                "Date = class extends D { constructor(...a) { if (a.length) super(...a); else super(t); } static now() { return t; } }; })()" % day)
    days = (("2026-11-20", False), ("2027-01-01", False)) if not blog_from else \
        ((str(datetime.date.fromisoformat(blog_from) - datetime.timedelta(days=1)), False), (blog_from, True), ("2099-01-01", True))
    for day, shown in days:
        c = b.new_context(); c.add_init_script(clock(day)); q = c.new_page()
        q.route("**/fonts.googleapis.com/**", lambda r: r.abort())
        q.goto(BASE); q.wait_for_selector(".gf")
        check(f"blog link on {day}: {'shown' if shown else 'hidden'}", q.is_visible("#blogLink") == shown)
        if shown:
            check("blog link is the hub page, opens in a new tab, is marked external", q.get_attribute("#blogLink a", "href") == "https://bigdatabreakthroughs.blogspot.com/p/exams.html"
                  and q.get_attribute("#blogLink a", "target") == "_blank" and "noopener" in q.get_attribute("#blogLink a", "rel") and "external site" in q.inner_text("#blogLink"))
        c.close()
    check("no page errors", not errs, errs)
    b.close()
sys.exit(C.exit())
