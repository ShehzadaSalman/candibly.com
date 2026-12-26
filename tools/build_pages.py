#!/usr/bin/env python3
"""Generate the Candibly static pages from one shared Tailwind design system."""

from pathlib import Path
import html
import re

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "tools" / "source"
BASE = "https://www.candibly.online"
GA_ID = "G-N5CXY9WGXW"
ANALYTICS = (
    f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>\n'
    "  <script>window.dataLayer = window.dataLayer || []; function gtag() { dataLayer.push(arguments); } "
    f"gtag('js', new Date()); gtag('config', '{GA_ID}');</script>"
)
CAL = "https://cal.com/aivox-agency/15min?overlayCalendar=true"
WA = "https://wa.me/923218835830?text=hey%2C%20can%20you%20tell%20me%20more%20about%20candibly%20%3F"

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

NAV_ITEMS = [
    ("Home", "/", "home"),
    ("Industries", "/#industries", "industries"),
    ("Missed-call cost", "/#cost", "cost"),
    ("Blog", "/blog.html", "blog"),
    ("Security", "/security.html", "security"),
]


def head(title, desc, path, og_desc=None, extra_head=""):
    canonical = BASE + path
    return f'''  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <meta name="robots" content="index,follow">
  <meta name="color-scheme" content="light">
  <meta name="theme-color" content="#f4f2ed">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canonical}">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(og_desc or desc)}">
  <meta property="og:image" content="{BASE}/images/full-image.png">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/favicon.ico">
  <link rel="apple-touch-icon" href="/icon.png">
  {FONTS}
  <link rel="stylesheet" href="/assets/tailwind.css">
  {ANALYTICS}
{extra_head}'''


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
      <a href="{CAL}" class="btn-signal hidden min-h-0 px-4 py-2.5 text-xs sm:inline-flex">Book a demo {ARROW}</a>
      <details class="relative md:hidden">
        <summary class="flex size-11 cursor-pointer list-none items-center justify-center border border-line text-ink transition-colors hover:border-ink/40" aria-label="Open menu">
          <span class="space-y-[5px]"><span class="block h-px w-5 bg-current"></span><span class="block h-px w-5 bg-current"></span><span class="block h-px w-5 bg-current"></span></span>
        </summary>
        <div class="absolute right-0 top-[52px] w-[min(20rem,calc(100vw-2rem))] border border-line bg-paper p-4 shadow-[0_24px_60px_-32px_rgba(16,23,32,.55)]">
{mobile}
          <a href="{CAL}" class="btn-signal mt-4 w-full text-xs">Book a demo</a>
          <a href="{WA}" class="link-quiet mt-4 w-full justify-center py-2 text-xs">Message on WhatsApp</a>
        </div>
      </details>
    </div>
  </div>
</header>'''


FOOTER = f'''<footer class="relative overflow-hidden bg-ink text-white">
  <div class="wrap grid gap-12 py-14 md:grid-cols-[1.5fr_1fr] lg:py-16">
    <div>
      <a href="/" aria-label="Candibly home" class="group inline-flex items-center gap-2.5 text-signal-lift">
        {MARK}
        <span class="font-display text-[21px] font-bold tracking-[-0.05em] text-white">candibly</span>
      </a>
      <p class="mt-5 max-w-sm text-sm leading-relaxed text-white/70">An AI receptionist for US home service teams. Every call answered, qualified, and booked, nights and weekends included.</p>
      <div class="mt-7 flex flex-wrap items-center gap-x-6 gap-y-3">
        <a href="{CAL}" class="btn-signal min-h-0 px-4 py-2.5 text-xs">Book a free demo {ARROW}</a>
        <a href="{WA}" class="link-dark">Message on WhatsApp {ARROW}</a>
      </div>
    </div>
    <div class="grid grid-cols-2 gap-8">
      <div>
        <p class="label mb-4 text-signal-lift">Product</p>
        <ul class="space-y-3 text-sm text-white/70">
          <li><a class="transition-colors hover:text-white" href="/#how">How it works</a></li>
          <li><a class="transition-colors hover:text-white" href="/#call">Hear a real call</a></li>
          <li><a class="transition-colors hover:text-white" href="/#intake">Call intake</a></li>
          <li><a class="transition-colors hover:text-white" href="/#cost">Missed-call cost</a></li>
          <li><a class="transition-colors hover:text-white" href="/#industries">Industries</a></li>
        </ul>
      </div>
      <div>
        <p class="label mb-4 text-signal-lift">Company</p>
        <ul class="space-y-3 text-sm text-white/70">
          <li><a class="transition-colors hover:text-white" href="/blog.html">Blog</a></li>
          <li><a class="transition-colors hover:text-white" href="/security.html">Security</a></li>
          <li><a class="transition-colors hover:text-white" href="/privacy.html">Privacy</a></li>
          <li><a class="transition-colors hover:text-white" href="/terms.html">Terms</a></li>
        </ul>
      </div>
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


def shell(body, title, desc, path, active="", scripts="", extra_head=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
{head(title, desc, path, extra_head=extra_head)}
</head>
<body class="min-h-screen">
  <a href="#main" class="skip-link">Skip to content</a>
  <div id="scrollbar" class="fixed inset-x-0 top-0 z-50 h-[2px] origin-left scale-x-0 bg-signal" aria-hidden="true"></div>
{nav(active)}
  <main id="main">
{body}
  </main>
{FOOTER}
{SHARED_JS}
{scripts}
</body>
</html>
'''


def write(path, content):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content)
    print(f"wrote {path}")


# ---------------------------------------------------------------- homepage

BARS = [14, 26, 18, 38, 22, 44, 16, 32, 48, 28, 20, 36, 18, 30, 24, 42,
        20, 14, 34, 26, 46, 30, 16, 24, 40, 22, 12, 28, 36, 18, 44, 26,
        14, 32, 20, 38, 24, 16, 30, 22]
WAVES = "\n".join(
    f'            <span class="wv w-[3px] shrink-0 bg-white/35" style="height:{h}px"></span>'
    for h in BARS
)

PLAYER_SCRIPT = '''  <script>
    (function () {
      var audio = document.getElementById('call-audio');
      if (!audio) return;
      var btn = document.getElementById('play');
      var fill = document.getElementById('track-fill');
      var now = document.getElementById('now');
      var dur = document.getElementById('dur');
      var bars = [].slice.call(document.querySelectorAll('.wv'));
      var playIcon = ''' + repr(PLAY) + ''';
      var pauseIcon = ''' + repr(PAUSE) + ''';
      var ac, analyser, freq, raf;
      var still = matchMedia('(prefers-reduced-motion: reduce)').matches;

      function fmt(s) {
        if (!isFinite(s) || s < 0) return '0:00';
        s = Math.floor(s);
        return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0');
      }

      function ensureGraph() {
        if (ac) return true;
        var Ctx = window.AudioContext || window.webkitAudioContext;
        if (!Ctx) return false;
        try {
          ac = new Ctx();
          var src = ac.createMediaElementSource(audio);
          analyser = ac.createAnalyser();
          analyser.fftSize = 128;
          analyser.smoothingTimeConstant = 0.72;
          src.connect(analyser);
          analyser.connect(ac.destination);
          freq = new Uint8Array(analyser.frequencyBinCount);
          return true;
        } catch (err) {
          ac = null;
          return false;
        }
      }

      function draw() {
        if (!analyser) return;
        analyser.getByteFrequencyData(freq);
        var n = bars.length;
        for (var i = 0; i < n; i++) {
          var idx = Math.floor(i * freq.length / n);
          var v = freq[idx] / 255;
          bars[i].style.transform = 'scaleY(' + (0.18 + v * 1.6).toFixed(3) + ')';
        }
        raf = requestAnimationFrame(draw);
      }

      function rest() {
        cancelAnimationFrame(raf);
        bars.forEach(function (b) { b.style.transform = ''; });
      }

      audio.addEventListener('loadedmetadata', function () {
        if (isFinite(audio.duration)) dur.textContent = fmt(audio.duration);
      });

      audio.addEventListener('timeupdate', function () {
        var pct = audio.duration ? (audio.currentTime / audio.duration) * 100 : 0;
        fill.style.width = pct + '%';
        now.textContent = fmt(audio.currentTime);
      });

      audio.addEventListener('play', function () {
        btn.innerHTML = pauseIcon;
        btn.setAttribute('aria-pressed', 'true');
        btn.setAttribute('aria-label', 'Pause the booking call recording');
        if (!still && ensureGraph()) {
          if (ac.state === 'suspended') ac.resume();
          draw();
        }
      });

      audio.addEventListener('pause', function () {
        btn.innerHTML = playIcon;
        btn.setAttribute('aria-pressed', 'false');
        btn.setAttribute('aria-label', 'Play the booking call recording');
        rest();
      });

      audio.addEventListener('ended', function () {
        fill.style.width = '0%';
        now.textContent = '0:00';
        btn.innerHTML = playIcon;
        btn.setAttribute('aria-pressed', 'false');
        rest();
      });

      btn.addEventListener('click', function () {
        if (audio.paused) { audio.play().catch(function () {}); }
        else { audio.pause(); }
      });
    })();
  </script>'''

INDUSTRY_HOME_DATA = [
    ("Roofing", "roofing.html", "Leaks, storm damage, replacement estimates"),
    ("HVAC", "hvac.html", "No-heat calls, service visits, maintenance"),
    ("Plumbing", "plumbing.html", "Burst pipes, drains, water heaters"),
    ("Electrical", "electrical.html", "Outages, panels, EV chargers"),
    ("Landscaping", "landscaping.html", "Estimates, irrigation, seasonal work"),
    ("Auto Detailing", "auto-detailing.html", "Bookings, quotes, reschedules"),
]
INDUSTRY_HOME = "\n".join(
    f'''          <a href="/industries/{slug}" class="reveal group relative flex min-h-[10.5rem] flex-col justify-between gap-8 bg-paper p-7 transition-colors duration-300 hover:bg-ink">
            <div class="flex items-start justify-between gap-4">
              <h3 class="font-display text-xl font-semibold tracking-[-0.02em] transition-colors duration-300 group-hover:text-white">{name}</h3>
              <span class="text-signal-deep transition-all duration-300 group-hover:translate-x-1 group-hover:text-signal-lift" aria-hidden="true">→</span>
            </div>
            <p class="text-sm leading-relaxed text-ink-mute transition-colors duration-300 group-hover:text-white/70">{desc}</p>
          </a>'''
    for name, slug, desc in INDUSTRY_HOME_DATA
)

PROBLEMS = [
    ("01 / Nights", "The office is closed. The phone isn't.", "Emergency calls don't wait for business hours."),
    ("02 / Peak hours", "Your crew is on a job. The line keeps ringing.", "Candibly covers the gap without another hire."),
    ("03 / Voicemail", "A message is not a booked job.", "Callers usually hang up and dial someone else."),
]
PROBLEMS_HTML = "\n".join(
    f'''        <article class="reveal group relative bg-paper px-6 py-8 transition-colors duration-300 hover:bg-paper-2 sm:px-7">
          <span class="absolute inset-x-0 top-0 h-px origin-left scale-x-0 bg-signal transition-transform duration-300 group-hover:scale-x-100" aria-hidden="true"></span>
          <p class="label text-signal-deep">{tag}</p>
          <h2 class="mt-3.5 max-w-[16ch] font-display text-xl font-semibold leading-[1.15] tracking-[-0.025em]">{title}</h2>
          <p class="mt-2.5 text-sm leading-relaxed text-ink-mute">{body}</p>
        </article>'''
    for tag, title, body in PROBLEMS
)

STEPS = [
    ("01", "Candibly answers", "Every inbound call, day and night, including weekends and holidays. No voicemail, no busy signal."),
    ("02", "It qualifies and schedules", "Name, address, job type, urgency and a preferred time, then the appointment goes straight onto your calendar."),
    ("03", "Your team gets the record", "An SMS with the details and a structured record synced to your CRM. Nothing to re-type at the shop."),
]
STEPS_HTML = "\n".join(
    f'''          <li class="group grid gap-2 border-b border-line py-6 sm:grid-cols-[3.5rem_1fr] sm:gap-6">
            <span class="label pt-1.5 text-ink-mute transition-colors duration-300 group-hover:text-signal-deep">{n}</span>
            <div>
              <h3 class="font-display text-xl font-semibold tracking-[-0.025em] sm:text-2xl">{title}</h3>
              <p class="mt-2 max-w-lg leading-relaxed text-ink-soft">{body}</p>
            </div>
          </li>'''
    for n, title, body in STEPS
)

RECORD_ROWS = [
    ("Caller", "J. Alvarez"),
    ("Callback", "(512) ··· ··48"),
    ("Address", "4418 Ridgemont Dr · 78745"),
    ("Job", "AC not cooling, upstairs unit"),
    ("Access", "Side gate, code given"),
    ("Window", "Tonight, 6–8 pm"),
]
RECORD_HTML = "\n".join(
    f'''            <div class="grid grid-cols-[7.5rem_1fr] items-baseline gap-4 px-5 py-3 sm:grid-cols-[9rem_1fr]">
              <dt class="font-mono text-[11px] uppercase tracking-[0.12em] text-white/55">{k}</dt>
              <dd class="text-right font-mono text-[13px] text-white sm:text-sm">{v}</dd>
            </div>'''
    for k, v in RECORD_ROWS
)

FAQS = [
    ("Do I need to change my phone number?", "No. Keep your number and forward the calls you miss: after hours, peak times, or overflow. Setup is usually done within 24–48 hours."),
    ("Will callers know it's an AI?", "It answers like a trained dispatcher. Clear, polite and brief. You can hear a real booking call above before deciding."),
    ("We already have a receptionist.", "Good. Candibly covers the calls she can't take: nights, weekends, and the busy stretch when everyone's on a job."),
    ("What about emergencies?", "You set the rules. Urgent calls can be routed to your on-call tech instead of being booked as a routine visit."),
    ("Does it work with our CRM?", "Candibly connects to common CRMs, calendars and field-service tools including ServiceTitan, Jobber, HubSpot and Salesforce."),
    ("Is there a contract?", "No. Month-to-month, no setup fee, cancel anytime."),
]
FAQS_HTML = "\n".join(
    f'''          <details class="group border-b border-line">
            <summary class="flex cursor-pointer list-none items-center justify-between gap-6 py-5 font-display text-lg font-semibold tracking-[-0.015em] transition-colors hover:text-signal-deep marker:hidden">
              {q}
              <span class="relative grid size-6 shrink-0 place-items-center" aria-hidden="true">
                <span class="absolute h-px w-3.5 bg-current"></span>
                <span class="absolute h-3.5 w-px bg-current transition-transform duration-300 group-open:rotate-90 group-open:opacity-0"></span>
              </span>
            </summary>
            <p class="max-w-2xl pb-5 pr-10 leading-relaxed text-ink-soft">{a}</p>
          </details>'''
    for q, a in FAQS
)

CALC_SCRIPT = '''  <script>
    (function () {
      var calls = document.getElementById('calls');
      var miss = document.getElementById('miss');
      var ticket = document.getElementById('ticket');
      if (!calls) return;
      var outCalls = document.getElementById('calls-out');
      var outMiss = document.getElementById('miss-out');
      var outTicket = document.getElementById('ticket-out');
      var resCalls = document.getElementById('res-calls');
      var resRev = document.getElementById('res-rev');
      var bar = document.getElementById('res-bar');
      var money = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 });
      var num = new Intl.NumberFormat('en-US');

      function update() {
        var c = +calls.value, m = +miss.value, t = +ticket.value;
        outCalls.textContent = c + ' calls';
        outMiss.textContent = m + '%';
        outTicket.textContent = money.format(t);
        var perMonth = c * 4.33;
        var missed = perMonth * (m / 100);
        resCalls.textContent = num.format(Math.round(missed));
        resRev.textContent = money.format(Math.round(missed * t));
        bar.style.width = Math.max(2, Math.min(100, m)) + '%';
      }

      [calls, miss, ticket].forEach(function (el) {
        el.addEventListener('input', update);
      });
      update();
    })();
  </script>'''

HOME = f'''    <section class="grain relative overflow-hidden bg-ink text-white">
      <div class="pointer-events-none absolute inset-0 bg-[radial-gradient(115%_85%_at_12%_-10%,rgba(196,67,42,.18),transparent_58%)]" aria-hidden="true"></div>
      <div class="wrap relative grid items-start gap-12 py-14 lg:grid-cols-[1.05fr_.95fr] lg:gap-16 lg:py-20">
        <div class="enter">
          <p class="eyebrow-dark"><span class="eyebrow-rule"></span>Built for US home service teams</p>
          <h1 class="display mt-6 text-[clamp(2.5rem,5.2vw,4.5rem)]">
            Your phone rings.<br>Nobody answers.<br><span class="accent text-signal-lift">That's a job gone.</span>
          </h1>
          <p class="mt-6 max-w-lg text-[17px] leading-[1.65] text-white/75">Candibly picks up every inbound call, finds out what the customer needs, and books the appointment before they dial the next contractor.</p>
          <div class="mt-8 flex flex-wrap items-center gap-x-7 gap-y-4">
            <a href="{CAL}" class="btn-signal">Book a free demo {ARROW}</a>
            <a href="#call" class="link-dark py-2">Hear a real booking call <span aria-hidden="true">↓</span></a>
          </div>
          <ul class="mt-9 flex flex-wrap items-center gap-x-6 gap-y-2.5 border-t border-white/10 pt-6 font-mono text-[11px] uppercase tracking-[0.12em] text-white/60">
            <li>No contracts</li>
            <li aria-hidden="true" class="text-white/25">/</li>
            <li>No setup fee</li>
            <li aria-hidden="true" class="text-white/25">/</li>
            <li>Cancel anytime</li>
          </ul>
        </div>

        <div id="call" class="enter scroll-mt-28" style="--d:140ms">
          <div class="relative">
            <div class="absolute -inset-5 bg-signal/10 blur-3xl" aria-hidden="true"></div>
            <div class="relative border border-white/15 bg-[#16222e]">
              <div class="flex items-center justify-between border-b border-white/10 px-5 py-3.5">
                <span class="label text-signal-lift">Recorded call</span>
                <span class="label tnum text-white/60">01:31</span>
              </div>
              <div class="flex items-center gap-3 border-b border-white/10 px-5 py-4">
                <div class="grid size-10 shrink-0 place-items-center bg-signal/20 font-display text-base font-semibold text-signal-lift">C</div>
                <div class="min-w-0">
                  <p class="truncate font-display text-[15px] font-semibold">Candibly receptionist</p>
                  <p class="truncate text-xs text-white/60">Booking a no-heat call, after hours</p>
                </div>
                <span class="ml-auto flex shrink-0 items-center gap-2 font-mono text-[10px] uppercase tracking-[0.12em] text-white/60">
                  <span class="size-1.5 bg-signal-lift" aria-hidden="true"></span>After hours
                </span>
              </div>

              <div class="px-5 pb-5 pt-5">
                <div id="wave" class="flex h-16 items-center gap-[3px] overflow-hidden" aria-hidden="true">
{WAVES}
                </div>
                <div class="mt-4 flex items-center gap-4">
                  <button id="play" type="button" aria-pressed="false" aria-label="Play the booking call recording" class="grid size-11 shrink-0 place-items-center bg-signal text-white transition-[transform,background-color] duration-200 hover:scale-105 hover:bg-signal-deep active:scale-95">{PLAY}</button>
                  <div class="min-w-0 flex-1">
                    <div class="h-px w-full bg-white/15"><div id="track-fill" class="h-px w-0 bg-signal-lift"></div></div>
                    <div class="mt-2.5 flex justify-between font-mono text-[10px] uppercase tracking-[0.12em] text-white/60"><span id="now">0:00</span><span id="dur">1:31</span></div>
                  </div>
                </div>
              </div>

              <div class="border-t border-white/10 px-5 py-3">
                <p class="text-[11px] leading-relaxed text-white/55">Recorded with a real customer. Name and address removed.</p>
              </div>
            </div>
            <audio id="call-audio" preload="metadata" src="/static/appointment-booking-recording.mp3" class="sr-only"></audio>
          </div>
        </div>
      </div>
    </section>

    <section class="border-y border-line bg-mist" aria-label="The problem">
      <div class="wrap grid gap-px bg-line sm:grid-cols-3">
{PROBLEMS_HTML}
      </div>
    </section>

    <section id="how" class="scroll-mt-24 border-b border-line">
      <div class="wrap grid gap-10 py-16 lg:grid-cols-[.8fr_1.2fr] lg:gap-20 lg:py-20">
        <div class="reveal lg:sticky lg:top-24 lg:self-start">
          <p class="eyebrow"><span class="eyebrow-rule"></span>How it works</p>
          <h2 class="display mt-5 text-[clamp(2rem,3.1vw,2.8rem)]">From ring to<br>booked job.</h2>
          <p class="mt-5 max-w-sm leading-relaxed text-ink-soft">One number. Three steps. Nothing for your team to operate.</p>
          <a href="#call" class="link mt-6 py-2 text-ink">Listen to one {ARROW}</a>
        </div>
        <ol class="reveal border-t border-line">
{STEPS_HTML}
        </ol>
      </div>
    </section>

    <section id="intake" class="grain relative scroll-mt-24 overflow-hidden bg-steel text-white">
      <div class="wrap grid items-center gap-12 py-16 lg:grid-cols-2 lg:gap-16 lg:py-20">
        <div class="reveal">
          <p class="eyebrow-dark"><span class="eyebrow-rule"></span>Structured intake</p>
          <h2 class="display mt-5 text-[clamp(2rem,3.1vw,2.8rem)]">Every call,<br>dispatch-ready.</h2>
          <p class="mt-5 max-w-md leading-relaxed text-white/75">The same fields on every call, in the same order. Your team reads the sheet before the van pulls out, not after a game of phone tag.</p>
          <ul class="mt-7 space-y-3 text-sm text-white/75">
            <li class="flex items-start gap-3">{CHECK}<span>SMS to your dispatcher the moment the call ends.</span></li>
            <li class="flex items-start gap-3">{CHECK}<span>Synced to the CRM or field-service tool you already run.</span></li>
            <li class="flex items-start gap-3">{CHECK}<span>Consent captured before anything is written back.</span></li>
          </ul>
        </div>

        <figure class="reveal relative m-0 border border-white/15 bg-ink/70" style="--d:120ms">
          <div class="flex items-center justify-between gap-4 border-b border-white/10 px-5 py-3.5">
            <span class="label text-signal-lift">Call record · 0142</span>
            <span class="chip border-signal-lift/40 text-signal-lift">Booked</span>
          </div>
          <dl class="divide-y divide-white/10">
{RECORD_HTML}
          </dl>
          <div class="flex items-center justify-between border-t border-white/10 px-5 py-3">
            <span class="label text-white/60">Synced · Jobber</span>
            <span class="label tnum text-white/60">19:44</span>
          </div>
          <figcaption class="border-t border-white/10 px-5 py-3 text-[11px] leading-relaxed text-white/55">Illustrative record. Customer details anonymised.</figcaption>
        </figure>
      </div>
    </section>

    <section id="cost" class="scroll-mt-24 border-b border-line bg-mist">
      <div class="wrap grid gap-10 py-16 lg:grid-cols-[.85fr_1.15fr] lg:gap-20 lg:py-20">
        <div class="reveal">
          <p class="eyebrow"><span class="eyebrow-rule"></span>What it costs you</p>
          <h2 class="display mt-5 text-[clamp(2rem,3.1vw,2.8rem)]">The calls you<br>never hear about.</h2>
          <p class="mt-5 max-w-md leading-relaxed text-ink-soft">Most missed calls never leave a message, so the loss never shows up anywhere. Move the numbers to match your shop and see what a week of lost calls looks like.</p>
          <p class="mt-7 font-mono text-[11px] uppercase tracking-[0.12em] text-ink-mute">Illustrative model · not a quote</p>
        </div>

        <div class="reveal border border-line bg-paper-2 p-6 sm:p-8" style="--d:100ms">
          <div class="space-y-6">
            <div>
              <div class="flex items-baseline justify-between gap-4">
                <label for="calls" class="text-sm font-medium text-ink">Inbound calls a week</label>
                <output id="calls-out" for="calls" class="tnum font-display text-lg font-semibold text-ink"></output>
              </div>
              <input id="calls" class="range mt-1" type="range" min="20" max="400" step="5" value="85">
            </div>
            <div>
              <div class="flex items-baseline justify-between gap-4">
                <label for="miss" class="text-sm font-medium text-ink">Share you miss today</label>
                <output id="miss-out" for="miss" class="tnum font-display text-lg font-semibold text-ink"></output>
              </div>
              <input id="miss" class="range mt-1" type="range" min="5" max="60" step="1" value="20">
            </div>
            <div>
              <div class="flex items-baseline justify-between gap-4">
                <label for="ticket" class="text-sm font-medium text-ink">Average job value</label>
                <output id="ticket-out" for="ticket" class="tnum font-display text-lg font-semibold text-ink"></output>
              </div>
              <input id="ticket" class="range mt-1" type="range" min="150" max="6000" step="50" value="550">
            </div>
          </div>

          <div class="mt-7 border-t border-line pt-6" aria-live="polite" aria-atomic="true">
            <div class="grid gap-6 sm:grid-cols-2">
              <div>
                <p class="label text-ink-mute">Calls missed / month</p>
                <p id="res-calls" class="tnum mt-1.5 font-display text-3xl font-semibold tracking-[-0.03em]">0</p>
              </div>
              <div>
                <p class="label text-signal-deep">Work that walked</p>
                <p id="res-rev" class="tnum mt-1.5 font-display text-3xl font-semibold tracking-[-0.03em] text-signal-deep">$0</p>
              </div>
            </div>
            <div class="mt-5 flex h-1.5 w-full overflow-hidden bg-line" aria-hidden="true">
              <div id="res-bar" class="h-full bg-signal transition-[width] duration-300"></div>
            </div>
            <p class="mt-3 text-xs leading-relaxed text-ink-mute">Every missed call counted at your average ticket. Change one number above and the point still stands.</p>
          </div>

          <a href="{CAL}" class="btn-signal mt-7 w-full sm:w-auto">See it answer these {ARROW}</a>
        </div>
      </div>
    </section>

    <section class="wrap py-14 lg:py-16" aria-label="Integrations">
      <div class="flex flex-col gap-7 border-y border-line py-9 sm:flex-row sm:items-center sm:justify-between">
        <div class="max-w-xs">
          <p class="label text-signal-deep">Integrations</p>
          <p class="mt-2 text-sm leading-relaxed text-ink-soft">Your calendar, CRM and field-service stack. No new system to learn.</p>
        </div>
        <ul class="grid grid-cols-3 items-center gap-x-8 gap-y-6 sm:flex sm:flex-wrap sm:justify-end sm:gap-x-10">
          <li><img class="h-8 w-auto opacity-45 grayscale transition duration-300 hover:opacity-100 hover:grayscale-0" src="/static/images/apps/service-titan.png" alt="ServiceTitan" loading="lazy"></li>
          <li><img class="h-8 w-auto opacity-45 grayscale transition duration-300 hover:opacity-100 hover:grayscale-0" src="/static/images/apps/jobber.jpeg" alt="Jobber" loading="lazy"></li>
          <li><img class="h-8 w-auto opacity-45 grayscale transition duration-300 hover:opacity-100 hover:grayscale-0" src="/static/images/apps/hubspot.png" alt="HubSpot" loading="lazy"></li>
          <li><img class="h-8 w-auto opacity-45 grayscale transition duration-300 hover:opacity-100 hover:grayscale-0" src="/static/images/apps/whatsapp.png" alt="WhatsApp" loading="lazy"></li>
          <li><img class="h-8 w-auto opacity-45 grayscale transition duration-300 hover:opacity-100 hover:grayscale-0" src="/static/images/apps/6.png" alt="Salesforce" loading="lazy"></li>
          <li><img class="h-8 w-auto opacity-45 grayscale transition duration-300 hover:opacity-100 hover:grayscale-0" src="/static/images/apps/calendly.png" alt="Calendly" loading="lazy"></li>
        </ul>
      </div>
    </section>

    <section id="industries" class="scroll-mt-24 border-y border-line bg-mist">
      <div class="wrap py-16 lg:py-20">
        <div class="flex flex-wrap items-end justify-between gap-8">
          <div>
            <p class="eyebrow"><span class="eyebrow-rule"></span>Industries</p>
            <h2 class="display mt-5 text-[clamp(2rem,3.1vw,2.8rem)]">Built around your trade.</h2>
          </div>
          <p class="max-w-sm text-sm leading-relaxed text-ink-soft">Different calls, different urgency. Candibly is trained for the work you actually do.</p>
        </div>
        <div class="reveal mt-10 grid gap-px bg-line sm:grid-cols-2 lg:grid-cols-3">
{INDUSTRY_HOME}
        </div>
      </div>
    </section>

    <section class="wrap py-16 lg:py-20">
      <div class="grid gap-10 lg:grid-cols-[.8fr_1.2fr] lg:gap-20">
        <div class="reveal lg:sticky lg:top-24 lg:self-start">
          <p class="eyebrow"><span class="eyebrow-rule"></span>Questions</p>
          <h2 class="display mt-5 text-[clamp(2rem,3.1vw,2.8rem)]">Before you hand<br>over the phone.</h2>
          <p class="mt-5 max-w-xs text-sm leading-relaxed text-ink-soft">Still deciding? Send the question on WhatsApp and get a straight answer.</p>
          <a href="{WA}" class="link-quiet mt-3 py-2 text-signal-deep">Ask on WhatsApp {ARROW}</a>
        </div>
        <div class="reveal border-t border-line">
{FAQS_HTML}
        </div>
      </div>
    </section>

    <section class="grain relative overflow-hidden bg-signal text-white">
      <div class="wrap relative grid items-end gap-8 py-14 lg:grid-cols-[1.15fr_.85fr] lg:py-16">
        <div>
          <p class="label text-white/80">Next call</p>
          <h2 class="display mt-4 text-[clamp(2rem,3.9vw,3.4rem)]">Answer it before your competitor <span class="accent">does.</span></h2>
        </div>
        <div class="flex flex-wrap gap-3 lg:justify-end">
          <a href="{CAL}" class="btn-light">Book a free demo {ARROW}</a>
          <a href="{WA}" class="btn-ghost border-white/50">WhatsApp</a>
        </div>
      </div>
    </section>'''

# ------------------------------------------------------------ industry pages


def clean(text):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", text))).strip()


def source_text(path):
    """Keep the original copy so the generator can be re-run safely."""
    backup = SOURCE / path
    if not backup.exists():
        backup.parent.mkdir(parents=True, exist_ok=True)
        backup.write_bytes((ROOT / path).read_bytes())
    return backup.read_text()


def between(source, start, end):
    i = source.find(start)
    if i < 0:
        return ""
    i += len(start)
    j = source.find(end, i)
    return source[i:j if j >= 0 else len(source)]


def industry_data(path):
    s = source_text(path)
    eyebrow = clean(between(s, '<div class="eyebrow">', "</div>"))
    h1 = clean(between(s, "<h1>", "</h1>"))
    block = between(s, "<h1>", "</section>")
    p = re.search(r"<p>(.*?)</p>", block, re.S)
    intro = clean(p.group(1)) if p else ""
    panel = between(s, '<div class="hero-panel">', "</ul>")
    calls = [clean(x) for x in re.findall(r"<li>(.*?)</li>", panel, re.S)]
    pos = s.find('<div class="section-head">')
    head_block = s[pos:pos + 1400] if pos >= 0 else ""
    h2 = clean(between(head_block, "<h2>", "</h2>")) or "Why it matters"
    p2 = re.search(r"<p>(.*?)</p>", head_block, re.S)
    why = clean(p2.group(1)) if p2 else ""
    cards = [(clean(a), clean(b)) for a, b in re.findall(r'<article class="card"><h3>(.*?)</h3><p>(.*?)</p></article>', s, re.S)]
    checks = [clean(x) for x in re.findall(r"<p>(.*?)</p>", between(s, '<div class="check-grid">', "</div>"), re.S)]
    cta_block = between(s, '<section class="cta">', "</section>")
    cta_h2 = clean(between(cta_block, "<h2>", "</h2>"))
    cta_p = clean(between(cta_block, "<p>", "</p>"))
    return dict(eyebrow=eyebrow, h1=h1, intro=intro, calls=calls, h2=h2, why=why,
                cards=cards, checks=checks, cta_h2=cta_h2, cta_p=cta_p)


def industry_page(d, slug, active_home=False):
    calls = "\n".join(
        f'            <li class="flex items-start gap-3 border-b border-white/10 py-3 last:border-0"><span class="mt-2 size-1 shrink-0 bg-signal-lift" aria-hidden="true"></span><span>{html.escape(c)}</span></li>'
        for c in d["calls"]
    )
    cards = "\n".join(
        f'''            <div class="border-t border-line pt-5">
              <h3 class="font-display text-lg font-semibold tracking-[-0.02em]">{html.escape(t)}</h3>
              <p class="mt-2 text-sm leading-relaxed text-ink-soft">{html.escape(b)}</p>
            </div>''' for t, b in d["cards"]
    )
    checks = "\n".join(
        f'''            <li class="flex items-start gap-3 border-b border-line py-3.5 text-sm text-ink-soft">{CHECK}<span>{html.escape(c)}</span></li>''' for c in d["checks"]
    )
    body = f'''    <section class="grain relative overflow-hidden bg-ink text-white">
      <div class="pointer-events-none absolute inset-0 bg-[radial-gradient(110%_80%_at_10%_-10%,rgba(196,67,42,.16),transparent_60%)]" aria-hidden="true"></div>
      <div class="wrap relative grid gap-12 py-14 lg:grid-cols-[1.1fr_.9fr] lg:py-18">
        <div class="enter">
          <p class="eyebrow-dark"><span class="eyebrow-rule"></span>{html.escape(d["eyebrow"])}</p>
          <h1 class="display mt-6 text-[clamp(2.3rem,4.6vw,3.8rem)]">{html.escape(d["h1"])}</h1>
          <p class="mt-6 max-w-xl text-[17px] leading-[1.65] text-white/75">{html.escape(d["intro"])}</p>
          <div class="mt-8 flex flex-wrap items-center gap-6">
            <a href="{CAL}" class="btn-signal">Book a free demo {ARROW}</a>
            <a href="/#call" class="link-dark py-2">Hear a real call <span aria-hidden="true">↓</span></a>
          </div>
        </div>
        <div class="enter border border-white/15 bg-[#16222e] p-6 sm:p-7" style="--d:140ms">
          <p class="label text-signal-lift">Common calls Candibly handles</p>
          <ul class="mt-4 font-mono text-sm text-white/80">
{calls}
          </ul>
        </div>
      </div>
    </section>

    <section class="wrap py-16 lg:py-20">
      <div class="grid gap-10 lg:grid-cols-[1fr_1fr] lg:gap-20">
        <div class="lg:sticky lg:top-24 lg:self-start">
          <p class="eyebrow"><span class="eyebrow-rule"></span>Why it matters</p>
          <h2 class="display mt-5 text-[clamp(1.9rem,3vw,2.6rem)]">{html.escape(d["h2"])}</h2>
        </div>
        <div>
          <p class="text-lg leading-[1.65] text-ink-soft">{html.escape(d["why"])}</p>
          <div class="mt-10 grid gap-8 sm:grid-cols-2">
{cards}
          </div>
        </div>
      </div>
    </section>

    <section class="border-y border-line bg-mist">
      <div class="wrap grid gap-10 py-16 lg:grid-cols-2 lg:gap-20 lg:py-20">
        <div>
          <p class="eyebrow"><span class="eyebrow-rule"></span>Workflows</p>
          <h2 class="display mt-5 text-[clamp(1.9rem,3vw,2.6rem)]">Trained on the jobs you actually get.</h2>
          <p class="mt-5 max-w-md leading-relaxed text-ink-soft">Tell us your service area, services, emergency policy and handoff rules. Candibly follows them on every call.</p>
        </div>
        <ul class="border-t border-line">
{checks}
        </ul>
      </div>
    </section>

    <section class="grain relative overflow-hidden bg-signal text-white">
      <div class="wrap relative flex flex-wrap items-center justify-between gap-8 py-14 lg:py-16">
        <div class="max-w-2xl">
          <h2 class="display text-[clamp(1.8rem,3.4vw,3rem)]">{html.escape(d["cta_h2"])}</h2>
          <p class="mt-3 text-white/85">{html.escape(d["cta_p"])}</p>
        </div>
        <a href="{CAL}" class="btn-light">Schedule a demo {ARROW}</a>
      </div>
    </section>'''
    return shell(
        body,
        f'AI Receptionist for {d["eyebrow"]} | Candibly',
        d["intro"][:155],
        f'/industries/{slug}',
        "industries" if not active_home else "home",
    )


INDUSTRIES = {
    "roofing.html": "Roofing Companies",
    "hvac.html": "HVAC Companies",
    "plumbing.html": "Plumbing Companies",
    "electrical.html": "Electrical Contractors",
    "landscaping.html": "Landscaping Companies",
    "auto-detailing.html": "Auto Detailing Shops",
}

# ---------------------------------------------------------------- blog pages

BLOG_INDEX = f'''    <section class="wrap py-14 lg:py-18">
      <p class="eyebrow"><span class="eyebrow-rule"></span>Candibly insights</p>
      <h1 class="display mt-6 max-w-3xl text-[clamp(2.2rem,4.4vw,3.4rem)]">Notes on calls, lead conversion and the trades.</h1>
      <p class="mt-5 max-w-xl text-[17px] leading-[1.65] text-ink-soft">Practical reading for HVAC, plumbing, electrical and other home service teams trying to stop losing work to voicemail.</p>

      <article class="group mt-12 grid gap-8 border-t border-line pt-9 lg:grid-cols-[1fr_.7fr] lg:gap-16">
        <div>
          <div class="flex flex-wrap items-center gap-x-5 gap-y-2 font-mono text-[11px] uppercase tracking-[0.14em] text-ink-mute">
            <span class="text-signal-deep">Featured</span><span>March 2026</span><span>8 min read</span>
          </div>
          <h2 class="mt-5 font-display text-2xl font-semibold leading-tight tracking-[-0.03em] transition-colors group-hover:text-signal-deep sm:text-3xl">
            <a href="/blog-silent-revolution.html">The silent revolution: AI receptionists for small service businesses</a>
          </h2>
          <p class="mt-4 max-w-xl leading-relaxed text-ink-soft">Why always-on call answering is moving from a luxury to a basic expectation, and what it changes for a small crew that can't miss a job.</p>
          <a href="/blog-silent-revolution.html" class="link mt-7 text-ink">Read article {ARROW}</a>
        </div>
        <div class="flex aspect-[4/3] flex-col justify-between overflow-hidden bg-steel p-7 text-white">
          <p class="label text-signal-lift">From the article</p>
          <p class="font-display text-xl font-semibold leading-snug tracking-[-0.025em] sm:text-2xl">"For a small business, a missed call is a missed invoice."</p>
          <div class="flex items-end gap-1" aria-hidden="true">
            <span class="h-4 w-1.5 bg-white/25"></span><span class="h-9 w-1.5 bg-white/25"></span><span class="h-6 w-1.5 bg-white/25"></span><span class="h-14 w-1.5 bg-signal-lift"></span><span class="h-8 w-1.5 bg-white/25"></span><span class="h-12 w-1.5 bg-white/25"></span><span class="h-5 w-1.5 bg-white/25"></span><span class="h-10 w-1.5 bg-white/25"></span>
          </div>
        </div>
      </article>
    </section>'''


def blog_article():
    s = source_text("blog-silent-revolution.html")
    raw = between(s, '<article class="article-content">', "</article>")
    raw = re.sub(r'<p class="text-muted mb-4">.*?</p>', "", raw, flags=re.S)
    raw = raw.replace(
        "Statistics show that nearly <strong>80% of callers</strong> who reach a voicemail will not call back, often turning to a competitor instead.",
        "Callers who reach a voicemail usually hang up and dial the next contractor instead.",
    )
    raw = raw.replace(
        "Hiring a full-time receptionist in 2026 can cost between <strong>$35,000 and $45,000</strong> annually, plus benefits and training.",
        "A full-time receptionist carries salary, benefits and training costs.",
    )
    raw = raw.replace("starting as low as <strong>$25 to $200 per month</strong>", "for a fraction of that cost")
    raw = raw.replace(' class="btn btn-red btn-sm"', "")
    raw = raw.replace(' class="table table-bordered mt-3"', "")
    raw = raw.replace(' class="mt-5"', "")
    title = clean(between(s, '<h1 class="article-title">', "</h1>"))
    body = f'''    <section class="grain relative overflow-hidden bg-ink text-white">
      <div class="wrap relative py-14 lg:py-18">
        <p class="eyebrow-dark"><span class="eyebrow-rule"></span>Featured article</p>
        <h1 class="display mt-6 max-w-4xl text-[clamp(2rem,4vw,3.4rem)]">{html.escape(title)}</h1>
        <p class="mt-5 font-mono text-[11px] uppercase tracking-[0.14em] text-white/60">March 2026 · 8 min read</p>
      </div>
    </section>
    <article class="wrap doc py-14 lg:py-18">
      <p class="muted"><a href="/blog.html">← Back to all articles</a></p>
      {raw}
      <div class="mt-14 flex flex-wrap items-center gap-6 border-t border-line pt-9">
        <a href="{CAL}" class="btn-signal">Book a free demo {ARROW}</a>
        <a href="/blog.html" class="link-quiet">All articles</a>
      </div>
    </article>'''
    return shell(body, f"{title} | Candibly", "Why AI receptionists are becoming standard for small home service businesses.", "/blog-silent-revolution.html", "blog")


# ---------------------------------------------------------------- legal pages

LEGAL = {
    "privacy.html": ("Privacy Policy", "Privacy Policy for Candibly, the AI receptionist for US home service businesses."),
    "terms.html": ("Terms of Service", "Terms of service for the Candibly AI receptionist platform."),
    "security.html": ("Security", "How Candibly handles call data and customer information."),
}


def doc_from_fragment(fragment):
    out = []
    pattern = re.compile(r"<(h1|h3|p|ul)\b([^>]*)>(.*?)</\1>", re.S)
    for m in pattern.finditer(fragment):
        tag, attrs, inner = m.groups()
        if tag == "ul":
            items = "".join(f"<li>{x}</li>" for x in re.findall(r"<li>(.*?)</li>", inner, re.S))
            out.append(f"<ul>{items}</ul>")
        elif tag == "p" and "text-muted" in attrs:
            out.append(f'<p class="muted">{inner}</p>')
        elif tag == "p" and not clean(inner):
            continue
        else:
            out.append(f"<{tag}>{inner}</{tag}>")
    return "\n      ".join(out)


def legal_page(path, title, desc):
    s = source_text(path)
    fragment = between(s, "<main", "</main>")
    fragment = fragment[fragment.find(">") + 1:]
    content = doc_from_fragment(fragment)
    date = clean(between(s, "Effective date:", "</p>"))
    date_line = f'        <p class="mt-4 font-mono text-[11px] uppercase tracking-[0.14em] text-ink-mute">Last updated · {html.escape(date)}</p>' if date else ""
    body = f'''    <section class="border-b border-line bg-mist">
      <div class="wrap py-12 lg:py-14">
        <p class="eyebrow"><span class="eyebrow-rule"></span>Legal</p>
{date_line}
      </div>
    </section>
    <article class="wrap doc py-14 lg:py-18">
      {content}
      <div class="mt-14 flex flex-wrap items-center gap-6 border-t border-line pt-9">
        <a href="/" class="link-quiet">Back to home</a>
        <a href="{CAL}" class="link">Book a demo {ARROW}</a>
      </div>
    </article>'''
    return shell(body, f"{title} | Candibly", desc, f"/{path}")


NOT_FOUND = f'''    <section class="wrap py-24 text-center sm:py-32">
      <p class="label text-signal-deep">404 · No answer</p>
      <h1 class="display mx-auto mt-6 max-w-2xl text-[clamp(2.4rem,5vw,4rem)]">That page isn't picking up.</h1>
      <p class="mx-auto mt-5 max-w-md leading-relaxed text-ink-soft">The link may be old, or the page may have moved. The front desk is still open.</p>
      <div class="mt-9 flex flex-wrap justify-center gap-3">
        <a href="/" class="btn-signal">Go home {ARROW}</a>
        <a href="/blog.html" class="btn-outline">Read the blog</a>
      </div>
      <p class="mt-10 font-mono text-[11px] uppercase tracking-[0.14em] text-ink-mute">Or message us on <a href="{WA}" class="underline underline-offset-4 hover:text-ink">WhatsApp</a></p>
    </section>'''


def home_jsonld():
    import json as _json
    org = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "Candibly",
        "url": BASE,
        "logo": BASE + "/icon.png",
        "description": "AI receptionist for US home service teams. Answers every inbound call, qualifies the lead and books the job.",
        "areaServed": "US",
        "sameAs": [WA.split("?")[0].replace("wa.me/", "https://wa.me/")],
    }
    faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in FAQS
        ],
    }
    blocks = [org, faq]
    return "\n  ".join(
        '<script type="application/ld+json">' + _json.dumps(b, separators=(",", ":")) + "</script>"
        for b in blocks
    )


def main():
    write("index.html", shell(HOME, "Candibly | AI Receptionist for Home Service Teams",
                              "Candibly answers every inbound call 24/7, qualifies the lead and books the job. Built for US home service businesses.",
                              "/", "home", PLAYER_SCRIPT + "\n" + CALC_SCRIPT,
                              extra_head=home_jsonld()))
    for slug, eyebrow in INDUSTRIES.items():
        d = industry_data("industries/" + slug)
        if not d["eyebrow"]:
            d["eyebrow"] = eyebrow
        write("industries/" + slug, industry_page(d, slug))
    write("blog.html", shell(BLOG_INDEX, "Blog | Candibly",
                             "Insights on AI receptionists, call conversion and home service operations.", "/blog.html", "blog"))
    write("blog-silent-revolution.html", blog_article())
    for path, (title, desc) in LEGAL.items():
        write(path, legal_page(path, title, desc))
    write("404.html", shell(NOT_FOUND, "Page not found | Candibly", "That page isn't available.", "/404.html"))


if __name__ == "__main__":
    main()
