#!/usr/bin/env python3
"""Audit and validate the generated pages.

    python3 tools/seo_check.py            check every rule, exit 1 on any failure
    python3 tools/seo_check.py --table    print a per-page Markdown table

Standard library only, so it runs anywhere the page generator runs.
"""

from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse
import json
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://www.candibly.online"
PLACEHOLDER = "NEEDS OWNER"
SKIP_DIRS = {"node_modules", "tools", "src", "assets", ".git", "seo"}
# Belongs to an unrelated app that shares the domain; never restyled or linked.
FOREIGN = {"rajul-privacy-policy.html"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
BLOCK = {"p", "li", "h1", "h2", "h3", "h4", "td", "th", "div", "section", "summary", "dt", "dd", "figcaption", "tr", "caption"}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.rel = path.relative_to(ROOT).as_posix()
        self.title = ""
        self.meta = {}
        self.canonical = None
        self.headings = []
        self.links = []
        self.images = []
        self.ids = set()
        self.jsonld_raw = []
        self.text = []
        self.paragraphs = []
        self.faqs = []
        self._stack = []
        self._buf = None
        self._heading = None
        self._para = None
        self._faq = None
        self.feed(path.read_text())
        self.words = len(re.findall(r"[\w$%'’&/.-]*\w", " ".join(self.text)))

    @property
    def url(self):
        rel = self.rel
        if rel.endswith("index.html"):
            rel = rel[: -len("index.html")]
        return f"{BASE}/{rel}"

    def _inside(self, tag):
        return any(t == tag for t, _ in self._stack)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "meta":
            self.meta[a.get("name") or a.get("property") or ""] = a.get("content", "")
        elif tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        elif tag == "a" and "href" in a:
            self.links.append(a["href"])
        elif tag == "img":
            self.images.append(a)
        elif re.fullmatch(r"h[1-6]", tag):
            self._heading = [int(tag[1]), ""]
        elif tag == "p":
            self._para = ""
        elif tag == "summary":
            self._faq = ["", None]
        elif tag == "div" and "data-answer" in a and self._faq:
            self._faq[1] = ""
        if tag not in VOID:
            self._stack.append((tag, a))
        if tag in BLOCK or tag == "br":
            self._emit(" ")

    def _emit(self, data):
        if self._heading:
            self._heading[1] += data
        if self._para is not None:
            self._para += data
        if self._faq:
            if self._faq[1] is None:
                if self._inside("summary"):
                    self._faq[0] += data
            else:
                self._faq[1] += data

    def handle_endtag(self, tag):
        if self._heading and tag == f"h{self._heading[0]}":
            self.headings.append((self._heading[0], squash(self._heading[1])))
            self._heading = None
        elif tag == "p" and self._para is not None:
            self.paragraphs.append(squash(self._para))
            self._para = None
        elif tag == "details" and self._faq:
            if self._faq[1] is not None:
                self.faqs.append((squash(self._faq[0]), squash(self._faq[1])))
            self._faq = None
        if self._inside(tag):
            while self._stack.pop()[0] != tag:
                pass

    def handle_data(self, data):
        if self._inside("title") and not self._inside("svg"):
            self.title += data
            return
        if self._inside("script"):
            if self._stack[-1][1].get("type") == "application/ld+json":
                self.jsonld_raw.append(data)
            return
        if self._inside("style"):
            return
        if self._inside("main"):
            self.text.append(data)
        self._emit(data)


def squash(text):
    return re.sub(r"\s+", " ", text).strip()


def load():
    pages = []
    for path in sorted(ROOT.rglob("*.html")):
        parts = path.relative_to(ROOT).parts
        if parts[0] in SKIP_DIRS or parts[-1] in FOREIGN:
            continue
        pages.append(Page(path))
    return pages


def resolve(page, href):
    """Local file an internal link points at, or None for external links."""
    full = urljoin(page.url, href)
    u = urlparse(full)
    if u.scheme not in ("http", "https") or u.netloc != "www.candibly.online":
        return None, None
    path = u.path.lstrip("/")
    if path == "" or path.endswith("/"):
        path += "index.html"
    return path, u.fragment


def graph_nodes(page):
    for raw in page.jsonld_raw:
        data = json.loads(raw)
        yield from data.get("@graph", [data])


def check(pages):
    errors = []
    live = [p for p in pages if not p.rel.startswith("drafts/")]
    drafts = [p for p in pages if p.rel.startswith("drafts/")]
    by_rel = {p.rel: p for p in pages}

    def err(page, message):
        errors.append(f"{page.rel}: {message}")

    titles, descs = defaultdict(list), defaultdict(list)
    for p in live:
        raw = p.path.read_text()
        noindex = "noindex" in p.meta.get("robots", "")
        if PLACEHOLDER in raw:
            err(p, "owner placeholder on a live page")
        if "pages.dev" in raw:
            err(p, "links to pages.dev")
        titles[p.title].append(p.rel)
        descs[p.meta.get("description", "")].append(p.rel)
        h1s = [h for h in p.headings if h[0] == 1]
        if len(h1s) != 1:
            err(p, f"{len(h1s)} H1 elements")
        previous = 0
        for level, text in p.headings:
            if level > previous + 1:
                err(p, f"heading level skips to h{level}: {text[:50]}")
            previous = level
        for img in p.images:
            if "alt" not in img:
                err(p, f"image without alt: {img.get('src')}")
            if not (img.get("width") and img.get("height")):
                err(p, f"image without dimensions: {img.get('src')}")
        for href in p.links:
            target, fragment = resolve(p, href)
            if target is None:
                continue
            if target.startswith("drafts/"):
                err(p, f"links to a draft: {href}")
            elif not (ROOT / target).exists():
                err(p, f"broken link: {href}")
            elif fragment and target in by_rel and fragment not in by_rel[target].ids:
                err(p, f"missing anchor: {href}")
        types = [n.get("@type") for n in graph_nodes(p)]
        if noindex:
            continue
        if not 50 <= len(p.title) <= 60:
            err(p, f"title is {len(p.title)} characters")
        if not p.title.endswith("| Candibly"):
            err(p, "title does not end with | Candibly")
        d = p.meta.get("description", "")
        if not 140 <= len(d) <= 155 or not d.endswith((".", "?")):
            err(p, f"description is {len(d)} characters or not a full sentence")
        if p.canonical != p.url:
            err(p, f"canonical {p.canonical} should be {p.url}")
        for key in ("og:type", "og:site_name", "og:url", "og:title", "og:description", "og:image",
                    "og:image:alt", "og:image:width", "og:image:height",
                    "twitter:card", "twitter:title", "twitter:description", "twitter:image"):
            if not p.meta.get(key):
                err(p, f"missing {key}")
        for needed in ("Organization", "WebSite"):
            if needed not in types:
                err(p, f"no {needed} schema")
        if p.rel != "index.html" and "BreadcrumbList" not in types:
            err(p, "no BreadcrumbList schema")
        if p.faqs or "FAQPage" in types:
            schema = [(squash(q["name"]), squash(q["acceptedAnswer"]["text"]))
                      for n in graph_nodes(p) if n.get("@type") == "FAQPage" for q in n["mainEntity"]]
            if schema != p.faqs:
                err(p, f"FAQPage does not match visible FAQs ({len(schema)} vs {len(p.faqs)})")
        if "aggregateRating" in "".join(p.jsonld_raw):
            err(p, "aggregateRating schema")

    for label, seen in (("title", titles), ("description", descs)):
        for value, rels in seen.items():
            if len(rels) > 1:
                errors.append(f"duplicate {label} on {', '.join(rels)}: {value[:60]}")

    for p in drafts:
        if "noindex" not in p.meta.get("robots", ""):
            err(p, "draft without noindex")
        if PLACEHOLDER not in p.path.read_text():
            err(p, "draft has no owner placeholder left; promote it")

    # No sentence of eight words or more may repeat between trade pages.
    seen = defaultdict(set)
    trades = [p for p in live if p.rel.startswith("industries/") and p.rel != "industries/index.html"]
    for p in trades:
        main = p.path.read_text().split("<main", 1)[1].split("</main>", 1)[0]
        main = re.sub(r"</(p|li|td|th|dt|dd|h\d|div|summary|a|span)>|<br>", ". ", main)
        plain = squash(re.sub(r"<[^>]+>", "", main))
        for sentence in re.split(r"(?<=[.?!])\s+", plain):
            if len(sentence.split()) >= 8:
                seen[sentence.lower()].add(p.rel)
    for sentence, rels in seen.items():
        if len(rels) > 1:
            errors.append(f"sentence reused on {', '.join(sorted(rels))}: {sentence[:80]}")

    sitemap = ROOT / "sitemap.xml"
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    entries = ET.parse(sitemap).getroot().findall(f"{ns}url")
    locs = {e.find(f"{ns}loc").text for e in entries}
    expected = {p.url for p in live if "noindex" not in p.meta.get("robots", "")}
    for url in sorted(expected - locs):
        errors.append(f"sitemap.xml: missing {url}")
    for url in sorted(locs - expected):
        errors.append(f"sitemap.xml: lists non-indexable {url}")
    if any(e.find(f"{ns}lastmod") is None for e in entries):
        errors.append("sitemap.xml: entry without lastmod")
    return errors


def table(pages):
    inbound = defaultdict(set)
    for p in pages:
        for href in p.links:
            target, _ = resolve(p, href)
            if target and target != p.rel:
                inbound[target].add(p.rel)
    rows = ["| Page | Title (len) | Description (len) | Canonical | Robots | Words | Links out | Pages linking in | Images missing alt / size | Schema |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for p in pages:
        out = {resolve(p, h)[0] for h in p.links} - {None, p.rel}
        no_alt = sum("alt" not in i for i in p.images)
        no_size = sum(not (i.get("width") and i.get("height")) for i in p.images)
        types = ", ".join(str(n.get("@type")) for n in graph_nodes(p)) or "none"
        d = p.meta.get("description", "")
        canonical = "self" if p.canonical == p.url else (p.canonical or "none")
        rows.append(f"| `{p.rel}` | {p.title} ({len(p.title)}) | {d} ({len(d)}) | {canonical} | {p.meta.get('robots', 'none')} "
                    f"| {p.words} | {len(out)} | {len(inbound[p.rel])} | {no_alt} / {no_size} of {len(p.images)} | {types} |")
    rows += ["", "### Headings", ""]
    for p in pages:
        rows.append(f"- `{p.rel}`")
        rows += [f"  - H{level}: {text}" for level, text in p.headings if level <= 2]
    return "\n".join(rows)


def main():
    pages = load()
    if "--table" in sys.argv:
        print(table(pages))
        return 0
    errors = check(pages)
    for e in errors:
        print("FAIL", e)
    print(f"{len(pages)} pages checked, {len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
