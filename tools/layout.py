"""Shared layout, metadata and components for every generated page."""

from pathlib import Path
import html
import json
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://www.candibly.online"
CAL = "https://cal.com/aivox-agency/15min?overlayCalendar=true"
WA = "https://wa.me/923218835830?text=hey%2C%20can%20you%20tell%20me%20more%20about%20candibly%20%3F"

# ---------------------------------------------------------- owner switches
#
# PHONE: US demo line in E.164, e.g. "+15125550100". Empty hides it everywhere.
# LIVE:  False builds the section in /drafts/ (noindex, not deployed, not
#        linked). Fill every [[NEEDS OWNER]] gap before switching one on;
#        tools/seo_check.py fails if a placeholder reaches a live page.
PHONE = ""
LIVE = {"pricing": False, "integrations": False, "calls": False}

UPDATED = "2026-12-26"
OG_IMAGE = {"path": "/images/og-candibly.jpg", "width": 1200, "height": 630,
            "alt": "Candibly, the AI receptionist for US home service businesses"}

GA_ID = "G-N5CXY9WGXW"
ANALYTICS = (
    f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>\n'
    "  <script>window.dataLayer = window.dataLayer || []; function gtag() { dataLayer.push(arguments); } "
    f"gtag('js', new Date()); gtag('config', '{GA_ID}');</script>"
)

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..700'
    '&family=DM+Sans:wght@400;500;600;700'
    '&family=IBM+Plex+Mono:wght@400;500'
    '&family=Instrument+Serif:ital@1&display=swap" rel="stylesheet">'
)

MARK = '''<svg viewBox="0 0 32 32" class="size-8 shrink-0 transition-transform duration-500 group-hover:scale-105" aria-hidden="true">
      <g fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round">
        <path d="M4 13v6M9 9v14M14 5v22M19 10v12M24 7v18M29 13v6"/>
      </g>
    </svg>'''

ARROW = '''<svg viewBox="0 0 16 16" class="size-4" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">
        <path d="M2 8h11M9 4l4 4-4 4"/>
      </svg>'''

CHECK = '''<svg viewBox="0 0 16 16" class="mt-0.5 size-4 shrink-0" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M2.5 8.5l3.5 3.5 7.5-8"/></svg>'''

PLAY = '''<svg viewBox="0 0 16 16" class="ml-0.5 size-4" fill="currentColor" aria-hidden="true"><path d="M4 2.5v11l9-5.5z"/></svg>'''
PAUSE = '''<svg viewBox="0 0 16 16" class="size-4" fill="currentColor" aria-hidden="true"><path d="M4 3h3v10H4zM9 3h3v10H9z"/></svg>'''


def phone_label():
    digits = PHONE[-10:]
    return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"


def path_for(section, path):
    """Public path of a page in a switchable section."""
    return path if LIVE[section] else "/drafts" + path


# ---------------------------------------------------------------- metadata


def plain(markup):
    """Visible text of a piece of markup, as a reader would see it."""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", markup))).strip()


ORG_ID, SITE_ID = BASE + "/#organization", BASE + "/#website"


def site_schema():
    contact = [{"@type": "ContactPoint", "contactType": "sales", "url": CAL.split("?")[0], "areaServed": "US"},
               {"@type": "ContactPoint", "contactType": "customer support", "url": WA.split("?")[0], "areaServed": "US"}]
    if PHONE:
        contact[0]["telephone"] = PHONE
    return [
        {"@type": "Organization", "@id": ORG_ID, "name": "Candibly", "url": BASE + "/",
         "logo": BASE + "/icon.png",
         "description": "AI receptionist for US home service businesses. Answers inbound calls, qualifies the caller and books the job.",
         "areaServed": "US", "sameAs": [WA.split("?")[0]], "contactPoint": contact},
        {"@type": "WebSite", "@id": SITE_ID, "name": "Candibly", "url": BASE + "/",
         "inLanguage": "en-US", "publisher": {"@id": ORG_ID}},
    ]


def faq_schema(faqs):
    """FAQPage built from the same markup the reader sees."""
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
        for q, a in faqs]}


def breadcrumb_schema(crumbs):
    trail = [("Home", "/")] + list(crumbs)
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": name, "item": BASE + path}
        for i, (name, path) in enumerate(trail, 1)]}


def schema_tag(nodes):
    data = json.dumps({"@context": "https://schema.org", "@graph": nodes},
                      separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")
    return f'  <script type="application/ld+json">{data}</script>'


def head(title, desc, path, robots, og_type, nodes):
    canonical = BASE + path
    t, d = html.escape(title), html.escape(desc)
    image = BASE + OG_IMAGE["path"]
    canonical_tag = f'\n  <link rel="canonical" href="{canonical}">' if robots.startswith("index") else ""
    return f'''  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t}</title>
  <meta name="description" content="{d}">
  <meta name="robots" content="{robots}">
  <meta name="color-scheme" content="light">
  <meta name="theme-color" content="#f4f2ed">{canonical_tag}
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="Candibly">
  <meta property="og:locale" content="en_US">
  <meta property="og:url" content="{canonical}">
  <meta property="og:title" content="{t}">
  <meta property="og:description" content="{d}">
  <meta property="og:image" content="{image}">
  <meta property="og:image:width" content="{OG_IMAGE["width"]}">
  <meta property="og:image:height" content="{OG_IMAGE["height"]}">
  <meta property="og:image:alt" content="{OG_IMAGE["alt"]}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{t}">
  <meta name="twitter:description" content="{d}">
  <meta name="twitter:image" content="{image}">
  <meta name="twitter:image:alt" content="{OG_IMAGE["alt"]}">
  <link rel="icon" href="/favicon.ico">
  <link rel="apple-touch-icon" href="/icon.png">
  {FONTS}
  <link rel="stylesheet" href="/assets/tailwind.css">
  {ANALYTICS}
{schema_tag(nodes)}'''


# ------------------------------------------------------- header and footer

NAV_ITEMS = [
    ("Home", "/", "home"),
    ("Industries", "/#industries", "industries"),
    ("Compare", "/compare/", "compare"),
    ("Missed-call cost", "/#cost", "cost"),
    ("Blog", "/blog.html", "blog"),
    ("Security", "/security.html", "security"),
]
if LIVE["pricing"]:
    NAV_ITEMS.insert(3, ("Pricing", "/pricing.html", "pricing"))


def nav(active=""):
    def href(key, href_value):
        if key == "home":
            return "#main" if active == "home" else "/"
        return href_value

    links = "\n".join(
        f'''        <a href="{href(key, href_value)}"{" aria-current=\"page\"" if key == active else ""} class="group relative py-2 font-mono text-[11px] font-medium uppercase tracking-[0.18em] transition-colors {"text-signal-deep" if key == active else "text-ink-soft hover:text-ink"}">
          {name}
          <span class="absolute inset-x-0 bottom-0 h-px origin-left bg-signal transition-transform duration-300 {"scale-x-100" if key == active else "scale-x-0 group-hover:scale-x-100"}"></span>
        </a>'''
        for name, href_value, key in NAV_ITEMS
    )
    mobile = "\n".join(
        f'''            <a href="{href(key, href_value)}" class="flex items-center justify-between border-b border-line py-3.5 font-display text-lg {"text-signal-deep" if key == active else "text-ink"}">
              {name}<span class="font-mono text-xs text-ink-mute" aria-hidden="true">→</span>
            </a>'''
        for name, href_value, key in NAV_ITEMS
    )
    phone = mobile_phone = ""
    if PHONE:
        phone = f'<a href="tel:{PHONE}" class="link-quiet hidden lg:inline-flex">{phone_label()}</a>\n      '
        mobile_phone = f'<a href="tel:{PHONE}" class="btn-outline mt-4 w-full text-xs">Call the demo line {phone_label()}</a>\n          '
    return f'''<header class="sticky top-0 z-40 border-b border-line bg-paper/85 backdrop-blur-xl">
  <div class="wrap flex h-[68px] items-center justify-between gap-6">
    <a href="/" aria-label="Candibly home" class="group flex items-center gap-2.5 text-signal-deep">
      {MARK}
      <span class="font-display text-[21px] font-bold tracking-[-0.05em] text-ink">candibly</span>
    </a>
    <nav class="hidden items-center gap-7 md:flex" aria-label="Main">
{links}
    </nav>
    <div class="flex items-center gap-2">
      {phone}<a href="{CAL}" class="btn-signal hidden min-h-0 px-4 py-2.5 text-xs sm:inline-flex">Book a demo {ARROW}</a>
      <details class="relative md:hidden">
        <summary class="flex size-11 cursor-pointer list-none items-center justify-center border border-line text-ink transition-colors hover:border-ink/40" aria-label="Open menu">
          <span class="space-y-[5px]"><span class="block h-px w-5 bg-current"></span><span class="block h-px w-5 bg-current"></span><span class="block h-px w-5 bg-current"></span></span>
        </summary>
        <div class="absolute right-0 top-[52px] w-[min(20rem,calc(100vw-2rem))] border border-line bg-paper p-4 shadow-[0_24px_60px_-32px_rgba(16,23,32,.55)]">
{mobile}
          {mobile_phone}<a href="{CAL}" class="btn-signal mt-4 w-full text-xs">Book a demo</a>
          <a href="{WA}" class="link-quiet mt-4 w-full justify-center py-2 text-xs">Message on WhatsApp</a>
        </div>
      </details>
    </div>
  </div>
</header>'''


TRADE_LINKS = [
    ("Roofing", "/industries/roofing.html"),
    ("HVAC", "/industries/hvac.html"),
    ("Plumbing", "/industries/plumbing.html"),
    ("Electrical", "/industries/electrical.html"),
    ("Landscaping", "/industries/landscaping.html"),
    ("Auto detailing", "/industries/auto-detailing.html"),
]
PRODUCT_LINKS = [
    ("How it works", "/#how"),
    ("Hear a real call", "/#call"),
    ("Call intake", "/#intake"),
    ("Missed-call cost", "/#cost"),
]
for section, link in (("pricing", ("Pricing", "/pricing.html")),
                      ("integrations", ("Integrations", "/integrations/")),
                      ("calls", ("Call library", "/calls/"))):
    if LIVE[section]:
        PRODUCT_LINKS.append(link)
GUIDE_LINKS = [
    ("What is an AI receptionist?", "/guides/what-is-an-ai-receptionist.html"),
    ("How to forward calls", "/guides/how-to-forward-calls-to-an-ai-receptionist.html"),
    ("Missed-call cost maths", "/guides/missed-call-cost.html"),
    ("Compare options", "/compare/"),
]
COMPANY_LINKS = [
    ("Blog", "/blog.html"),
    ("Security", "/security.html"),
    ("Privacy", "/privacy.html"),
    ("Terms", "/terms.html"),
]


def footer_column(title, links):
    items = "\n".join(
        f'          <li><a class="transition-colors hover:text-white" href="{href}">{name}</a></li>'
        for name, href in links
    )
    return f'''      <div>
        <p class="label mb-4 text-signal-lift">{title}</p>
        <ul class="space-y-3 text-sm text-white/70">
{items}
        </ul>
      </div>'''


FOOTER_LINE = "An AI receptionist for US home service teams. Every call answered, qualified, and booked, nights and weekends included."


def footer(line):
    return f'''<footer class="relative overflow-hidden bg-ink text-white">
  <div class="wrap grid gap-12 py-14 lg:grid-cols-[1fr_1.4fr] lg:py-16">
    <div>
      <a href="/" aria-label="Candibly home" class="group inline-flex items-center gap-2.5 text-signal-lift">
        {MARK}
        <span class="font-display text-[21px] font-bold tracking-[-0.05em] text-white">candibly</span>
      </a>
      <p class="mt-5 max-w-sm text-sm leading-relaxed text-white/70">{line}</p>
      <div class="mt-7 flex flex-wrap items-center gap-x-6 gap-y-3">
        <a href="{CAL}" class="btn-signal min-h-0 px-4 py-2.5 text-xs">Book a free demo {ARROW}</a>
        <a href="{WA}" class="link-dark">Message on WhatsApp {ARROW}</a>
      </div>
    </div>
    <div class="grid grid-cols-2 gap-8 sm:grid-cols-4">
{footer_column("Product", PRODUCT_LINKS)}
{footer_column("Trades", TRADE_LINKS)}
{footer_column("Guides", GUIDE_LINKS)}
{footer_column("Company", COMPANY_LINKS)}
    </div>
  </div>
  <div class="wrap flex flex-wrap items-center justify-between gap-4 border-t border-white/10 py-5">
    <p class="label text-white/55">© 2026 Candibly. Built for the trades.</p>
    <a href="#main" class="label text-white/55 transition-colors hover:text-white">Back to top ↑</a>
  </div>
  <div class="pointer-events-none select-none overflow-hidden" aria-hidden="true">
    <p class="wrap translate-y-[22%] font-display text-[clamp(4rem,16vw,13rem)] font-bold leading-[0.72] tracking-[-0.06em] text-white/[0.055]">candibly</p>
  </div>
</footer>'''


SHARED_JS = '''  <script>
    (function () {
      var root = document.documentElement;
      root.classList.add('js');

      /* scroll progress + header state */
      var bar = document.getElementById('scrollbar');
      var header = document.querySelector('header');
      function onScroll() {
        var max = root.scrollHeight - root.clientHeight;
        var p = max > 0 ? root.scrollTop / max : 0;
        if (bar) bar.style.transform = 'scaleX(' + p.toFixed(4) + ')';
        if (header) header.classList.toggle('is-scrolled', root.scrollTop > 8);
      }
      addEventListener('scroll', onScroll, { passive: true });
      addEventListener('resize', onScroll);
      onScroll();

      /* staggered reveals */
      var items = [].slice.call(document.querySelectorAll('.reveal'));
      var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
      if ('IntersectionObserver' in window && !still) {
        var io = new IntersectionObserver(function (entries) {
          entries.forEach(function (e) {
            if (!e.isIntersecting) return;
            e.target.classList.add('is-in');
            io.unobserve(e.target);
          });
        }, { rootMargin: '0px 0px -6% 0px', threshold: 0.06 });
        items.forEach(function (el, i) {
          if (!el.style.getPropertyValue('--d')) el.style.setProperty('--d', (i % 3) * 80 + 'ms');
          io.observe(el);
        });
      } else {
        items.forEach(function (el) { el.classList.add('is-in'); });
      }

      /* mobile menu: close on link, Escape, outside click */
      var menu = document.querySelector('header details');
      if (menu) {
        menu.addEventListener('click', function (e) {
          if (e.target.closest('a')) menu.removeAttribute('open');
        });
        document.addEventListener('keydown', function (e) {
          if (e.key === 'Escape') menu.removeAttribute('open');
        });
        document.addEventListener('click', function (e) {
          if (menu.open && !menu.contains(e.target)) menu.removeAttribute('open');
        });
      }
    })();
  </script>'''


def faq_list(faqs):
    return "\n".join(
        f'''          <details class="group border-b border-line">
            <summary class="flex cursor-pointer list-none items-center justify-between gap-6 py-5 font-display text-lg font-semibold tracking-[-0.015em] transition-colors hover:text-signal-deep marker:hidden">
              {q}
              <span class="relative grid size-6 shrink-0 place-items-center" aria-hidden="true">
                <span class="absolute h-px w-3.5 bg-current"></span>
                <span class="absolute h-3.5 w-px bg-current transition-transform duration-300 group-open:rotate-90 group-open:opacity-0"></span>
              </span>
            </summary>
            <div data-answer class="max-w-2xl pb-5 pr-10 leading-relaxed text-ink-soft">{a}</div>
          </details>'''
        for q, a in faqs
    )


def shell(body, title, desc, path, active="", scripts="", schema=(), crumbs=(),
          robots="index,follow", og_type="website", footer_line=FOOTER_LINE):
    if path.startswith("/drafts/"):
        robots = "noindex"
    nodes = site_schema() + ([breadcrumb_schema(crumbs)] if crumbs else []) + list(schema)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
{head(title, desc, path, robots, og_type, nodes)}
</head>
<body class="min-h-screen">
  <a href="#main" class="skip-link">Skip to content</a>
  <div id="scrollbar" class="fixed inset-x-0 top-0 z-50 h-[2px] origin-left scale-x-0 bg-signal" aria-hidden="true"></div>
{nav(active)}
  <main id="main">
{body}
  </main>
{footer(footer_line)}
{SHARED_JS}
{scripts}
</body>
</html>
'''


# ------------------------------------------------------------------ output

SITEMAP = []


def write(path, content, updated=UPDATED):
    """Write a page, and list it in the sitemap when it is indexable."""
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content)
    if path.endswith(".html") and '<meta name="robots" content="index' in content:
        url = "/" + (path[: -len("index.html")] if path.endswith("index.html") else path)
        SITEMAP.append((url, updated))
    print(f"wrote {path}")


def write_sitemap():
    entries = "\n".join(
        f"  <url>\n    <loc>{BASE}{url}</loc>\n    <lastmod>{updated}</lastmod>\n  </url>"
        for url, updated in SITEMAP
    )
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          f"{entries}\n</urlset>\n")
