#!/usr/bin/env python3
"""Generate the Candibly static pages from one shared Tailwind design system."""

import html
import re

from layout import (
    ARROW, BASE, CAL, CHECK, FOOTER_LINE, LIVE, OG_IMAGE, ORG_ID, PAUSE, PHONE, PLAY,
    ROOT, UPDATED, WA, faq_list, faq_schema, phone_label, shell, write, write_sitemap,
)
from trades import TRADES, TRADES_UPDATED
from compare import COMPARE_CARDS, COMPARE_PAGES, COMPARE_UPDATED
from guides import GUIDE_CARDS, GUIDES, GUIDES_UPDATED

SOURCE = ROOT / "tools" / "source"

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
    ("03 / Voicemail", "A message is not a booked job.", "Voicemail can't ask what broke, check the calendar or set a time."),
]
PROBLEMS_HTML = "\n".join(
    f'''        <article class="reveal group relative bg-paper px-6 py-8 transition-colors duration-300 hover:bg-paper-2 sm:px-7">
          <span class="absolute inset-x-0 top-0 h-px origin-left scale-x-0 bg-signal transition-transform duration-300 group-hover:scale-x-100" aria-hidden="true"></span>
          <p class="label text-signal-deep">{tag}</p>
          <h3 class="mt-3.5 max-w-[16ch] font-display text-xl font-semibold leading-[1.15] tracking-[-0.025em]">{title}</h3>
          <p class="mt-2.5 text-sm leading-relaxed text-ink-mute">{body}</p>
        </article>'''
    for tag, title, body in PROBLEMS
)

STEPS = [
    ("01", "Candibly answers", "Every inbound call, day and night, including weekends and holidays. No voicemail, no busy signal."),
    ("02", "It qualifies and schedules", "Name, address, job type, urgency and a preferred time, then the appointment goes straight onto your calendar."),
    ("03", "Your team gets the details", "When the call ends, your dispatcher gets a text with the caller's name, address, job and preferred time."),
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

LINK = 'class="font-medium text-signal-deep underline decoration-signal/40 underline-offset-4 hover:decoration-signal"'
FAQS = [
    ("How much does Candibly cost?", "You pay month to month. There is no setup fee and no contract. We don't list prices on this page yet, so book a demo or message us on WhatsApp and we'll give you a price for your call volume."),
    ("How long does setup take?", "Usually 24 to 48 hours. You tell us your services, service area, hours, emergency policy and handoff rules, and Candibly follows them on every call."),
    ("Do I need to change my phone number?", "No. You keep your number and forward calls to Candibly. Most shops start with the calls they miss: after hours, at peak times, or when the line is busy."),
    ("Will callers know it's an AI?", "Some will, some won't. Play the recorded call on this page and judge how it sounds. If you want callers told at the start that they're speaking with an AI, ask us about the greeting on the demo."),
    ("Can it handle accents and noisy lines?", "Wind, road noise and a weak signal make any call harder, for a person or an AI. No system catches every word. Before you decide, listen to the recorded call on this page, and ask us on the demo to try the kind of calls you get."),
    ("What happens with emergency calls?", "You set the rules. Urgent calls can be routed to your on-call tech instead of being booked as a routine visit."),
    ("What happens when the AI can't help?", "You choose the handoff rules during setup, including who gets urgent calls. For the rest, your dispatcher gets a text with the caller's details when the call ends, so a person can call back."),
    ("Are calls recorded, and do callers have to agree?", f'Candibly keeps call records and transcripts to run the service. The rules on recording depend on where you and the caller are. <a {LINK} href="https://www.law.cornell.edu/uscode/text/18/2511">Federal law</a> generally allows it when one person on the call agrees. Some states go further: <a {LINK} href="https://codes.findlaw.com/ca/penal-code/pen-sect-632/">California</a> requires everyone on a confidential call to agree. Check the rules for your state before you go live, and ask us how consent is handled on your line.'),
    ("Does Candibly connect to my CRM?", "Not yet. After each call, your team gets a text with the caller's details. If you need them in your CRM or field-service tool, tell us which one you use when you book a demo."),
    ("What about spam calls?", f'Forwarding your number does not filter spam, so some will come through. Your phone company may offer call blocking or labeling that works before a call is forwarded. The <a {LINK} href="https://consumer.ftc.gov/articles/how-block-unwanted-calls-0">FTC explains the options</a>. Ask us on the demo how spam calls count toward your bill.'),
    ("We already have a receptionist. Do we need this?", "It can work alongside them. Candibly covers the calls they can't take: nights, weekends, and the busy stretch when everyone's on a job."),
    ("Can I cancel?", "Yes, at any time. Candibly is month to month, with no contract."),
]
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

HERO_PHONE = f'<a href="tel:{PHONE}" class="btn-ghost">Call the demo line {phone_label()}</a>\n            ' if PHONE else ""

HOME = f'''    <section class="grain relative overflow-hidden bg-ink text-white">
      <div class="pointer-events-none absolute inset-0 bg-[radial-gradient(115%_85%_at_12%_-10%,rgba(196,67,42,.18),transparent_58%)]" aria-hidden="true"></div>
      <div class="wrap relative grid items-start gap-12 py-14 lg:grid-cols-[1.05fr_.95fr] lg:gap-16 lg:py-20">
        <div class="enter">
          <p class="eyebrow-dark"><span class="eyebrow-rule"></span>Built for US home service teams</p>
          <h1 class="mt-6 font-display text-[clamp(1.35rem,2vw,1.75rem)] font-semibold leading-tight tracking-[-0.025em] text-white/90">AI receptionist for home service businesses</h1>
          <p class="display mt-4 text-[clamp(2.5rem,5.2vw,4.5rem)]">
            Your phone rings.<br>Nobody answers.<br><span class="accent text-signal-lift">That's a job gone.</span>
          </p>
          <p class="mt-6 max-w-lg text-[17px] leading-[1.65] text-white/75">Candibly picks up every inbound call, finds out what the customer needs, and books the appointment before they dial the next contractor.</p>
          <div class="mt-8 flex flex-wrap items-center gap-x-7 gap-y-4">
            <a href="{CAL}" class="btn-signal">Book a free demo {ARROW}</a>
            {HERO_PHONE}<a href="#call" class="link-dark py-2">Hear a real booking call <span aria-hidden="true">↓</span></a>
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

    <section id="what" class="scroll-mt-24 border-b border-line">
      <div class="wrap grid gap-6 py-14 lg:grid-cols-[.8fr_1.2fr] lg:gap-20 lg:py-16">
        <h2 class="display text-[clamp(2rem,3.1vw,2.8rem)]">What is Candibly?</h2>
        <p class="max-w-2xl text-lg leading-[1.65] text-ink-soft">Candibly is an AI receptionist for US home service businesses: roofing, HVAC, plumbing, electrical and landscaping companies, plus auto detailers. It answers your phone 24/7, asks callers what they need, books the visit on your calendar, and texts your dispatcher a summary.</p>
      </div>
    </section>

    <section class="border-b border-line bg-mist">
      <div class="wrap pb-8 pt-14 lg:pt-16">
        <h2 class="display text-[clamp(2rem,3.1vw,2.8rem)]">Why home service calls get missed</h2>
      </div>
      <div class="wrap grid gap-px bg-line sm:grid-cols-3">
{PROBLEMS_HTML}
      </div>
    </section>

    <section id="how" class="scroll-mt-24 border-b border-line">
      <div class="wrap grid gap-10 py-16 lg:grid-cols-[.8fr_1.2fr] lg:gap-20 lg:py-20">
        <div class="reveal lg:sticky lg:top-24 lg:self-start">
          <p class="eyebrow"><span class="eyebrow-rule"></span>How it works</p>
          <h2 class="display mt-5 text-[clamp(2rem,3.1vw,2.8rem)]">How Candibly answers and books a call</h2>
          <p class="mt-4 font-display text-xl font-semibold leading-snug tracking-[-0.025em] text-ink-soft">From ring to booked job.</p>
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
          <h2 class="display mt-5 text-[clamp(2rem,3.1vw,2.8rem)]">What the AI receptionist writes down</h2>
          <p class="mt-4 font-display text-xl font-semibold leading-snug tracking-[-0.025em] text-white/90">Every call, dispatch-ready.</p>
          <p class="mt-5 max-w-md leading-relaxed text-white/75">The same fields on every call, in the same order. Your team reads the sheet before the van pulls out, not after a game of phone tag.</p>
          <ul class="mt-7 space-y-3 text-sm text-white/75">
            <li class="flex items-start gap-3">{CHECK}<span>SMS to your dispatcher the moment the call ends.</span></li>
            <li class="flex items-start gap-3">{CHECK}<span>Name, address, job and preferred time, all in one message.</span></li>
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
            <span class="label text-white/60">Texted to dispatcher</span>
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
          <h2 class="display mt-5 text-[clamp(2rem,3.1vw,2.8rem)]">What a missed call costs a home service business</h2>
          <p class="mt-4 font-display text-xl font-semibold leading-snug tracking-[-0.025em] text-ink-soft">The calls you never hear about.</p>
          <p class="mt-5 max-w-md leading-relaxed text-ink-soft">A caller who hangs up without a message leaves nothing to follow up. Move the numbers to match your shop and see what a month of missed calls could add up to.</p>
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
            <p class="mt-3 text-xs leading-relaxed text-ink-mute">This counts every missed call as one job at your average value, so treat it as a ceiling. Some callers would not have booked, and some call back.</p>
          </div>

          <a href="{CAL}" class="btn-signal mt-7 w-full sm:w-auto">See it answer these {ARROW}</a>
        </div>
      </div>
    </section>

    <section id="industries" class="scroll-mt-24 border-y border-line bg-mist">
      <div class="wrap py-16 lg:py-20">
        <div class="flex flex-wrap items-end justify-between gap-8">
          <div class="max-w-3xl">
            <p class="eyebrow"><span class="eyebrow-rule"></span>Industries</p>
            <h2 class="display mt-5 text-[clamp(2rem,3.1vw,2.8rem)]">AI receptionist for roofing, HVAC, plumbing, electrical, landscaping and detailing</h2>
          <p class="mt-4 font-display text-xl font-semibold leading-snug tracking-[-0.025em] text-ink-soft">Built around your trade.</p>
          </div>
          <p class="max-w-sm text-sm leading-relaxed text-ink-soft">Different calls, different urgency. Candibly is trained for the work you actually do.</p>
        </div>
        <div class="reveal mt-10 grid gap-px bg-line sm:grid-cols-2 lg:grid-cols-3">
{INDUSTRY_HOME}
        </div>
      </div>
    </section>

    <section id="faq" class="wrap scroll-mt-24 py-16 lg:py-20">
      <div class="grid gap-10 lg:grid-cols-[.8fr_1.2fr] lg:gap-20">
        <div class="reveal lg:sticky lg:top-24 lg:self-start">
          <p class="eyebrow"><span class="eyebrow-rule"></span>Questions</p>
          <h2 class="display mt-5 text-[clamp(2rem,3.1vw,2.8rem)]">AI receptionist FAQ</h2>
          <p class="mt-4 font-display text-xl font-semibold leading-snug tracking-[-0.025em] text-ink-soft">Before you hand over the phone.</p>
          <p class="mt-5 max-w-xs text-sm leading-relaxed text-ink-soft">Still deciding? Send the question on WhatsApp and get a straight answer.</p>
          <a href="{WA}" class="link-quiet mt-3 py-2 text-signal-deep">Ask on WhatsApp {ARROW}</a>
        </div>
        <div class="reveal border-t border-line">
{faq_list(FAQS)}
        </div>
      </div>
    </section>

    <section class="grain relative overflow-hidden bg-signal text-white">
      <div class="wrap relative grid items-end gap-8 py-14 lg:grid-cols-[1.15fr_.85fr] lg:py-16">
        <div>
          <h2 class="label text-white/90">See the AI receptionist answer your next call</h2>
          <p class="display mt-4 text-[clamp(2rem,3.9vw,3.4rem)]">Answer it before your competitor <span class="accent">does.</span></p>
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


def related_links(slug):
    """The other five trades, plus the call library and pricing once they are live."""
    links = [(f'AI receptionist for {TRADES[s]["h1"].split(" for ")[1]}', f"/industries/{s}", desc)
             for _, s, desc in INDUSTRY_HOME_DATA if s != slug]
    if LIVE["calls"]:
        links.append(("Hear real calls", "/calls/", "Recorded calls with transcripts"))
    if LIVE["pricing"]:
        links.append(("Pricing", "/pricing.html", "Plans and what a minute costs"))
    return links


def industry_page(slug):
    d = TRADES[slug]
    jump = "\n".join(
        f'            <li class="border-b border-white/10 last:border-0"><a href="#call-{i}" class="flex items-start gap-3 py-3 transition-colors hover:text-white"><span class="mt-2 size-1 shrink-0 bg-signal-lift" aria-hidden="true"></span><span>{title}</span></a></li>'
        for i, (title, _) in enumerate(d["calls"], 1)
    )
    calls = "\n".join(
        f'''          <li id="call-{i}" class="grid scroll-mt-24 gap-2 border-b border-line py-6 sm:grid-cols-[3.5rem_1fr] sm:gap-6">
            <span class="label pt-1.5 text-ink-mute">0{i}</span>
            <div>
              <h3 class="font-display text-xl font-semibold tracking-[-0.025em]">{title}</h3>
              <p class="mt-2 max-w-xl leading-relaxed text-ink-soft">{text}</p>
            </div>
          </li>''' for i, (title, text) in enumerate(d["calls"], 1)
    )
    rows = "\n".join(
        f'''              <tr class="border-b border-line align-top last:border-0">
                <th scope="row" class="w-1/2 px-4 py-3.5 text-left font-semibold text-ink sm:px-5">{q}</th>
                <td class="px-4 py-3.5 text-ink-soft sm:px-5">{why}</td>
              </tr>''' for q, why in d["intake"]
    )

    def rules(items):
        return "\n".join(
            f'            <li class="flex items-start gap-3 border-b border-line py-3 text-ink-soft last:border-0">{CHECK}<span>{item}</span></li>'
            for item in items)

    season = "\n".join(f'          <p class="text-lg leading-[1.65] text-ink-soft">{p}</p>' for p in d["season"])
    message = "\n".join(
        f'''            <div class="grid grid-cols-[6.5rem_1fr] items-baseline gap-4 px-5 py-3 sm:grid-cols-[8rem_1fr]">
              <dt class="font-mono text-[11px] uppercase tracking-[0.12em] text-white/55">{k}</dt>
              <dd class="text-right font-mono text-[13px] text-white sm:text-sm">{v}</dd>
            </div>''' for k, v in d["message"]
    )
    related = "\n".join(
        f'''          <li class="bg-paper"><a href="{href}" class="group flex h-full flex-col gap-2 p-6 transition-colors duration-300 hover:bg-ink">
            <span class="font-display text-lg font-semibold tracking-[-0.02em] transition-colors group-hover:text-white">{name}</span>
            <span class="text-sm text-ink-mute transition-colors group-hover:text-white/70">{desc}</span>
          </a></li>''' for name, href, desc in related_links(slug)
    )
    h2 = 'class="display mt-5 text-[clamp(1.9rem,3vw,2.6rem)]"'
    body = f'''    <section class="grain relative overflow-hidden bg-ink text-white">
      <div class="pointer-events-none absolute inset-0 bg-[radial-gradient(110%_80%_at_10%_-10%,rgba(196,67,42,.16),transparent_60%)]" aria-hidden="true"></div>
      <div class="wrap relative grid gap-12 py-14 lg:grid-cols-[1.1fr_.9fr] lg:py-18">
        <div class="enter">
          <p class="eyebrow-dark"><span class="eyebrow-rule"></span>{d["name"]}</p>
          <h1 class="display mt-6 text-[clamp(2.3rem,4.6vw,3.8rem)]">{d["h1"]}</h1>
          <p class="mt-5 max-w-xl font-display text-xl font-semibold leading-snug tracking-[-0.025em] text-white/90 sm:text-2xl">{d["sub"]}</p>
          <p class="mt-5 max-w-xl text-[17px] leading-[1.65] text-white/75">{d["answer"]}</p>
          <div class="mt-8 flex flex-wrap items-center gap-6">
            <a href="{CAL}" class="btn-signal">Book a free demo {ARROW}</a>
            <a href="/#call" class="link-dark py-2">Hear a real call <span aria-hidden="true">↓</span></a>
          </div>
        </div>
        <div class="enter self-start border border-white/15 bg-[#16222e] p-6 sm:p-7" style="--d:140ms">
          <p class="label text-signal-lift">Common calls</p>
          <ul class="mt-4 font-mono text-sm text-white/80">
{jump}
          </ul>
        </div>
      </div>
    </section>

    <section class="wrap py-16 lg:py-20">
      <div class="grid gap-10 lg:grid-cols-[.8fr_1.2fr] lg:gap-20">
        <div class="lg:sticky lg:top-24 lg:self-start">
          <p class="eyebrow"><span class="eyebrow-rule"></span>The calls</p>
          <h2 {h2}>{d["calls_h2"]}</h2>
        </div>
        <ol class="border-t border-line">
{calls}
        </ol>
      </div>
    </section>

    <section class="border-y border-line bg-mist">
      <div class="wrap grid gap-10 py-16 lg:grid-cols-[.8fr_1.2fr] lg:gap-20 lg:py-20">
        <div>
          <p class="eyebrow"><span class="eyebrow-rule"></span>Intake</p>
          <h2 {h2}>{d["intake_h2"]}</h2>
          <p class="mt-5 max-w-md leading-relaxed text-ink-soft">{d["intake_intro"]}</p>
        </div>
        <div class="border border-line bg-paper">
          <table class="w-full border-collapse text-sm leading-relaxed">
            <thead>
              <tr class="border-b border-line">
                <th scope="col" class="label px-4 py-3 text-left text-signal-deep sm:px-5">Question</th>
                <th scope="col" class="label px-4 py-3 text-left text-signal-deep sm:px-5">Why ask it</th>
              </tr>
            </thead>
            <tbody>
{rows}
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="wrap py-16 lg:py-20">
      <p class="eyebrow"><span class="eyebrow-rule"></span>Routing</p>
      <h2 {h2}>{d["route_h2"]}</h2>
      <div class="mt-10 grid gap-10 sm:grid-cols-2 lg:gap-20">
        <div>
          <h3 class="font-display text-lg font-semibold tracking-[-0.02em]">Treat as urgent</h3>
          <ul class="mt-3 border-t border-line">
{rules(d["urgent"])}
          </ul>
        </div>
        <div>
          <h3 class="font-display text-lg font-semibold tracking-[-0.02em]">Book as routine</h3>
          <ul class="mt-3 border-t border-line">
{rules(d["routine"])}
          </ul>
        </div>
      </div>
      <p class="mt-8 max-w-3xl leading-relaxed text-ink-soft">{d["route_note"]}</p>
    </section>

    <section class="border-t border-line bg-mist">
      <div class="wrap grid gap-10 py-16 lg:grid-cols-[.8fr_1.2fr] lg:gap-20 lg:py-20">
        <div>
          <p class="eyebrow"><span class="eyebrow-rule"></span>Busy seasons</p>
          <h2 {h2}>{d["season_h2"]}</h2>
        </div>
        <div class="space-y-5">
{season}
        </div>
      </div>
    </section>

    <section class="grain relative overflow-hidden bg-steel text-white">
      <div class="wrap grid items-center gap-12 py-16 lg:grid-cols-2 lg:gap-16 lg:py-20">
        <div>
          <p class="eyebrow-dark"><span class="eyebrow-rule"></span>After the call</p>
          <h2 {h2}>{d["receive_h2"]}</h2>
          <p class="mt-5 max-w-md leading-relaxed text-white/75">{d["receive"]}</p>
        </div>
        <figure class="relative m-0 border border-white/15 bg-ink/70">
          <p class="label border-b border-white/10 px-5 py-3.5 text-signal-lift">Text to your team</p>
          <dl class="divide-y divide-white/10">
{message}
          </dl>
          <figcaption class="border-t border-white/10 px-5 py-3 text-[11px] leading-relaxed text-white/55">Made-up example, not a real customer.</figcaption>
        </figure>
      </div>
    </section>

    <section class="wrap py-16 lg:py-20">
      <div class="grid gap-10 lg:grid-cols-[.8fr_1.2fr] lg:gap-20">
        <div class="lg:sticky lg:top-24 lg:self-start">
          <p class="eyebrow"><span class="eyebrow-rule"></span>Questions</p>
          <h2 {h2}>{d["faq_h2"]}</h2>
        </div>
        <div class="border-t border-line">
{faq_list(d["faqs"])}
        </div>
      </div>
    </section>

    <section class="border-t border-line bg-mist">
      <div class="wrap py-14 lg:py-16">
        <h2 class="label text-signal-deep">Other trades</h2>
        <ul class="mt-6 grid gap-px border border-line bg-line sm:grid-cols-2 lg:grid-cols-5">
{related}
        </ul>
      </div>
    </section>

    <section class="grain relative overflow-hidden bg-signal text-white">
      <div class="wrap relative flex flex-wrap items-center justify-between gap-8 py-14 lg:py-16">
        <div class="max-w-2xl">
          <h2 class="display text-[clamp(1.8rem,3.4vw,3rem)]">{d["cta_h2"]}</h2>
          <p class="mt-3 text-white/85">{d["cta_p"]}</p>
        </div>
        <a href="{CAL}" class="btn-light">Schedule a demo {ARROW}</a>
      </div>
    </section>'''
    return shell(body, d["title"], d["desc"], f"/industries/{slug}", "industries",
                 schema=[faq_schema(d["faqs"])],
                 crumbs=[(d["name"], f"/industries/{slug}")],
                 footer_line=d.get("footer", FOOTER_LINE))


# ---------------------------------------------------------------- compare pages


def compare_hub():
    cards = "\n".join(
        f'''          <a href="/compare/{slug}" class="group flex flex-col justify-between gap-6 bg-paper p-7 transition-colors duration-300 hover:bg-ink">
            <div>
              <p class="label text-signal-deep transition-colors group-hover:text-signal-lift">Comparison</p>
              <h2 class="mt-4 font-display text-2xl font-semibold tracking-[-0.025em] transition-colors group-hover:text-white">{title}</h2>
              <p class="mt-3 text-sm leading-relaxed text-ink-soft transition-colors group-hover:text-white/75">{desc}</p>
            </div>
            <span class="link text-ink transition-colors group-hover:text-signal-lift">Read comparison {ARROW}</span>
          </a>'''
        for slug, title, desc in COMPARE_CARDS
    )
    guide_links = "\n".join(
        f'''          <li class="bg-paper"><a href="/guides/{slug}" class="group flex h-full flex-col gap-2 p-6 transition-colors duration-300 hover:bg-ink">
            <span class="font-display text-lg font-semibold tracking-[-0.02em] transition-colors group-hover:text-white">{title}</span>
            <span class="text-sm text-ink-mute transition-colors group-hover:text-white/70">{desc}</span>
          </a></li>'''
        for slug, title, desc, _ in GUIDE_CARDS
    )
    body = f'''    <section class="grain relative overflow-hidden bg-ink text-white">
      <div class="pointer-events-none absolute inset-0 bg-[radial-gradient(110%_80%_at_10%_-10%,rgba(196,67,42,.16),transparent_60%)]" aria-hidden="true"></div>
      <div class="wrap relative py-14 lg:py-18">
        <p class="eyebrow-dark"><span class="eyebrow-rule"></span>Compare options</p>
        <h1 class="display mt-6 max-w-3xl text-[clamp(2.3rem,4.6vw,3.8rem)]">How Candibly compares to other ways to answer the phone</h1>
        <p class="mt-5 max-w-2xl text-[17px] leading-[1.65] text-white/75">Every option has real trade-offs. These side-by-side comparisons show where Candibly fits and where voicemail, a live answering service, or a full-time hire wins.</p>
      </div>
    </section>

    <section class="wrap py-16 lg:py-20">
      <div class="grid gap-px border border-line bg-line md:grid-cols-3">
{cards}
      </div>
    </section>

    <section class="border-t border-line bg-mist">
      <div class="wrap py-14 lg:py-16">
        <h2 class="label text-signal-deep">Practical guides</h2>
        <ul class="mt-6 grid gap-px border border-line bg-line md:grid-cols-3">
{guide_links}
        </ul>
      </div>
    </section>

    <section class="grain relative overflow-hidden bg-signal text-white">
      <div class="wrap relative flex flex-wrap items-center justify-between gap-8 py-14 lg:py-16">
        <div class="max-w-2xl">
          <h2 class="display text-[clamp(1.8rem,3.4vw,3rem)]">Hear how it sounds on a real call</h2>
          <p class="mt-3 text-white/85">Listen to the recorded call on the homepage or book a short demo to test it with your own questions.</p>
        </div>
        <div class="flex flex-wrap gap-3">
          <a href="{CAL}" class="btn-light">Book a free demo {ARROW}</a>
          <a href="/#call" class="btn-ghost border-white/50">Hear the call</a>
        </div>
      </div>
    </section>'''
    return shell(
        body,
        "Compare AI Receptionist Options for Contractors | Candibly",
        "Compare Candibly with voicemail, a live answering service, and hiring a receptionist. Honest tables showing where each option wins for home service shops.",
        "/compare/",
        "compare",
        crumbs=[("Compare", "/compare/")],
    )


def compare_page(slug):
    d = COMPARE_PAGES[slug]
    other_label = d["h1"].split(" vs ", 1)[1].capitalize()
    rows = "\n".join(
        f'''              <tr class="border-b border-line align-top last:border-0">
                <th scope="row" class="w-1/4 px-4 py-3.5 text-left font-semibold text-ink sm:px-5">{feat}</th>
                <td class="w-[37.5%] px-4 py-3.5 text-ink sm:px-5">{cand}</td>
                <td class="w-[37.5%] px-4 py-3.5 text-ink-soft sm:px-5">{other}</td>
              </tr>'''
        for feat, cand, other in d["rows"]
    )
    def points(items):
        return "\n".join(
            f'''            <li class="border-b border-line py-4 last:border-0">
              <h3 class="font-display text-lg font-semibold tracking-[-0.02em] text-ink">{title}</h3>
              <p class="mt-1.5 leading-relaxed text-ink-soft">{text}</p>
            </li>'''
            for title, text in items
        )
    related = "\n".join(
        f'''          <li class="bg-paper"><a href="/compare/{s}" class="group flex h-full flex-col gap-2 p-6 transition-colors duration-300 hover:bg-ink">
            <span class="font-display text-lg font-semibold tracking-[-0.02em] transition-colors group-hover:text-white">{title}</span>
            <span class="text-sm text-ink-mute transition-colors group-hover:text-white/70">{desc}</span>
          </a></li>'''
        for s, title, desc in COMPARE_CARDS if s != slug
    )
    body = f'''    <section class="grain relative overflow-hidden bg-ink text-white">
      <div class="pointer-events-none absolute inset-0 bg-[radial-gradient(110%_80%_at_10%_-10%,rgba(196,67,42,.16),transparent_60%)]" aria-hidden="true"></div>
      <div class="wrap relative py-14 lg:py-18">
        <p class="eyebrow-dark"><span class="eyebrow-rule"></span>{d["eyebrow"]}</p>
        <h1 class="display mt-6 max-w-4xl text-[clamp(2.3rem,4.6vw,3.8rem)]">{d["h1"]}</h1>
        <p class="mt-5 max-w-2xl font-display text-xl font-semibold leading-snug tracking-[-0.025em] text-white/90 sm:text-2xl">{d["sub"]}</p>
        <p class="mt-5 max-w-2xl text-[17px] leading-[1.65] text-white/75">{d["answer"]}</p>
        <div class="mt-8 flex flex-wrap items-center gap-6">
          <a href="{CAL}" class="btn-signal">Book a free demo {ARROW}</a>
          <a href="/compare/" class="link-dark py-2">All comparisons</a>
        </div>
      </div>
    </section>

    <section class="wrap py-16 lg:py-20">
      <p class="eyebrow"><span class="eyebrow-rule"></span>Side by side</p>
      <h2 class="display mt-5 text-[clamp(1.9rem,3vw,2.6rem)]">How they compare</h2>
      <div class="mt-8 overflow-x-auto border border-line bg-paper">
        <table class="w-full min-w-[600px] border-collapse text-sm leading-relaxed">
          <thead>
            <tr class="border-b border-line bg-mist">
              <th scope="col" class="label px-4 py-3 text-left text-ink sm:px-5">What matters</th>
              <th scope="col" class="label px-4 py-3 text-left text-signal-deep sm:px-5">Candibly</th>
              <th scope="col" class="label px-4 py-3 text-left text-ink sm:px-5">{other_label}</th>
            </tr>
          </thead>
          <tbody>
{rows}
          </tbody>
        </table>
      </div>
    </section>

    <section class="border-y border-line bg-mist">
      <div class="wrap grid gap-12 py-16 lg:grid-cols-2 lg:gap-16 lg:py-20">
        <div>
          <p class="eyebrow"><span class="eyebrow-rule"></span>Honest trade-off</p>
          <h2 class="display mt-5 text-[clamp(1.9rem,3vw,2.6rem)]">{d["other_wins_h2"]}</h2>
          <ul class="mt-6 border-t border-line">
{points(d["other_wins"])}
          </ul>
        </div>
        <div>
          <p class="eyebrow"><span class="eyebrow-rule"></span>Why shops pick Candibly</p>
          <h2 class="display mt-5 text-[clamp(1.9rem,3vw,2.6rem)]">{d["candibly_wins_h2"]}</h2>
          <ul class="mt-6 border-t border-line">
{points(d["candibly_wins"])}
          </ul>
        </div>
      </div>
    </section>

    <section class="wrap py-16 lg:py-20">
      <p class="eyebrow"><span class="eyebrow-rule"></span>Bottom line</p>
      <h2 class="display mt-5 text-[clamp(1.9rem,3vw,2.6rem)]">{d["fit_h2"]}</h2>
      <div class="mt-8 grid gap-6 md:grid-cols-2">
        <div class="border border-line bg-paper-2 p-7">
          <p class="label text-ink-mute">{other_label}</p>
          <p class="mt-3 leading-relaxed text-ink-soft">{d["fit_other"]}</p>
        </div>
        <div class="border border-line bg-paper-2 p-7">
          <p class="label text-signal-deep">Candibly</p>
          <p class="mt-3 leading-relaxed text-ink-soft">{d["fit_candibly"]}</p>
        </div>
      </div>
    </section>

    <section class="border-t border-line bg-mist">
      <div class="wrap grid gap-10 py-16 lg:grid-cols-[.8fr_1.2fr] lg:gap-20 lg:py-20">
        <div class="lg:sticky lg:top-24 lg:self-start">
          <p class="eyebrow"><span class="eyebrow-rule"></span>Questions</p>
          <h2 class="display mt-5 text-[clamp(1.9rem,3vw,2.6rem)]">Common questions</h2>
        </div>
        <div class="border-t border-line">
{faq_list(d["faqs"])}
        </div>
      </div>
    </section>

    <section class="border-t border-line">
      <div class="wrap py-14 lg:py-16">
        <h2 class="label text-signal-deep">Other comparisons</h2>
        <ul class="mt-6 grid gap-px border border-line bg-line md:grid-cols-2">
{related}
        </ul>
      </div>
    </section>

    <section class="grain relative overflow-hidden bg-signal text-white">
      <div class="wrap relative flex flex-wrap items-center justify-between gap-8 py-14 lg:py-16">
        <div class="max-w-2xl">
          <h2 class="display text-[clamp(1.8rem,3.4vw,3rem)]">{d["cta_h2"]}</h2>
          <p class="mt-3 text-white/85">{d["cta_p"]}</p>
        </div>
        <a href="{CAL}" class="btn-light">Book a free demo {ARROW}</a>
      </div>
    </section>'''
    return shell(
        body,
        d["title"],
        d["desc"],
        f"/compare/{slug}",
        "compare",
        schema=[faq_schema(d["faqs"])],
        crumbs=[("Compare", "/compare/"), (d["name"], f"/compare/{slug}")],
    )


# ---------------------------------------------------------------- guide pages


def guide_page(slug):
    d = GUIDES[slug]
    faq_section = ""
    schema = [{
        "@type": "BlogPosting",
        "headline": d["h1"],
        "url": BASE + f"/guides/{slug}",
        "mainEntityOfPage": BASE + f"/guides/{slug}",
        "image": BASE + OG_IMAGE["path"],
        "inLanguage": "en-US",
        "datePublished": d["date_published"],
        "dateModified": GUIDES_UPDATED,
        "author": {"@id": ORG_ID},
        "publisher": {"@id": ORG_ID},
    }]
    if d.get("faqs"):
        schema.append(faq_schema(d["faqs"]))
        faq_section = f'''    <section class="border-t border-line bg-mist">
      <div class="wrap grid gap-10 py-16 lg:grid-cols-[.8fr_1.2fr] lg:gap-20 lg:py-20">
        <div class="lg:sticky lg:top-24 lg:self-start">
          <p class="eyebrow"><span class="eyebrow-rule"></span>Questions</p>
          <h2 class="display mt-5 text-[clamp(1.9rem,3vw,2.6rem)]">Quick answers</h2>
        </div>
        <div class="border-t border-line">
{faq_list(d["faqs"])}
        </div>
      </div>
    </section>'''
    other_guides = "\n".join(
        f'''          <li class="bg-paper"><a href="/guides/{s}" class="group flex h-full flex-col gap-2 p-6 transition-colors duration-300 hover:bg-ink">
            <span class="label text-ink-mute transition-colors group-hover:text-signal-lift">{read_time}</span>
            <span class="font-display text-lg font-semibold tracking-[-0.02em] transition-colors group-hover:text-white">{title}</span>
            <span class="text-sm text-ink-mute transition-colors group-hover:text-white/70">{desc}</span>
          </a></li>'''
        for s, title, desc, read_time in GUIDE_CARDS if s != slug
    )
    body = f'''    <section class="grain relative overflow-hidden bg-ink text-white">
      <div class="wrap relative py-14 lg:py-18">
        <p class="eyebrow-dark"><span class="eyebrow-rule"></span>{d["eyebrow"]}</p>
        <h1 class="display mt-6 max-w-4xl text-[clamp(2rem,4vw,3.4rem)]">{d["h1"]}</h1>
        <p class="mt-5 max-w-2xl text-[17px] leading-[1.65] text-white/75">{d["sub"]}</p>
        <p class="mt-5 font-mono text-[11px] uppercase tracking-[0.14em] text-white/60">{d["meta_line"]}</p>
      </div>
    </section>
    <article class="wrap doc py-14 lg:py-18">
      <p class="muted"><a href="/compare/">← Compare options</a></p>
      {d["body"]}
      <div class="mt-14 flex flex-wrap items-center gap-6 border-t border-line pt-9">
        <a href="{CAL}" class="btn-signal">Book a free demo {ARROW}</a>
        <a href="/#call" class="link-quiet">Hear a real booking call</a>
      </div>
    </article>
{faq_section}
    <section class="border-t border-line">
      <div class="wrap py-14 lg:py-16">
        <h2 class="label text-signal-deep">More guides</h2>
        <ul class="mt-6 grid gap-px border border-line bg-line md:grid-cols-2">
{other_guides}
        </ul>
      </div>
    </section>'''
    return shell(
        body,
        d["title"],
        d["desc"],
        f"/guides/{slug}",
        "",
        og_type="article",
        schema=schema,
        crumbs=[("Guides", "/guides/what-is-an-ai-receptionist.html"), (d["name"], f"/guides/{slug}")],
    )


# ---------------------------------------------------------------- blog pages

BLOG_INDEX = f'''    <section class="wrap py-14 lg:py-18">
      <p class="eyebrow"><span class="eyebrow-rule"></span>Candibly insights</p>
      <h1 class="display mt-6 max-w-3xl text-[clamp(2.2rem,4.4vw,3.4rem)]">Notes on calls, lead conversion and the trades.</h1>
      <p class="mt-5 max-w-xl text-[17px] leading-[1.65] text-ink-soft">Practical reading for HVAC, plumbing, electrical and other home service teams trying to stop losing work to voicemail.</p>

      <article class="group mt-12 grid gap-8 border-t border-line pt-9 lg:grid-cols-[1fr_.7fr] lg:gap-16">
        <div>
          <div class="flex flex-wrap items-center gap-x-5 gap-y-2 font-mono text-[11px] uppercase tracking-[0.14em] text-ink-mute">
            <span class="text-signal-deep">Featured</span><span>March 2026</span><span>3 min read</span>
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


ARTICLE_TITLE = "The Silent Revolution: Why AI Receptionists are the New Norm for Small Businesses in 2026"
ARTICLE = '''<p>For small business owners the question used to be whether to use AI at all. In 2026 it is more often where to start, and the phone is a common answer. That is the job of an <strong>AI receptionist</strong>.</p>
      <p>An AI receptionist is software that answers your business line, talks with the caller, and takes the next step for you. Here is why more small teams are using one, and what to check before you do.</p>
      <hr>
      <h2>1. Cover at night without a night shift</h2>
      <p>For a small business, a missed call is a missed invoice. A caller who reaches voicemail still has a problem to fix, and the next contractor is one tap away.</p>
      <ul>
        <li><strong>A person:</strong> a full-time receptionist comes with salary, benefits and training costs, and still goes home at the end of the day.</li>
        <li><strong>An AI receptionist:</strong> it covers nights, weekends and holidays, and can take more than one call at a time, so callers are not left with a busy signal.</li>
      </ul>
      <h2>2. A faster answer for the caller</h2>
      <p>People with a leak or a dead furnace want to know that someone has the job. A good AI receptionist does more than take a message. It can:</p>
      <ul>
        <li><strong>Qualify the lead:</strong> ask the questions you set, so you know if the caller is a fit.</li>
        <li><strong>Book the appointment:</strong> put the visit on your calendar while the caller is still on the line.</li>
        <li><strong>Answer common questions:</strong> cover things like your service area and hours without pulling anyone off a job.</li>
      </ul>
      <h2>3. Call details that reach your team</h2>
      <p>Answering is half the job. The other half is getting the details to the people who do the work. Features vary by product, so ask which of these you will get.</p>
      <table>
        <thead><tr><th>Feature</th><th>What it does for a small team</th></tr></thead>
        <tbody>
          <tr><td>Call transcripts</td><td>Read what the customer said without playing back the audio.</td></tr>
          <tr><td>Text alerts</td><td>Your dispatcher sees the job as soon as the call ends.</td></tr>
          <tr><td>CRM sync</td><td>The caller's details land in the system you already use, with no retyping.</td></tr>
        </tbody>
      </table>
      <p>Candibly texts your dispatcher after each call. It does not sync to a CRM yet.</p>
      <h2>4. Fewer interruptions on the job</h2>
      <p>Small business owners wear a lot of hats. Every time the phone rings while you are on a ladder or with a customer, the work stops.</p>
      <p>An AI receptionist takes the routine calls and passes on the urgent ones. You decide what counts as urgent.</p>
      <h2>5. Room for the busy season</h2>
      <p>Call volume moves with the weather and the time of year. One person at a desk can only take one call at a time, so callers wait on hold when it gets busy. An AI receptionist can take calls side by side, without a seasonal hire.</p>
      <h2>What to check before you choose one</h2>
      <p>AI is not right for every call. Some callers want a person, and some problems need judgment. Before you sign up with anyone, including us:</p>
      <ul>
        <li>Listen to a real call, not a scripted demo. <a href="/#call">Ours is on the homepage</a>.</li>
        <li>Ask what happens when the AI cannot help.</li>
        <li>Ask how urgent calls reach the person on call.</li>
        <li>Ask how you are billed, and whether there is a contract or a setup fee.</li>
        <li>Ask how call recordings are handled.</li>
      </ul>'''


def blog_article():
    body = f'''    <section class="grain relative overflow-hidden bg-ink text-white">
      <div class="wrap relative py-14 lg:py-18">
        <p class="eyebrow-dark"><span class="eyebrow-rule"></span>Featured article</p>
        <h1 class="display mt-6 max-w-4xl text-[clamp(2rem,4vw,3.4rem)]">{ARTICLE_TITLE}</h1>
        <p class="mt-5 font-mono text-[11px] uppercase tracking-[0.14em] text-white/60">By Candibly · March 2026 · Updated December 2026</p>
      </div>
    </section>
    <article class="wrap doc py-14 lg:py-18">
      <p class="muted"><a href="/blog.html">← Back to all articles</a></p>
      {ARTICLE}
      <div class="mt-14 flex flex-wrap items-center gap-6 border-t border-line pt-9">
        <a href="{CAL}" class="btn-signal">Book a free demo {ARROW}</a>
        <a href="/blog.html" class="link-quiet">All articles</a>
      </div>
    </article>'''
    return shell(body, "Why Small Businesses Use AI Receptionists | Candibly",
                 "Why more small service businesses are letting an AI receptionist answer the phone, what it does well, and what to check before you choose one for yours.",
                 "/blog-silent-revolution.html", "blog", og_type="article",
                 crumbs=[("Blog", "/blog.html"), (ARTICLE_TITLE, "/blog-silent-revolution.html")],
                 schema=[{"@type": "BlogPosting", "headline": ARTICLE_TITLE,
                          "url": BASE + "/blog-silent-revolution.html",
                          "mainEntityOfPage": BASE + "/blog-silent-revolution.html",
                          "image": BASE + OG_IMAGE["path"], "inLanguage": "en-US",
                          "datePublished": "2026-03-02", "dateModified": UPDATED,
                          "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}}])


# ---------------------------------------------------------------- legal pages

LEGAL_UPDATED = "2026-02-21"
LEGAL = {
    "privacy.html": ("Privacy Policy: How We Handle Your Data | Candibly",
                     "Read what information Candibly collects from website visitors, customers and callers, how it is used, who it is shared with and how to have it deleted."),
    "terms.html": ("Terms of Service for the AI Receptionist | Candibly",
                   "The terms that apply when you use Candibly, covering the AI receptionist service, your account, acceptable use, billing, cancellation and liability."),
    "security.html": ("Security: How We Protect Customer Call Data | Candibly",
                      "See how Candibly protects call records and customer details: encryption in transit, limited staff access, activity logging and regular security updates."),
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
        elif tag == "h3":
            out.append(f"<h2>{inner}</h2>")
        else:
            out.append(f"<{tag}>{inner}</{tag}>")
    return "\n      ".join(out)


def legal_page(path, title, desc, robots="index,follow"):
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
    return shell(body, title, desc, f"/{path}", "security" if path == "security.html" else "",
                 crumbs=[(title.split(":")[0].split(" for ")[0], f"/{path}")], robots=robots)


NOT_FOUND = f'''    <section class="wrap py-24 text-center sm:py-32">
      <p class="label text-signal-deep">404 · No answer</p>
      <h1 class="display mx-auto mt-6 max-w-2xl text-[clamp(2.4rem,5vw,4rem)]">That page isn't picking up.</h1>
      <p class="mx-auto mt-5 max-w-md leading-relaxed text-ink-soft">The link may be old, or the page may have moved. The front desk is still open.</p>
      <div class="mt-9 flex flex-wrap justify-center gap-3">
        <a href="/" class="btn-signal">Go home {ARROW}</a>
        <a href="/#industries" class="btn-outline">Find your trade</a>
        <a href="/blog.html" class="btn-outline">Read the blog</a>
      </div>
      <p class="mt-10 font-mono text-[11px] uppercase tracking-[0.14em] text-ink-mute">Or message us on <a href="{WA}" class="underline underline-offset-4 hover:text-ink">WhatsApp</a></p>
    </section>'''


HOME_SCHEMA = [
    {"@type": "SoftwareApplication", "name": "Candibly", "url": BASE + "/",
     "applicationCategory": "BusinessApplication", "operatingSystem": "Web",
     "description": "AI receptionist that answers inbound calls for US home service businesses, qualifies the caller, books the appointment and texts the details to the dispatcher.",
     "publisher": {"@id": ORG_ID}},
    faq_schema(FAQS),
]


def main():
    write("index.html", shell(HOME, "AI Receptionist for Home Service Businesses | Candibly",
                              "Candibly is an AI receptionist for US home service businesses. It answers calls 24/7, takes the job details, books the visit and texts your dispatcher.",
                              "/", "home", PLAYER_SCRIPT + "\n" + CALC_SCRIPT,
                              schema=HOME_SCHEMA))
    for slug in TRADES:
        write("industries/" + slug, industry_page(slug), TRADES_UPDATED)
    write("compare/index.html", compare_hub(), COMPARE_UPDATED)
    for slug in COMPARE_PAGES:
        write("compare/" + slug, compare_page(slug), COMPARE_UPDATED)
    for slug in GUIDES:
        write("guides/" + slug, guide_page(slug), GUIDES_UPDATED)
    write("blog.html", shell(BLOG_INDEX, "AI Receptionist Blog for Home Service Teams | Candibly",
                             "Plain-English articles for contractors on AI receptionists, missed calls and booking more jobs, written for HVAC, plumbing, electrical and other trades.", "/blog.html", "blog", crumbs=[("Blog", "/blog.html")]))
    write("blog-silent-revolution.html", blog_article())
    for path, (title, desc) in LEGAL.items():
        write(path, legal_page(path, title, desc), LEGAL_UPDATED)
    # Public but unlisted: noindex keeps it out of search and the sitemap. Do not
    # block it in robots.txt, or crawlers never see the noindex tag.
    write("clinic-demo-privacy.html", legal_page(
        "clinic-demo-privacy.html", "WhatsApp Clinic Assistant Privacy Policy | Candibly",
        "How the Candibly WhatsApp clinic assistant demo collects, uses, shares and deletes your information.",
        robots="noindex"))
    write("404.html", shell(NOT_FOUND, "Page not found | Candibly", "That page isn't available.", "/404.html",
                            robots="noindex,follow"))
    write_sitemap()


if __name__ == "__main__":
    main()
