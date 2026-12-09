#!/usr/bin/env python3
"""Generate the Candibly static pages from one shared Tailwind design system."""

from pathlib import Path
import html
import re

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "tools" / "source"
BASE = "https://www.candibly.online"
CAL = "https://cal.com/aivox-agency/15min?overlayCalendar=true"
WA = "https://wa.me/923218835830?text=hey%2C%20can%20you%20tell%20me%20more%20about%20candibly%20%3F"

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..700'
    '&family=DM+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">'
)

MARK = '''<svg viewBox="0 0 32 32" class="size-8 shrink-0" aria-hidden="true">
      <g fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round">
        <path d="M4 13v6M9 9v14M14 5v22M19 10v12M24 7v18M29 13v6"/>
      </g>
    </svg>'''

ARROW = '''<svg viewBox="0 0 16 16" class="size-4" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">
        <path d="M2 8h11M9 4l4 4-4 4"/>
      </svg>'''

PLAY = '''<svg viewBox="0 0 16 16" class="ml-0.5 size-4" fill="currentColor" aria-hidden="true"><path d="M4 2.5v11l9-5.5z"/></svg>'''
PAUSE = '''<svg viewBox="0 0 16 16" class="size-4" fill="currentColor" aria-hidden="true"><path d="M4 3h3v10H4zM9 3h3v10H9z"/></svg>'''


def head(title, desc, path, og_desc=None):
    canonical = BASE + path
    return f'''  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <meta name="robots" content="index,follow">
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
  <link rel="stylesheet" href="/assets/tailwind.css">'''


def nav(active=""):
    items = [
        ("Home", "/" if active != "home" else "#main", "home"),
        ("Industries", "/#industries" if active != "home" else "#industries", "industries"),
        ("Blog", "/blog.html", "blog"),
        ("Security", "/security.html", "security"),
    ]
    links = "\n".join(
        f'        <a href="{href}" class="label transition-colors {"text-signal" if key == active else "text-ink/55 hover:text-ink"}">{name}</a>'
        for name, href, key in items
    )
    mobile = "\n".join(
        f'            <a href="{href}" class="block border-b border-line py-3 font-display text-lg {"text-signal" if key == active else "text-ink"}">{name}</a>'
        for name, href, key in items
    )
    return f'''<header class="sticky top-0 z-40 border-b border-line bg-paper/95 backdrop-blur">
  <div class="wrap flex h-[72px] items-center justify-between gap-6">
    <a href="/" aria-label="Candibly home" class="flex items-center gap-3 text-signal">
      {MARK}
      <span class="font-display text-[22px] font-bold tracking-[-0.05em] text-ink">candibly</span>
    </a>
    <nav class="hidden items-center gap-9 md:flex" aria-label="Main">
{links}
    </nav>
    <div class="flex items-center gap-2">
      <a href="{CAL}" class="btn-signal hidden px-4 py-2.5 text-xs sm:inline-flex">Book a demo {ARROW}</a>
      <details class="relative md:hidden">
        <summary class="flex size-11 cursor-pointer list-none items-center justify-center border border-line" aria-label="Open menu">
          <span class="space-y-1"><span class="block h-px w-5 bg-ink"></span><span class="block h-px w-5 bg-ink"></span><span class="block h-px w-5 bg-ink"></span></span>
        </summary>
        <div class="absolute right-0 top-12 w-56 border border-line bg-paper p-5 shadow-[0_18px_40px_-24px_rgba(17,24,32,.5)]">
{mobile}
          <a href="{CAL}" class="btn-signal mt-5 w-full text-xs">Book a demo</a>
        </div>
      </details>
    </div>
  </div>
</header>'''


FOOTER = f'''<footer class="bg-ink text-white">
  <div class="wrap grid gap-14 py-16 md:grid-cols-[1.3fr_1fr] lg:py-20">
    <div>
      <a href="/" aria-label="Candibly home" class="inline-flex items-center gap-3 text-signal">
        {MARK}
        <span class="font-display text-[22px] font-bold tracking-[-0.05em] text-white">candibly</span>
      </a>
      <p class="mt-6 max-w-sm text-white/55">An AI receptionist for US home service teams. Every call answered, qualified, and booked — nights and weekends included.</p>
      <div class="mt-8 flex flex-wrap items-center gap-x-7 gap-y-3">
        <a href="{CAL}" class="text-link text-white">Book a demo {ARROW}</a>
        <a href="{WA}" class="text-link text-white">Message on WhatsApp {ARROW}</a>
      </div>
    </div>
    <div class="grid grid-cols-2 gap-8">
      <div>
        <p class="label mb-5 text-signal">Product</p>
        <ul class="space-y-3 text-sm text-white/55">
          <li><a class="transition-colors hover:text-white" href="/#how">How it works</a></li>
          <li><a class="transition-colors hover:text-white" href="/#call">Hear a real call</a></li>
          <li><a class="transition-colors hover:text-white" href="/#intake">Call intake</a></li>
          <li><a class="transition-colors hover:text-white" href="/#industries">Industries</a></li>
        </ul>
      </div>
      <div>
        <p class="label mb-5 text-signal">Company</p>
        <ul class="space-y-3 text-sm text-white/55">
          <li><a class="transition-colors hover:text-white" href="/blog.html">Blog</a></li>
          <li><a class="transition-colors hover:text-white" href="/security.html">Security</a></li>
          <li><a class="transition-colors hover:text-white" href="/privacy.html">Privacy</a></li>
          <li><a class="transition-colors hover:text-white" href="/terms.html">Terms</a></li>
        </ul>
      </div>
    </div>
  </div>
  <div class="wrap flex flex-wrap items-center justify-between gap-4 border-t border-white/10 py-6">
    <p class="label text-white/35">© 2026 Candibly. Built for the trades.</p>
    <a href="#main" class="label text-white/35 transition-colors hover:text-white">Back to top ↑</a>
  </div>
</footer>'''


def shell(body, title, desc, path, active="", scripts=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
{head(title, desc, path)}
</head>
<body>
  <a href="#main" class="skip-link">Skip to content</a>
{nav(active)}
  <main id="main">
{body}
  </main>
{FOOTER}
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
    f'          <span class="wv h-[{h}px] w-[3px] shrink-0 rounded-full bg-white/25 transition-colors duration-150"></span>'
    for h in BARS
)

PLAYER_SCRIPT = '''  <script>
    (function () {
      const audio = new Audio('/static/appointment-booking-recording.mp3');
      audio.preload = 'metadata';
      const button = document.getElementById('play');
      const fill = document.getElementById('track-fill');
      const now = document.getElementById('now');
      const duration = document.getElementById('dur');
      const bars = [...document.querySelectorAll('.wv')];
      const playIcon = ''' + repr(PLAY) + ''';
      const pauseIcon = ''' + repr(PAUSE) + ''';
      const fmt = (s) => {
        if (!Number.isFinite(s) || s < 0) return '0:00';
        const n = Math.floor(s);
        return Math.floor(n / 60) + ':' + String(n % 60).padStart(2, '0');
      };
      audio.addEventListener('loadedmetadata', () => { duration.textContent = fmt(audio.duration); });
      audio.addEventListener('timeupdate', () => {
        fill.style.width = (audio.duration ? (audio.currentTime / audio.duration) * 100 : 0) + '%';
        now.textContent = fmt(audio.currentTime);
      });
      audio.addEventListener('play', () => {
        button.innerHTML = pauseIcon;
        bars.forEach((b, i) => { if (i % 3 === 0) b.classList.add('bg-signal'); });
      });
      audio.addEventListener('pause', () => {
        button.innerHTML = playIcon;
        bars.forEach((b) => b.classList.remove('bg-signal'));
      });
      audio.addEventListener('ended', () => {
        fill.style.width = '0%';
        now.textContent = '0:00';
        button.innerHTML = playIcon;
        bars.forEach((b) => b.classList.remove('bg-signal'));
      });
      button.addEventListener('click', () => {
        if (audio.paused) { audio.play().catch(() => {}); } else { audio.pause(); }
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
    f'''          <a href="/industries/{slug}" class="group bg-paper p-8 transition-colors duration-200 hover:bg-white">
            <div class="flex items-start justify-between gap-4">
              <h3 class="font-display text-xl font-semibold tracking-[-0.03em]">{name}</h3>
              <span class="text-signal transition-transform duration-200 group-hover:translate-x-1" aria-hidden="true">→</span>
            </div>
            <p class="mt-3 text-sm leading-relaxed text-ink/55">{desc}</p>
          </a>'''
    for name, slug, desc in INDUSTRY_HOME_DATA
)

FAQS = [
    ("Do I need to change my phone number?", "No. Keep your number and forward the calls you miss — after hours, peak times, or overflow. Setup is usually done within 24–48 hours."),
    ("Will callers know it's an AI?", "It answers like a trained dispatcher: clear, polite, and brief. You can hear a real booking call above before deciding."),
    ("We already have a receptionist.", "Good. Candibly covers the calls she can't take — nights, weekends, and the busy stretch when everyone's on a job."),
    ("What about emergencies?", "You set the rules. Urgent calls can be routed to your on-call tech instead of being booked as a routine visit."),
    ("Does it work with our CRM?", "Candibly connects to common CRMs, calendars and field-service tools including ServiceTitan, Jobber, HubSpot and Salesforce."),
    ("Is there a contract?", "No. Month-to-month, no setup fee, cancel anytime."),
]
FAQS_HTML = "\n".join(
    f'''          <details class="group border-b border-line">
            <summary class="flex cursor-pointer list-none items-center justify-between gap-6 py-6 font-display text-lg font-semibold tracking-[-0.02em] marker:hidden">
              {q}
              <span class="font-mono text-xl text-signal transition-transform duration-200 group-open:rotate-45" aria-hidden="true">+</span>
            </summary>
            <p class="max-w-2xl pb-6 leading-relaxed text-ink/55">{a}</p>
          </details>'''
    for q, a in FAQS
)
HOME = f'''    <section class="grain relative overflow-hidden bg-ink text-white">
      <div class="wrap grid items-center gap-16 py-20 lg:grid-cols-[1.05fr_.95fr] lg:py-28">
        <div>
          <p class="label mb-8 flex items-center gap-3 text-signal"><span class="h-px w-8 bg-signal"></span> Built for US home service teams</p>
          <h1 class="font-display text-[clamp(3rem,7.6vw,6.1rem)] font-semibold leading-[0.93] tracking-[-0.055em] text-balance">
            Your phone rings.<br>Nobody answers.<br><span class="text-signal">That's a job gone.</span>
          </h1>
          <p class="mt-8 max-w-xl text-lg leading-relaxed text-white/60">Candibly picks up every inbound call, finds out what the customer needs, and books the appointment before they dial the next contractor.</p>
          <div class="mt-10 flex flex-wrap items-center gap-x-8 gap-y-4">
            <a href="{CAL}" class="btn-signal">Book a free demo {ARROW}</a>
            <a href="#call" class="text-link text-white">Hear a real booking call <span aria-hidden="true">↓</span></a>
          </div>
          <p class="label mt-12 text-white/35">No contracts · No setup fees · Cancel anytime</p>
        </div>

        <div id="call" class="relative scroll-mt-24">
          <div class="absolute -inset-4 bg-signal/10 blur-3xl"></div>
          <div class="relative border border-white/15 bg-[#19242f] p-6 sm:p-8">
            <div class="flex items-center justify-between">
              <span class="label text-signal">Real call · appointment booking</span>
              <span class="label text-white/40">01:31</span>
            </div>
            <div class="mt-8 flex items-center gap-4 border-b border-white/10 pb-7">
              <div class="grid size-12 place-items-center bg-signal/15 font-display text-lg font-semibold text-signal">C</div>
              <div>
                <p class="font-display text-lg font-semibold">Candibly AI Receptionist</p>
                <p class="text-sm text-white/45">Answering, qualifying, booking</p>
              </div>
              <span class="ml-auto flex items-center gap-2 label text-white/45"><span class="size-1.5 rounded-full bg-signal"></span> Live</span>
            </div>
            <div class="flex h-14 items-center gap-[3px] overflow-hidden py-4" aria-hidden="true">
{WAVES}
            </div>
            <div class="mt-4 flex items-center gap-4">
              <button id="play" type="button" aria-label="Play the booking call recording" class="grid size-12 shrink-0 place-items-center rounded-full bg-signal text-white transition duration-200 hover:scale-105 active:scale-95">{PLAY}</button>
              <div class="flex-1">
                <div class="h-px w-full bg-white/15"><div id="track-fill" class="h-px w-0 bg-signal transition-[width] duration-100"></div></div>
                <div class="mt-3 flex justify-between label text-white/40"><span id="now">0:00</span><span id="dur">1:31</span></div>
              </div>
            </div>
            <p class="mt-7 border-t border-white/10 pt-5 text-xs leading-relaxed text-white/40">Recorded call. Customer details removed.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="border-y border-line bg-mist">
      <div class="wrap grid gap-px bg-line sm:grid-cols-3">
        <div class="bg-paper px-6 py-11 sm:px-8">
          <span class="label text-signal">01 / Nights</span>
          <h2 class="mt-5 font-display text-2xl font-semibold tracking-[-0.03em]">The office is closed. The phone isn't.</h2>
          <p class="mt-3 text-sm leading-relaxed text-ink/55">Emergency calls don't wait for business hours.</p>
        </div>
        <div class="bg-paper px-6 py-11 sm:px-8">
          <span class="label text-signal">02 / Peak hours</span>
          <h2 class="mt-5 font-display text-2xl font-semibold tracking-[-0.03em]">Your crew is on a job. The line keeps ringing.</h2>
          <p class="mt-3 text-sm leading-relaxed text-ink/55">Candibly covers the gap without another hire.</p>
        </div>
        <div class="bg-paper px-6 py-11 sm:px-8">
          <span class="label text-signal">03 / Voicemail</span>
          <h2 class="mt-5 font-display text-2xl font-semibold tracking-[-0.03em]">A message is not a booked job.</h2>
          <p class="mt-3 text-sm leading-relaxed text-ink/55">Callers usually hang up and dial someone else.</p>
        </div>
      </div>
    </section>

    <section id="how" class="wrap scroll-mt-24 py-24 lg:py-32">
      <div class="grid gap-14 lg:grid-cols-[.75fr_1.25fr] lg:gap-24">
        <div>
          <p class="label text-signal">How it works</p>
          <h2 class="mt-6 font-display text-4xl font-semibold leading-[1.02] tracking-[-0.045em] sm:text-5xl">From ring to booked job.</h2>
          <p class="mt-6 max-w-sm leading-relaxed text-ink/55">One number. Three steps. Nothing for your team to operate.</p>
        </div>
        <ol class="border-t border-line">
          <li class="grid gap-4 border-b border-line py-9 sm:grid-cols-[auto_1fr] sm:gap-10">
            <span class="label pt-2 text-signal">01</span>
            <div>
              <h3 class="font-display text-2xl font-semibold tracking-[-0.03em]">Candibly answers</h3>
              <p class="mt-3 max-w-xl leading-relaxed text-ink/55">Every inbound call, day and night, including weekends and holidays. No voicemail, no busy signal.</p>
            </div>
          </li>
          <li class="grid gap-4 border-b border-line py-9 sm:grid-cols-[auto_1fr] sm:gap-10">
            <span class="label pt-2 text-signal">02</span>
            <div>
              <h3 class="font-display text-2xl font-semibold tracking-[-0.03em]">It qualifies and schedules</h3>
              <p class="mt-3 max-w-xl leading-relaxed text-ink/55">Name, address, job type, urgency and a preferred time — then the appointment goes straight onto your calendar.</p>
            </div>
          </li>
          <li class="grid gap-4 border-b border-line py-9 sm:grid-cols-[auto_1fr] sm:gap-10">
            <span class="label pt-2 text-signal">03</span>
            <div>
              <h3 class="font-display text-2xl font-semibold tracking-[-0.03em]">Your team gets the record</h3>
              <p class="mt-3 max-w-xl leading-relaxed text-ink/55">An SMS with the details and a structured record synced to your CRM. Nothing to re-type.</p>
            </div>
          </li>
        </ol>
      </div>
    </section>

    <section id="intake" class="grain relative scroll-mt-24 overflow-hidden bg-steel text-white">
      <div class="wrap grid items-center gap-14 py-24 lg:grid-cols-2 lg:py-28">
        <div>
          <p class="label text-signal">Structured intake</p>
          <h2 class="mt-6 font-display text-4xl font-semibold leading-[1.02] tracking-[-0.045em] sm:text-5xl">Every call, dispatch-ready.</h2>
          <p class="mt-6 max-w-md leading-relaxed text-white/60">The same fields on every call, in the same order. Your team sees what they need before the job, not after a game of phone tag.</p>
          <p class="label mt-10 text-white/35">Illustrative record · field names shown</p>
        </div>
        <div class="relative border border-white/15 bg-ink/60 p-6 sm:p-8">
          <div class="flex items-center justify-between border-b border-white/10 pb-5">
            <span class="label text-signal">Call record</span>
            <span class="label text-white/40">19:42 · after hours</span>
          </div>
          <dl class="divide-y divide-white/10 font-mono text-sm">
            <div class="grid grid-cols-[auto_1fr] gap-6 py-4"><dt class="text-white/35">Caller</dt><dd class="text-right text-white/80">— — —</dd></div>
            <div class="grid grid-cols-[auto_1fr] gap-6 py-4"><dt class="text-white/35">Service address</dt><dd class="text-right text-white/80">— — —</dd></div>
            <div class="grid grid-cols-[auto_1fr] gap-6 py-4"><dt class="text-white/35">Job type</dt><dd class="text-right text-white/80">— — —</dd></div>
            <div class="grid grid-cols-[auto_1fr] gap-6 py-4"><dt class="text-white/35">Urgency</dt><dd class="text-right text-white/80">— — —</dd></div>
            <div class="grid grid-cols-[auto_1fr] gap-6 py-4"><dt class="text-white/35">Preferred time</dt><dd class="text-right text-white/80">— — —</dd></div>
            <div class="grid grid-cols-[auto_1fr] gap-6 py-4"><dt class="text-white/35">Consent</dt><dd class="text-right text-white/80">— — —</dd></div>
          </dl>
        </div>
      </div>
    </section>

    <section class="wrap py-24 lg:py-28">
      <div class="flex flex-wrap items-end justify-between gap-8">
        <div>
          <p class="label text-signal">Integrations</p>
          <h2 class="mt-6 font-display text-4xl font-semibold tracking-[-0.045em] sm:text-5xl">Works where your team already works.</h2>
        </div>
        <p class="max-w-sm text-sm leading-relaxed text-ink/55">Calendar, CRM and field-service tools. No new system to learn.</p>
      </div>
      <div class="mt-14 grid grid-cols-2 items-center gap-x-8 gap-y-10 border-y border-line py-12 sm:grid-cols-3 lg:grid-cols-6">
        <img class="mx-auto h-9 w-auto grayscale transition duration-200 hover:grayscale-0" src="/static/images/apps/service-titan.png" alt="ServiceTitan" loading="lazy">
        <img class="mx-auto h-9 w-auto grayscale transition duration-200 hover:grayscale-0" src="/static/images/apps/jobber.jpeg" alt="Jobber" loading="lazy">
        <img class="mx-auto h-9 w-auto grayscale transition duration-200 hover:grayscale-0" src="/static/images/apps/hubspot.png" alt="HubSpot" loading="lazy">
        <img class="mx-auto h-9 w-auto grayscale transition duration-200 hover:grayscale-0" src="/static/images/apps/whatsapp.png" alt="WhatsApp" loading="lazy">
        <img class="mx-auto h-9 w-auto grayscale transition duration-200 hover:grayscale-0" src="/static/images/apps/6.png" alt="Salesforce" loading="lazy">
        <img class="mx-auto h-9 w-auto grayscale transition duration-200 hover:grayscale-0" src="/static/images/apps/calendly.png" alt="Calendly" loading="lazy">
      </div>
    </section>

    <section id="industries" class="border-t border-line bg-mist scroll-mt-24">
      <div class="wrap py-24 lg:py-28">
        <div class="flex flex-wrap items-end justify-between gap-8">
          <div>
            <p class="label text-signal">Industries</p>
            <h2 class="mt-6 font-display text-4xl font-semibold tracking-[-0.045em] sm:text-5xl">Built around your trade.</h2>
          </div>
          <p class="max-w-sm text-sm leading-relaxed text-ink/55">Different calls, different urgency. Candibly is trained for the work you actually do.</p>
        </div>
        <div class="mt-14 grid gap-px bg-line sm:grid-cols-2 lg:grid-cols-3">
{INDUSTRY_HOME}
        </div>
      </div>
    </section>

    <section class="wrap py-24 lg:py-28">
      <div class="grid gap-12 lg:grid-cols-[.75fr_1.25fr] lg:gap-24">
        <div>
          <p class="label text-signal">Questions</p>
          <h2 class="mt-6 font-display text-4xl font-semibold tracking-[-0.045em] sm:text-5xl">Before you hand over the phone.</h2>
        </div>
        <div class="border-t border-line">
{FAQS_HTML}
        </div>
      </div>
    </section>

    <section class="grain relative overflow-hidden bg-signal text-white">
      <div class="wrap grid items-center gap-10 py-20 lg:grid-cols-[1.2fr_.8fr] lg:py-24">
        <div>
          <p class="label text-white/70">Next call</p>
          <h2 class="mt-6 font-display text-4xl font-semibold tracking-[-0.05em] sm:text-6xl">Answer it before your competitor does.</h2>
        </div>
        <div class="flex flex-wrap gap-4 lg:justify-end">
          <a href="{CAL}" class="inline-flex items-center justify-center gap-2 bg-white px-6 py-4 text-sm font-semibold text-signal transition duration-200 hover:bg-paper active:translate-y-px">Book a free demo {ARROW}</a>
          <a href="{WA}" class="inline-flex items-center justify-center border border-white/60 px-6 py-4 text-sm font-semibold transition duration-200 hover:bg-white/10">WhatsApp</a>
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
        f'            <li class="border-b border-white/10 py-3 last:border-0">{html.escape(c)}</li>' for c in d["calls"]
    )
    cards = "\n".join(
        f'''            <div class="border-t border-line pt-6">
              <h3 class="font-display text-xl font-semibold tracking-[-0.03em]">{html.escape(t)}</h3>
              <p class="mt-3 text-sm leading-relaxed text-ink/55">{html.escape(b)}</p>
            </div>''' for t, b in d["cards"]
    )
    checks = "\n".join(
        f'            <li class="border-b border-line py-3 text-sm">{html.escape(c)}</li>' for c in d["checks"]
    )
    body = f'''    <section class="grain relative overflow-hidden bg-ink text-white">
      <div class="wrap grid gap-14 py-20 lg:grid-cols-[1.1fr_.9fr] lg:py-28">
        <div>
          <p class="label mb-8 text-signal">{html.escape(d["eyebrow"])}</p>
          <h1 class="font-display text-[clamp(2.6rem,6vw,4.8rem)] font-semibold leading-[0.97] tracking-[-0.05em] text-balance">{html.escape(d["h1"])}</h1>
          <p class="mt-8 max-w-xl text-lg leading-relaxed text-white/60">{html.escape(d["intro"])}</p>
          <div class="mt-10 flex flex-wrap items-center gap-6">
            <a href="{CAL}" class="btn-signal">Book a free demo {ARROW}</a>
            <a href="/#call" class="text-link text-white">Hear a real call <span aria-hidden="true">↓</span></a>
          </div>
        </div>
        <div class="border border-white/15 bg-[#19242f] p-7 sm:p-9">
          <p class="label text-signal">Common calls Candibly handles</p>
          <ul class="mt-6 font-mono text-sm text-white/75">
{calls}
          </ul>
        </div>
      </div>
    </section>

    <section class="wrap py-24 lg:py-28">
      <div class="grid gap-12 lg:grid-cols-[1fr_1fr] lg:gap-24">
        <div>
          <p class="label text-signal">Why it matters</p>
          <h2 class="mt-6 font-display text-4xl font-semibold leading-[1.03] tracking-[-0.045em] sm:text-5xl">{html.escape(d["h2"])}</h2>
        </div>
        <div>
          <p class="text-lg leading-relaxed text-ink/60">{html.escape(d["why"])}</p>
          <div class="mt-12 grid gap-10 sm:grid-cols-2">
{cards}
          </div>
        </div>
      </div>
    </section>

    <section class="border-y border-line bg-mist">
      <div class="wrap grid gap-12 py-24 lg:grid-cols-2 lg:py-28">
        <div>
          <p class="label text-signal">Workflows</p>
          <h2 class="mt-6 font-display text-4xl font-semibold tracking-[-0.045em] sm:text-5xl">Trained on the jobs you actually get.</h2>
          <p class="mt-6 max-w-md leading-relaxed text-ink/55">Tell us your service area, services, emergency policy and handoff rules. Candibly follows them on every call.</p>
        </div>
        <ul class="border-t border-line">
{checks}
        </ul>
      </div>
    </section>

    <section class="grain relative overflow-hidden bg-signal text-white">
      <div class="wrap flex flex-wrap items-center justify-between gap-10 py-20">
        <div class="max-w-2xl">
          <h2 class="font-display text-3xl font-semibold tracking-[-0.045em] sm:text-5xl">{html.escape(d["cta_h2"])}</h2>
          <p class="mt-4 text-white/75">{html.escape(d["cta_p"])}</p>
        </div>
        <a href="{CAL}" class="inline-flex items-center gap-2 bg-white px-6 py-4 text-sm font-semibold text-signal transition duration-200 hover:bg-paper active:translate-y-px">Schedule a demo {ARROW}</a>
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

BLOG_INDEX = f'''    <section class="wrap py-20 lg:py-28">
      <p class="label text-signal">Candibly insights</p>
      <h1 class="mt-6 max-w-3xl font-display text-5xl font-semibold leading-[1.02] tracking-[-0.05em] sm:text-6xl">Notes on calls, lead conversion and the trades.</h1>
      <p class="mt-6 max-w-xl text-lg leading-relaxed text-ink/55">Practical reading for HVAC, plumbing, electrical and other home service teams trying to stop losing work to voicemail.</p>

      <article class="group mt-16 grid gap-8 border-t border-line pt-10 lg:grid-cols-[1fr_.7fr] lg:gap-16">
        <div>
          <div class="flex flex-wrap items-center gap-x-5 gap-y-2 label text-ink/40">
            <span class="text-signal">Featured</span><span>March 2026</span><span>8 min read</span>
          </div>
          <h2 class="mt-6 font-display text-3xl font-semibold leading-tight tracking-[-0.04em] transition-colors group-hover:text-signal sm:text-4xl">
            <a href="/blog-silent-revolution.html">The silent revolution: AI receptionists for small service businesses</a>
          </h2>
          <p class="mt-5 max-w-xl leading-relaxed text-ink/55">Why always-on call answering is moving from a luxury to a basic expectation — and what it changes for a small crew that can't miss a job.</p>
          <a href="/blog-silent-revolution.html" class="text-link mt-8">Read article {ARROW}</a>
        </div>
        <div class="aspect-[4/3] overflow-hidden bg-steel p-8 text-white">
          <p class="label text-signal">From the article</p>
          <p class="mt-8 font-display text-2xl font-semibold leading-snug tracking-[-0.03em]">"For a small business, a missed call is a missed invoice."</p>
          <div class="mt-10 flex items-end gap-1" aria-hidden="true">
            <span class="h-4 w-2 bg-white/25"></span><span class="h-9 w-2 bg-white/25"></span><span class="h-6 w-2 bg-white/25"></span><span class="h-14 w-2 bg-signal"></span><span class="h-8 w-2 bg-white/25"></span><span class="h-12 w-2 bg-white/25"></span><span class="h-5 w-2 bg-white/25"></span><span class="h-10 w-2 bg-white/25"></span>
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
    title = clean(between(s, '<h1 class="article-title">', "</h1>"))
    body = f'''    <section class="grain relative overflow-hidden bg-ink text-white">
      <div class="wrap py-20 lg:py-24">
        <p class="label text-signal">Featured article · March 2026 · 8 min read</p>
        <h1 class="mt-7 max-w-4xl font-display text-4xl font-semibold leading-[1.05] tracking-[-0.05em] sm:text-6xl">{html.escape(title)}</h1>
      </div>
    </section>
    <article class="wrap doc py-16 lg:py-24">
      <p class="muted"><a href="/blog.html">← Back to all articles</a></p>
      {raw}
      <div class="mt-16 flex flex-wrap gap-5 border-t border-line pt-10">
        <a href="{CAL}" class="btn-signal">Book a free demo {ARROW}</a>
        <a href="/blog.html" class="text-link">All articles</a>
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
    date_line = f'        <p class="mt-5 max-w-2xl text-sm leading-relaxed text-ink/55">Last updated · {html.escape(date)}</p>' if date else ""
    body = f'''    <section class="border-b border-line bg-mist">
      <div class="wrap py-14 lg:py-20">
        <p class="label text-signal">Legal</p>
{date_line}
      </div>
    </section>
    <article class="wrap doc py-16 lg:py-24">
      {content}
      <div class="mt-16 flex flex-wrap gap-6 border-t border-line pt-10">
        <a href="/" class="text-link">Back to home</a>
        <a href="{CAL}" class="text-link">Book a demo {ARROW}</a>
      </div>
    </article>'''
    return shell(body, f"{title} | Candibly", desc, f"/{path}")


NOT_FOUND = f'''    <section class="wrap py-28 text-center">
      <p class="label text-signal">404 · No answer</p>
      <h1 class="mt-7 font-display text-5xl font-semibold tracking-[-0.05em] sm:text-7xl">That page isn't picking up.</h1>
      <p class="mx-auto mt-6 max-w-md leading-relaxed text-ink/55">The link may be old, or the page may have moved. The front desk is still open.</p>
      <div class="mt-10 flex flex-wrap justify-center gap-4">
        <a href="/" class="btn-signal">Go home {ARROW}</a>
        <a href="/blog.html" class="btn-outline">Read the blog</a>
      </div>
    </section>'''


def main():
    write("index.html", shell(HOME, "Candibly | AI Receptionist for Home Service Teams",
                              "Candibly answers every inbound call 24/7, qualifies the lead and books the job — built for US home service businesses.", "/", "home", PLAYER_SCRIPT))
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
