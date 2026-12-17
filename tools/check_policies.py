"""Static checks for the policy pages. Run from the repo root:

    python3 tools/check_policies.py

Checks: tag balance, no external resources/JS, anchors and links resolve
(relative `path/#anchor` and root-absolute `/app-policies/...`), rel=noopener
on external links, EN/KO section counts match, common page header (top/bottom
list link, sticky EN/KO nav, EN and KO date lines that agree), index badges
match DRAFTS, every app in APPS has a card with policy + delete links and a
404 button (drafts marked "Draft · 초안"), every `<slug>/privacy/` folder on
disk is registered in APPS, draft markers (noindex + DRAFT banner), 404 page
rules, no "(추정)" left, secret scan, and lists remaining placeholders.
Support pages (SUPPORTS, #339): same common checks + header/footer/nav,
section#en/#ko, a mailto link, a working ../privacy/ link, no noindex and no
"<대표 확정" / "[대표 확인 필요: …]" left; every `<slug>/support/` folder on
disk must be registered in SUPPORTS.
Terms pages (TERMS, #452): same common header/footer/nav and EN/KO date lines
as policy pages, section#en/#ko with equal h2 counts, a working ../privacy/
link in both sections, a mailto link, no noindex; every `<slug>/terms/` folder
on disk must be registered in TERMS, the app's index card must link it, and
the app's terms URL constant must use the same slug.
App policy URL constants (#410): each app's in-app policy URL (sibling app
checkout, see APP_URL_SOURCES) must use the same slug as its folder here.
In-effect app mismatch fails; draft mismatch warns, and fails with --strict:

    python3 tools/check_policies.py --strict   # before switching a draft live

Adding a new app: register it in APPS (and DRAFTS while not in effect). Any
missing card, link or 404 button then makes this check fail (#264).
"""
import os
import re
import sys
from html.parser import HTMLParser

VOID = {"meta", "br", "link", "img", "hr", "input"}
SITE_ROOT = "/app-policies/"  # GitHub Pages project path (repo name)
# Policy pages: one folder per app. Order = order on the index page.
APPS = {
    "plain-focus": "Plain Focus",
    "plain-interval": "Plain Interval",
    "plain-cards": "Plain Cards",
    "strike-log": "Strike Log",
    "bounce-tower": "Bounce Tower",
    "calm-pour-sort": "Calm Pour Sort",
    "today-budget": "Today Budget",
}
# Play Console "data deletion" anchor per app (EN; KO adds "-ko").
DELETE_ANCHOR = {"strike-log": "delete-account"}
POLICIES = [f"{slug}/privacy/index.html" for slug in APPS]
# Store "support URL" pages (#339). Not linked from index/404 cards.
SUPPORTS = ["plain-focus/support/index.html", "plain-interval/support/index.html"]
# Terms of use pages (#452). Linked from the app's index card (not from 404).
TERMS = [
    "strike-log/terms/index.html",
    "bounce-tower/terms/index.html",
    "today-budget/terms/index.html",
]  # #454: Strike Log, Bounce Tower
FILES = ["index.html", "404.html"] + POLICIES + SUPPORTS + TERMS
PLACEHOLDER = re.compile(r"\[대표 확인 필요: [^\]]+\]")
# Pages that are published but not yet in effect: must carry noindex + DRAFT
# banner. They ARE linked from the index and 404 pages, marked "Draft · 초안" (#264).
DRAFTS: list[str] = []  # 대표 결정 2026-12-16: 게시 = 시행, 초안 게시 없음
BADGE = {
    "live": ("badge-live", "In effect · 시행 중"),
    "draft": ("badge-soon", "Draft · 초안"),
}
DRAFT_LABEL = "(Draft · 초안)"  # suffix on 404 buttons that point to a draft
# Sensitive / internal strings that must never reach the public repo.
# Some literals are split so this file does not match itself.
SECRET_PATTERNS = {
    "company mail/domain": re.compile("imsmobil" + "ity", re.I),
    "local user path": re.compile("/Us" + r"ers/|C:\\\\Users\\\\|/home/[a-z]"),
    "private key": re.compile("-----BEGIN [A-Z ]*PRIVATE" + " KEY-----"),
    "Google API key": re.compile(r"AIza[0-9A-Za-z_\-]{35}"),
    "GitHub token": re.compile(r"gh[pousr]_[0-9A-Za-z]{30,}"),
    "AWS key": re.compile(r"AKIA[0-9A-Z]{16}"),
    "Slack/Discord webhook": re.compile(r"hooks\.slack\.com/services|discord(?:app)?\.com/api/webhooks"),
    "JWT": re.compile(r"eyJ[0-9A-Za-z_\-]{10,}\.eyJ[0-9A-Za-z_\-]{10,}\."),
    "AdMob real unit id": re.compile(r"ca-app-pub-(?!3940256099942544)\d{16}"),
    "password assignment": re.compile(r"(?i)(password|passwd|secret|token)\s*[:=]\s*['\"][^'\"]{6,}"),
    "private IP": re.compile(r"\b(?:10|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}"),
}
# App-side policy URL constants (#410). Read from the sibling app checkouts
# (`../<app folder>/...`) when they exist; skipped when the app is not on disk
# (e.g. CI with only this repo). The slug in the app constant must match the
# folder here, or the in-app "Privacy policy" link lands on a 404.
# Mismatch: FAILED for in-effect apps, WARN for drafts (FAILED with --strict,
# which is run before switching a draft to in effect).
APP_URL_SOURCES = {
    "plain-focus": "pomodoro_focus_timer/lib/app_scope.dart",
    "plain-interval": "hiit_interval_timer/lib/app_scope.dart",
    "plain-cards": "plain_cards/lib/app_scope.dart",
    "strike-log": "strike_log_app/lib/core/constants/legal_urls.dart",
    "bounce-tower": "bounce_tower/lib/main.dart",  # #454 policyUrls (in-app privacy/terms)
    "calm-pour-sort": "calm_pour_sort/lib/app_scope.dart",
    "today-budget": "daily_budget_tracker/lib/app_scope.dart",
}
APP_URL = re.compile(r"dev-hojung\.github\.io/app-policies/([A-Za-z0-9_\-]+)/privacy")
APP_TERMS_URL = re.compile(r"dev-hojung\.github\.io/app-policies/([A-Za-z0-9_\-]+)/terms")
SKIP_DIRS = {".git", ".omc", "__pycache__"}
FORBIDDEN_FILES = re.compile(r"(\.env|\.jks|\.keystore|key\.properties|google-services\.json|GoogleService-Info\.plist)$")
NOINDEX = '<meta name="robots" content="noindex">'


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.errors, self.ids, self.hrefs = [], [], [], []
        self.h2 = {"en": 0, "ko": 0}
        self.lang = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and "href" in a:
            self.hrefs.append((a["href"], a.get("rel")))
        if tag == "section":
            self.lang = a.get("lang")
        if tag == "h2" and self.lang in self.h2 and "langhead" not in (a.get("class") or ""):
            self.h2[self.lang] += 1
        if tag in ("script", "link", "img", "iframe"):
            self.errors.append(f"forbidden <{tag}>")
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f"mismatched </{tag}> near {self.stack[-3:]}")
        else:
            self.stack.pop()
        if tag == "section":
            self.lang = None


_ids_cache = {}


def ids_of(path):
    if path not in _ids_cache:
        p = Page()
        p.feed(open(path, encoding="utf-8").read())
        _ids_cache[path] = set(p.ids)
    return _ids_cache[path]


def resolve(page, href):
    """Map an internal href to (repo-relative file, fragment) or (None, reason).

    Relative hrefs resolve against the page's folder; `/app-policies/...`
    resolves against the repo root; any other `/...` href is an error.
    """
    path, _, frag = href.partition("#")
    if path.startswith(SITE_ROOT):
        rel = path[len(SITE_ROOT):]
    elif path.startswith("/"):
        return None, f"absolute link outside {SITE_ROOT}: {href}"
    else:
        rel = os.path.join(os.path.dirname(page), path)
    rel = os.path.normpath(rel) if rel else "."
    if not rel.endswith(".html"):
        rel = os.path.normpath(os.path.join(rel, "index.html"))
    if rel.startswith(".."):
        return None, f"link leaves the site: {href}"
    return rel, frag


def check(path):
    src = open(path, encoding="utf-8").read()
    p = Page()
    p.feed(src)
    errs = list(p.errors)
    if p.stack:
        errs.append(f"unclosed {p.stack}")
    dup = {i for i in p.ids if p.ids.count(i) > 1}
    if dup:
        errs.append(f"duplicate ids {dup}")
    if re.search(r"@import|url\(|\ssrc=", src):
        errs.append("external resource reference")
    if "(추정)" in src:
        errs.append("'(추정)' left in page")
    for href, rel in p.hrefs:
        if href.startswith("http"):
            if rel != "noopener":
                errs.append(f"missing rel=noopener: {href}")
        elif href.startswith("mailto:"):
            if not re.fullmatch(r"mailto:[^@\s]+@[^@\s]+\.[a-z]{2,}", href):
                errs.append(f"bad mailto {href}")
        elif href.startswith("#"):
            if href[1:] not in p.ids:
                errs.append(f"broken anchor {href}")
        else:
            if path == "404.html" and not href.startswith(SITE_ROOT):
                # 404.html is served at any depth: only root-absolute links work.
                errs.append(f"404.html must use {SITE_ROOT} absolute links: {href}")
                continue
            target, frag = resolve(path, href)
            if target is None:
                errs.append(frag)
            elif not os.path.exists(target):
                errs.append(f"broken link {href}")
            elif frag and frag not in ids_of(target):
                errs.append(f"broken anchor in link {href}")
    for need in ("<!DOCTYPE html>", 'charset="utf-8"', 'name="viewport"', '<html lang="en">', "<title>"):
        if need not in src:
            errs.append(f"missing {need}")
    if path in POLICIES:
        if p.h2["en"] != p.h2["ko"]:
            errs.append(f"EN/KO section count differs {p.h2}")
        errs += check_header(path, src)
    if path in SUPPORTS:
        if p.h2["en"] != p.h2["ko"]:
            errs.append(f"EN/KO section count differs {p.h2}")
        errs += check_support(path, src, p)
    if path in TERMS:
        if p.h2["en"] != p.h2["ko"]:
            errs.append(f"EN/KO section count differs {p.h2}")
        errs += check_terms(path, src, p)
    if path == "404.html" and NOINDEX not in src:
        errs.append("404.html: missing noindex")
    return p, errs, PLACEHOLDER.findall(src)


KO_DATE = re.compile(r"(\d{4})년 (\d{1,2})월 (\d{1,2})일")


def norm_date(value):
    """'2026-11-22' and '2026년 11월 22일' -> '2026-11-22'; placeholders -> themselves."""
    value = value.strip()
    m = KO_DATE.fullmatch(value)
    if m:
        return f"{int(m[1]):04d}-{int(m[2]):02d}-{int(m[3]):02d}"
    return value


def check_header(path, src):
    """Common page header/footer every policy page must have (spec AC-7~10)."""
    errs = []
    h1 = src.find("<h1")
    en_start = src.find('<section id="en"')
    ko_start = src.find('<section id="ko"')
    if min(h1, en_start, ko_start) < 0:
        return ["missing <h1>, section#en or section#ko"]
    if '<p class="crumb"><a href="../../">' not in src[:h1]:
        errs.append("missing top '← All policies' link above <h1>")
    if not re.search(r'<footer><a href="\.\./\.\./">', src[ko_start:]):
        errs.append("missing bottom '← All policies' link in footer")
    nav = re.search(r'<nav class="lang"[^>]*>(.*?)</nav>', src[:en_start], re.S)
    if not nav or 'href="#en"' not in nav[1] or 'href="#ko"' not in nav[1]:
        errs.append("missing nav.lang with #en and #ko before section#en")
    if "position:sticky" not in src.replace(" ", ""):
        errs.append("nav.lang is not sticky")
    if "scroll-margin-top" not in src:
        errs.append("missing scroll-margin-top for anchors")
    en = re.search(r'<p class="meta">Effective date: (.+?) · Last updated: (.+?)</p>', src[h1:en_start])
    if not en:
        errs.append("missing EN date line (Effective date / Last updated)")
    ko = re.search(
        r'<h2 class="langhead">한국어</h2>\s*<p class="meta">시행일: (.+?) · 최종 수정일: (.+?)</p>', src[ko_start:]
    )
    if not ko:
        errs.append("missing KO date line (시행일 / 최종 수정일) right below the 한국어 heading")
    if en and ko:
        for label, e, k in (("effective", en[1], ko[1]), ("last updated", en[2], ko[2])):
            if norm_date(e) != norm_date(k):
                errs.append(f"EN/KO {label} date differs: {e!r} vs {k!r}")
    return errs


def check_support(path, src, p):
    """Support pages: common header/footer, contact mail, policy link (#339)."""
    errs = []
    h1 = src.find("<h1")
    en_start = src.find('<section id="en"')
    ko_start = src.find('<section id="ko"')
    if min(h1, en_start, ko_start) < 0:
        return ["missing <h1>, section#en or section#ko"]
    if '<p class="crumb"><a href="../../">' not in src[:h1]:
        errs.append("missing top '← All policies' link above <h1>")
    if not re.search(r'<footer><a href="\.\./\.\./">', src[ko_start:]):
        errs.append("missing bottom '← All policies' link in footer")
    nav = re.search(r'<nav class="lang"[^>]*>(.*?)</nav>', src[:en_start], re.S)
    if not nav or 'href="#en"' not in nav[1] or 'href="#ko"' not in nav[1]:
        errs.append("missing nav.lang with #en and #ko before section#en")
    hrefs = [h for h, _ in p.hrefs]
    if not any(h.startswith("mailto:") for h in hrefs):
        errs.append("missing mailto: contact link")
    for lang, part in (("en", src[en_start:ko_start]), ("ko", src[ko_start:])):
        if 'href="../privacy/"' not in part:
            errs.append(f"section#{lang}: missing ../privacy/ link")
    if NOINDEX in src:
        errs.append("support page must not be noindex")
    if "<대표 확정" in src or "&lt;대표 확정" in src:
        errs.append("'<대표 확정 …>' placeholder left")
    return errs


def terms_slugs():
    """App slugs that have a terms page."""
    return [f.split("/")[0] for f in TERMS]


def check_terms(path, src, p):
    """Terms pages (#452): policy-page header + date lines, policy link, contact."""
    errs = check_header(path, src)
    en_start = src.find('<section id="en"')
    ko_start = src.find('<section id="ko"')
    if min(en_start, ko_start) < 0:
        return errs
    hrefs = [h for h, _ in p.hrefs]
    if not any(h.startswith("mailto:") for h in hrefs):
        errs.append("missing mailto: contact link")
    for lang, part in (("en", src[en_start:ko_start]), ("ko", src[ko_start:])):
        if 'href="../privacy/"' not in part:
            errs.append(f"section#{lang}: missing ../privacy/ link")
    if NOINDEX in src:
        errs.append("terms page must not be noindex")
    if "DRAFT" in src:
        errs.append("terms page must not carry a DRAFT banner (게시 = 시행)")
    if "<대표 확정" in src or "&lt;대표 확정" in src:
        errs.append("'<대표 확정 …>' placeholder left")
    return errs


def scan_secrets():
    """Scan every file that would be published (everything except SKIP_DIRS)."""
    errs, scanned = [], 0
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            path = os.path.join(root, name)
            if FORBIDDEN_FILES.search(name):
                errs.append(f"forbidden file {path}")
                continue
            try:
                text = open(path, encoding="utf-8").read()
            except UnicodeDecodeError:
                errs.append(f"binary file {path}")
                continue
            scanned += 1
            for label, pat in SECRET_PATTERNS.items():
                m = pat.search(text)
                if m:
                    errs.append(f"{label} in {path}: {m.group(0)[:40]!r}")
    return scanned, errs


def check_drafts():
    """Draft pages keep noindex + DRAFT banner; in-effect pages are indexable."""
    errs = []
    for f in DRAFTS:
        if f not in POLICIES:
            errs.append(f"DRAFTS entry {f} is not an APPS policy page (typo?)")
            continue
        src = open(f, encoding="utf-8").read()
        if NOINDEX not in src:
            errs.append(f"{f}: missing noindex")
        if "DRAFT — not yet in effect" not in src:
            errs.append(f"{f}: missing DRAFT banner")
    for f in POLICIES:
        if f not in DRAFTS and NOINDEX in open(f, encoding="utf-8").read():
            errs.append(f"{f}: in-effect page must not be noindex")
    return errs


def check_registry():
    """Every `<slug>/privacy/` and `<slug>/support/` page on disk is registered."""
    errs = []
    for name in sorted(os.listdir(".")):
        if name in SKIP_DIRS or not os.path.isdir(name):
            continue
        if os.path.isfile(os.path.join(name, "privacy", "index.html")) and name not in APPS:
            errs.append(f"unregistered policy folder {name}/ (add to APPS)")
        if os.path.isdir(os.path.join(name, "support")) and f"{name}/support/index.html" not in SUPPORTS:
            errs.append(f"unregistered support folder {name}/support/ (add to SUPPORTS)")
        if os.path.isdir(os.path.join(name, "terms")) and f"{name}/terms/index.html" not in TERMS:
            errs.append(f"unregistered terms folder {name}/terms/ (add to TERMS)")
    for f in TERMS:
        if f.split("/")[0] not in APPS:
            errs.append(f"TERMS entry {f} belongs to no APPS app (typo?)")
    return errs


def links_404():
    """{slug: [link text, ...]} for every policy link on 404.html."""
    src = open("404.html", encoding="utf-8").read()
    out = {}
    for href, text in re.findall(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', src, re.S):
        if not href.startswith(SITE_ROOT):
            continue
        target, _ = resolve("404.html", href)
        if not target:
            continue
        folder = os.path.dirname(target)
        if folder in ("", "."):
            continue
        out.setdefault(folder.split("/")[0], []).append(text)
    return out


def check_index():
    """Index cards + 404 buttons for every app in APPS (#259 AC-1~6, #264)."""
    errs = []
    src = open("index.html", encoding="utf-8").read()
    cards = re.findall(r'<li class="app-card" id="app-([a-z-]+)">(.*?)</li>', src, re.S)
    order = [slug for slug, _ in cards]
    if order != sorted(APPS, key=lambda s: (f"{s}/privacy/index.html" in DRAFTS, list(APPS).index(s))):
        errs.append(f"card order {order} (in effect first, then {list(APPS)} order)")
    for slug, body in cards:
        name = APPS.get(slug)
        if name is None:
            errs.append(f"unknown card app-{slug}")
            continue
        state = "draft" if f"{slug}/privacy/index.html" in DRAFTS else "live"
        cls, text = BADGE[state]
        if f"<h2>{name}</h2>" not in body:
            errs.append(f"app-{slug}: missing <h2>{name}</h2>")
        if not re.search(rf'class="badge {cls}">{re.escape(text)}<', body):
            errs.append(f"app-{slug}: badge must be '{text}' ({cls})")
        if not re.search(r'<p class="app-desc">[^<]+ · [^<]+</p>', body):
            errs.append(f"app-{slug}: missing EN · KO description")
        # Every card (in effect or draft) links its policy and its delete anchor.
        anchor = DELETE_ANCHOR.get(slug, "delete-data")
        for need in (f'href="{slug}/privacy/"', f'href="{slug}/privacy/#{anchor}"'):
            if need not in body:
                errs.append(f"app-{slug}: card missing {need}")
        has_terms = slug in terms_slugs()
        if has_terms and f'href="{slug}/terms/"' not in body:
            errs.append(f'app-{slug}: card missing href="{slug}/terms/" (app has a terms page)')
        allowed = (f"{slug}/privacy/",) + ((f"{slug}/terms/",) if has_terms else ())
        for href in re.findall(r'href="([^"]*)"', body):
            if not href.startswith(allowed):
                errs.append(f"app-{slug}: card links another page {href!r} (must start with {' or '.join(allowed)})")
    missing = set(APPS) - set(order)
    if missing:
        errs.append(f"missing cards {sorted(missing)}")
    desc = re.search(r'<meta name="description" content="([^"]*)">', src)
    for name in APPS.values():
        if not desc or name not in desc[1]:
            errs.append(f"meta description missing {name}")
    in404 = links_404()
    if set(in404) != set(APPS):
        errs.append(f"404.html policy links {sorted(in404)} != APPS {sorted(APPS)}")
    for slug, texts in in404.items():
        draft = f"{slug}/privacy/index.html" in DRAFTS
        for text in texts:
            if draft and DRAFT_LABEL not in text:
                errs.append(f"404.html: draft {slug} button must end with {DRAFT_LABEL!r}")
            if not draft and DRAFT_LABEL in text:
                errs.append(f"404.html: in-effect {slug} button must not say {DRAFT_LABEL!r}")
    return errs


def check_app_urls(strict=False):
    """Compare each app's policy URL constant with the folder slug here.

    Returns (lines, errors, warnings). Apps not checked out next to this repo
    are reported as "skipped" and never fail.
    """
    base = os.path.dirname(os.path.abspath(os.getcwd()))
    lines, errs, warns = [], [], []
    for slug, rel in APP_URL_SOURCES.items():
        path = os.path.join(base, rel)
        if not os.path.exists(path):
            lines.append(f"{slug}: skipped (app source not on disk)")
            continue
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        found = sorted(set(APP_URL.findall(text)))
        if slug in terms_slugs():
            # #452: the in-app "Terms of use" link must hit the same folder.
            tfound = sorted(set(APP_TERMS_URL.findall(text)))
            if not tfound:
                errs.append(f"{slug}: no terms URL constant in {rel} but {slug}/terms/ exists")
                lines.append(f"{slug}: terms MISSING")
            elif any(t != slug for t in tfound):
                errs.append(f"{slug}: app terms constant in {rel} points to app-policies/"
                            f"{[t for t in tfound if t != slug][0]}/terms but the page is {slug}/terms/")
                lines.append(f"{slug}: terms MISMATCH")
            else:
                lines.append(f"{slug}: terms OK")
        if not found:
            lines.append(f"{slug}: skipped (no policy URL constant in {rel})")
            continue
        bad = [s for s in found if s != slug]
        if not bad:
            lines.append(f"{slug}: OK")
            continue
        msg = (f"{slug}: app constant in {rel} points to app-policies/{bad[0]}/privacy"
               f" but the page is {slug}/privacy/ (in-app link would 404)")
        is_draft = f"{slug}/privacy/index.html" in DRAFTS
        if is_draft and not strict:
            warns.append(msg)
            lines.append(f"{slug}: WARN (draft)")
        else:
            errs.append(msg)
            lines.append(f"{slug}: MISMATCH")
    return lines, errs, warns


def main():
    strict = "--strict" in sys.argv[1:]
    ok = True
    all_ph = {}
    rerrs = check_registry()
    if rerrs:
        print("; ".join(rerrs) + "\n\nFAILED")
        sys.exit(1)
    missing = [f for f in FILES if not os.path.exists(f)]
    if missing:
        print(f"MISSING files: {missing}\n\nFAILED")
        sys.exit(1)
    for f in FILES:
        p, errs, ph = check(f)
        if f not in DRAFTS and ph:
            errs.append(f"{len(ph)} placeholder(s) left in a published page")
        for x in ph:
            all_ph[x] = all_ph.get(x, 0) + 1
        status = "OK" if not errs else "; ".join(errs)
        print(f"{f}: sections en={p.h2['en']} ko={p.h2['ko']} links={len(p.hrefs)} placeholders={len(ph)} -> {status}")
        ok = ok and not errs
    ierrs = check_index()
    print(f"\nIndex cards / badges / 404 links: " + ("OK" if not ierrs else "; ".join(ierrs)))
    ok = ok and not ierrs
    derrs = check_drafts()
    print(f"Draft markers ({len(DRAFTS)} pages): " + ("OK" if not derrs else "; ".join(derrs)))
    ok = ok and not derrs
    scanned, serrs = scan_secrets()
    print(f"Secret/internal-info scan ({scanned} files): " + ("OK" if not serrs else ""))
    for e in serrs:
        print(f"  - {e}")
    ok = ok and not serrs
    alines, aerrs, awarns = check_app_urls(strict)
    print("App policy URL constants" + (" (--strict)" if strict else "") + ": "
          + ("OK" if not aerrs and not awarns else ("FAILED" if aerrs else "WARN")))
    for line in alines:
        print(f"  {line}")
    for e in aerrs:
        print(f"  - ERROR {e}")
    for w in awarns:
        print(f"  - WARN {w}")
    ok = ok and not aerrs
    print("\nPlaceholders to fill before publishing (draft pages only):")
    for k, v in sorted(all_ph.items()):
        print(f"  {v:3d}  {k}")
    print("\nALL OK" if ok else "\nFAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
