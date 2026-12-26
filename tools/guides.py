"""Copy and structured data for /guides/ pages."""

GUIDES_UPDATED = "2026-12-27"

LINK = 'class="font-medium text-signal-deep underline decoration-signal/40 underline-offset-4 hover:decoration-signal"'

GUIDE_CARDS = [
    (
        "what-is-an-ai-receptionist.html",
        "What is an AI receptionist?",
        "How an AI receptionist answers calls, books jobs, and texts your team—plus what it does not handle well yet.",
        "4 min read",
    ),
    (
        "how-to-forward-calls-to-an-ai-receptionist.html",
        "How to forward calls to an AI receptionist",
        "Unconditional vs conditional forwarding, verified Verizon and Google Voice instructions, and how to test your setup.",
        "5 min read",
    ),
    (
        "missed-call-cost.html",
        "How the missed-call cost calculator works",
        "The exact maths behind our homepage calculator, a worked example, and why the result is a ceiling rather than a forecast.",
        "4 min read",
    ),
]

GUIDES = {
    "what-is-an-ai-receptionist.html": {
        "name": "What is an AI receptionist?",
        "title": "What Is an AI Receptionist for Contractors? | Candibly",
        "desc": "Learn what an AI receptionist is, how it answers calls for home service teams, what it can and cannot do, and what to check before you sign up.",
        "eyebrow": "Guide",
        "h1": "What is an AI receptionist?",
        "sub": "Software that answers your business line, talks with the caller, collects the job details, and takes the next step.",
        "meta_line": "By Candibly · December 2026 · 4 min read",
        "date_published": "2026-12-27",
        "body": f'''<p>An <strong>AI receptionist</strong> is software that picks up your business phone, holds a spoken conversation with the caller, and finishes routine front-desk tasks for you. For a home service shop, that usually means asking what broke, checking when the caller wants service, booking the visit, and sending the details to your team.</p>
      <p>It is not voicemail, and it is not a "press 1 for sales" menu. The caller speaks normally, and the receptionist responds in plain language using the rules you give it during setup.</p>
      <h2>How it differs from voicemail, phone trees, and live operators</h2>
      <table>
        <thead>
          <tr><th>Option</th><th>What happens when someone calls</th><th>Where it falls short</th></tr>
        </thead>
        <tbody>
          <tr><td><strong>Voicemail</strong></td><td>Plays a greeting and records whatever the caller leaves behind.</td><td>Cannot ask follow-up questions or book a time. Many callers hang up.</td></tr>
          <tr><td><strong>Phone tree (IVR)</strong></td><td>Asks callers to press buttons to reach a department or voicemail box.</td><td>Still needs a person or voicemail box at the end of the menu.</td></tr>
          <tr><td><strong>Live answering service</strong></td><td>A real person answers from your script for several businesses at once.</td><td>Per-call costs add up fast and hold queues happen during busy spikes.</td></tr>
          <tr><td><strong>AI receptionist</strong></td><td>Software answers right away, asks your intake questions, and books the visit.</td><td>Does not replace human judgment on upset or unusual calls.</td></tr>
        </tbody>
      </table>
      <h2>What an AI receptionist handles on a typical call</h2>
      <p>Most home service calls follow a predictable pattern. A homeowner has a leak, a dead AC unit, storm damage, or a detailing request. On Candibly, each call follows the same steps:</p>
      <ol>
        <li><strong>It picks up 24/7:</strong> Nights, weekends, holidays, and busy stretches when your crew is on a job.</li>
        <li><strong>It asks the same intake questions:</strong> Name, callback number, address, job type, urgency, and preferred time window.</li>
        <li><strong>It books the job or routes the call:</strong> Routine visits go onto your calendar. Urgent calls can follow the emergency rules you set.</li>
        <li><strong>It notifies your dispatcher:</strong> When the call ends, your team gets a text with the caller's details.</li>
      </ol>
      <p>If you want to hear what that sounds like instead of reading about it, <a href="/#call">play the recorded booking call on the homepage</a>.</p>
      <h2>What an AI receptionist does not do well</h2>
      <p>Honest expectations matter before you put software on your main line. An AI receptionist is usually a poor fit for:</p>
      <ul>
        <li><strong>Complex troubleshooting:</strong> Diagnosing a weird wiring issue or quoting a custom roof replacement still belongs with a tech or estimator.</li>
        <li><strong>Very upset callers:</strong> When a customer is frustrated about a delayed crew or a billing mistake, a calm human voice matters.</li>
        <li><strong>Off-the-phone office work:</strong> Invoicing, chasing permits, ordering parts, and greeting walk-ins still require a person.</li>
        <li><strong>Noisy, broken connections:</strong> Wind, road noise, and weak cell signals make any call harder—for a person or an AI.</li>
      </ul>
      <h2>Recording rules and caller consent</h2>
      <p>Many AI receptionists keep call records and transcripts so you can review what happened. Before you turn one on, check the call-recording law where you and your callers live. <a {LINK} href="https://www.law.cornell.edu/uscode/text/18/2511">Federal law (18 U.S.C. § 2511)</a> generally allows recording when one party on the call consents. Some states require everyone on a confidential call to agree—for example, <a {LINK} href="https://codes.findlaw.com/ca/penal-code/pen-sect-632/">California Penal Code § 632</a>. This guide is not legal advice; confirm the rule for your state before going live.</p>
      <h2>What to check before choosing one</h2>
      <ul>
        <li><strong>Listen to a real call:</strong> Ask for an unscripted booking call, not a polished marketing clip.</li>
        <li><strong>Check spam handling:</strong> Forwarding does not block spam. The <a {LINK} href="https://consumer.ftc.gov/articles/how-block-unwanted-calls-0">FTC explains call-blocking options</a> you can turn on with your carrier first.</li>
        <li><strong>Ask about integrations:</strong> Be clear on what happens after the call. Candibly texts your dispatcher a summary and does not connect to CRMs or field-service tools yet.</li>
        <li><strong>Check the contract terms:</strong> Ask whether there is a setup fee, a long-term contract, or an easy way to cancel.</li>
        <li><strong>Know the fallback rule:</strong> Confirm what happens when the AI cannot answer a question or a caller asks for an emergency tech.</li>
      </ul>
      <h2>Related comparisons</h2>
      <ul>
        <li><a href="/compare/candibly-vs-voicemail.html">Candibly vs voicemail</a></li>
        <li><a href="/compare/candibly-vs-answering-service.html">Candibly vs a live answering service</a></li>
        <li><a href="/compare/candibly-vs-receptionist.html">Candibly vs hiring a receptionist</a></li>
      </ul>''',
        "faqs": [
            ("Do I need a new phone number to use an AI receptionist?", "No. With Candibly you keep your existing number and forward calls—either all of them, or only the ones you miss after hours and during busy stretches."),
            ("Does an AI receptionist connect to ServiceTitan or Jobber?", "Candibly does not connect to CRMs or field-service tools yet. After each call, your dispatcher gets a text with the caller's details."),
            ("How long does it take to set up?", "Setup usually takes 24 to 48 hours. You share your services, service area, hours, emergency rules, and handoff instructions."),
        ],
    },
    "how-to-forward-calls-to-an-ai-receptionist.html": {
        "name": "How to forward calls",
        "title": "How to Forward Calls to an AI Receptionist | Candibly",
        "desc": "Keep your business number and forward missed or all calls to an AI receptionist. Verified Verizon and Google Voice steps plus a test checklist.",
        "eyebrow": "Guide",
        "h1": "How to forward calls to an AI receptionist",
        "sub": "You keep your existing business number. Call forwarding sends the calls you want covered to your AI receptionist.",
        "meta_line": "By Candibly · December 2026 · 5 min read",
        "date_published": "2026-12-27",
        "body": f'''<p>You do not have to print new truck wraps or update every online listing to use an AI receptionist. You keep the phone number your customers already know and set up <strong>call forwarding</strong> to the number your AI receptionist provides.</p>
      <h2>Two ways to forward your calls</h2>
      <ul>
        <li><strong>Conditional call forwarding (most common):</strong> Your own phone rings first. Calls only forward if you do not answer, your line is busy, or the phone is unreachable. This works well if you still want to answer calls yourself when you are free.</li>
        <li><strong>Unconditional call forwarding (forward all calls):</strong> Every call goes straight to the AI receptionist without ringing your phone first. Shops use this after hours, on weekends, or when they want the AI to screen every call.</li>
      </ul>
      <h2>Verizon Wireless</h2>
      <p>Verizon publishes three star codes on its <a {LINK} href="https://www.verizon.com/support/call-forwarding-faqs/">Call Forwarding FAQs page</a>. Enter them from your phone's dialer on the Verizon network:</p>
      <table>
        <thead>
          <tr><th>Goal</th><th>Code to dial</th></tr>
        </thead>
        <tbody>
          <tr><td>Forward only unanswered or busy calls (conditional)</td><td><code>*71</code> + 10-digit forwarding number</td></tr>
          <tr><td>Forward all calls immediately (unconditional)</td><td><code>*72</code> + 10-digit forwarding number</td></tr>
          <tr><td>Turn off call forwarding</td><td><code>*73</code></td></tr>
        </tbody>
      </table>
      <p>After dialing <code>*73</code>, Verizon notes you should hear a confirmation tone or message that may sound like a busy signal letting you know forwarding is off.</p>
      <h2>Google Voice</h2>
      <p>On Google Voice, forwarding is managed inside your account settings rather than with star codes. Per the <a {LINK} href="https://support.google.com/voice/answer/165221">Google Voice call forwarding help page</a>:</p>
      <ul>
        <li>You can link <strong>up to 6 phone numbers</strong> to your Google Voice account.</li>
        <li>Mobile numbers are verified by text message. Landline numbers are verified with an automated phone call (<strong>Verify by phone</strong> → <strong>Call</strong>).</li>
        <li><strong>Important limitation:</strong> Google notes that forwarding calls from a consumer Google Voice number to an <em>automated system</em> is unsupported. Google Workspace accounts support an auto attendant if you need to route calls to an automated system.</li>
      </ul>
      <h2>AT&amp;T, T-Mobile, and VoIP systems (RingCentral, OpenPhone/Quo, and others)</h2>
      <p>Star codes and forwarding menus differ across wireless plans, landlines, and VoIP apps. Because some carrier support pages restrict automated verification and plans change, we do not publish unverified codes here. Before dialing any code:</p>
      <ul>
        <li><strong>AT&amp;T and T-Mobile:</strong> Check your carrier's official support site or dialer settings (on iPhone: <em>Settings → Phone → Call Forwarding</em>) to confirm whether your specific plan supports conditional forwarding or only unconditional forwarding.</li>
        <li><strong>VoIP phone systems:</strong> Log into your provider's web or desktop admin portal and look under <em>Call Handling</em>, <em>Call Rules</em>, or <em>Call Flow</em>. Most VoIP tools let you forward unanswered or after-hours calls without using star codes.</li>
      </ul>
      <h2>Watch out for iPhone Live Voicemail</h2>
      <p>If you use conditional call forwarding on an iPhone, check whether <a {LINK} href="https://support.apple.com/guide/iphone/set-up-voicemail-iph3c99490e/ios">Live Voicemail</a> is turned on. Live Voicemail answers on your device to transcribe a message in real time, which can interfere with forwarding rules meant to catch unanswered calls. Test from a second phone after making any change.</p>
      <h2>What about spam calls?</h2>
      <p>Forwarding your business line does not filter spam calls on its own—if a robocall hits your number, it will forward too. Check what call-blocking or labeling tools your phone company offers upstream. The <a {LINK} href="https://consumer.ftc.gov/articles/how-block-unwanted-calls-0">FTC's guide to blocking unwanted calls</a> lists the options available to US phone lines.</p>
      <h2>Test checklist before you go live</h2>
      <ol>
        <li><strong>Call from a different phone:</strong> Do not test from the same handset you forwarded.</li>
        <li><strong>Test both states:</strong> If you use conditional forwarding, let it ring out once and also test declining the call.</li>
        <li><strong>Verify the summary:</strong> Confirm your AI receptionist picks up with the right greeting and that the test text reaches your dispatcher.</li>
        <li><strong>Write down the off switch:</strong> Save your carrier's disable code or admin portal link so you can turn forwarding off in seconds if you ever need to.</li>
      </ol>''',
        "faqs": [
            ("Will I lose my existing business phone number?", "No. Call forwarding leaves your existing number where it is and simply routes incoming calls to the AI receptionist number."),
            ("Can I turn forwarding off whenever I want?", "Yes. On Verizon Wireless, dialing *73 turns forwarding off. On Google Voice or VoIP systems, you toggle the forwarding rule off in your settings."),
            ("Does forwarding carry text messages too?", "No. Standard call forwarding only redirects voice calls, not SMS text messages."),
        ],
    },
    "missed-call-cost.html": {
        "name": "Missed-call cost maths",
        "title": "Missed-Call Cost Calculator Maths Explained | Candibly",
        "desc": "See the exact formula and assumptions behind our missed-call cost calculator, a worked example, and why the result is a ceiling, not a forecast.",
        "eyebrow": "Guide",
        "h1": "How the missed-call cost calculator works",
        "sub": "Plain-English maths behind the slider tool on our homepage—and why the big number is a ceiling, not a promise.",
        "meta_line": "By Candibly · December 2026 · 4 min read",
        "date_published": "2026-12-27",
        "body": '''<p>The <a href="/#cost">missed-call cost calculator on our homepage</a> gives you a quick, back-of-the-napkin estimate using three numbers you choose: inbound calls per week, the share you miss, and your average job value.</p>
      <p>It is meant to help you size the problem, not to promise how much revenue an AI receptionist will recover. Below is the exact formula it runs.</p>
      <h2>The exact formula</h2>
      <p>The calculator takes three slider inputs—<code>calls</code> (weekly inbound calls), <code>miss</code> (percentage missed), and <code>ticket</code> (average job value in dollars)—and runs three lines of arithmetic:</p>
      <table>
        <thead>
          <tr><th>Step</th><th>Formula</th><th>What it represents</th></tr>
        </thead>
        <tbody>
          <tr><td>1. Monthly calls</td><td><code>calls × 4.33</code></td><td>Converts weekly calls to an average month (52 weeks ÷ 12 months ≈ 4.33).</td></tr>
          <tr><td>2. Missed calls / month</td><td><code>monthly calls × (miss ÷ 100)</code></td><td>Estimated inbound calls that go unanswered each month.</td></tr>
          <tr><td>3. Ceiling revenue at risk</td><td><code>missed calls × ticket</code></td><td>Value if every single missed call had become one average-value job.</td></tr>
        </tbody>
      </table>
      <h2>A worked example (default homepage sliders)</h2>
      <p>When you first load the homepage calculator, the sliders start at <strong>85 calls a week</strong>, <strong>20% missed</strong>, and a <strong>$550 average job value</strong>:</p>
      <ul>
        <li><strong>Monthly calls:</strong> 85 × 4.33 = 368.05 calls/month</li>
        <li><strong>Missed calls:</strong> 368.05 × 0.20 = 73.61 → displayed as <strong>74 calls/month</strong></li>
        <li><strong>Ceiling value:</strong> 73.61 × $550 = $40,485.50 → displayed as <strong>$40,486/month</strong></li>
      </ul>
      <p>Notice the calculator uses the unrounded <code>73.61</code> value before multiplying by <code>$550</code>, then rounds the final dollar amount to the nearest whole dollar.</p>
      <h2>Why the result is a ceiling, not a forecast</h2>
      <p>That <strong>$40,486</strong> figure assumes <em>every</em> missed call was a real new customer who would have booked immediately at your full average ticket. In real life, that does not happen. Four things pull the true number down:</p>
      <ol>
        <li><strong>Not every call is a new job:</strong> Spam calls, vendors, billing questions, repeat status checks, and out-of-area inquiries are all part of your inbound call total.</li>
        <li><strong>Some callers call back:</strong> Existing customers or referrals often try again later or leave a voicemail you successfully return.</li>
        <li><strong>Not every lead books:</strong> Even when you answer live, some callers are only price-shopping or choose another bid.</li>
        <li><strong>Job sizes vary:</strong> If most missed calls are quick service visits rather than full replacements, using your shop's overall average ticket overstates the loss.</li>
      </ol>
      <h2>How to build a more realistic estimate</h2>
      <p>If you want a grounded range for your own shop, start with the missed-call count from step 2 and multiply it by three honest guesses of your own:</p>
      <ul>
        <li><strong>Share of missed calls that are real new leads</strong> (strip out spam, vendors, and status checks).</li>
        <li><strong>Share of those callers who do not call back</strong> (the ones who move on right away).</li>
        <li><strong>Your usual booking rate</strong> on live inbound calls.</li>
      </ul>
      <p>Using your own numbers keeps the decision honest. Even if only a fraction of your missed calls turn into lost jobs, comparing that smaller number against the cost of covering your phone tells you quickly whether an AI receptionist, a live answering service, or voicemail makes the most sense.</p>
      <p>Ready to plug in your own numbers? <a href="/#cost">Open the missed-call cost calculator on the homepage</a>.</p>''',
        "faqs": [
            ("Why does the calculator multiply weekly calls by 4.33?", "A calendar year has 52 weeks across 12 months, and 52 ÷ 12 equals 4.333... So multiplying weekly calls by 4.33 converts a typical week into an average month."),
            ("Does Candibly guarantee I will recover the dollar amount shown?", "No. The calculator is an illustrative ceiling that counts every missed call as one lost job at your average value. Real-world recovered revenue is lower because of spam, non-lead calls, callbacks, and close rates."),
            ("Should I put my full average ticket or my repair ticket into the calculator?", "Use the average value of the type of job you actually miss calls for. If you miss mostly small repairs or tune-ups, use that number rather than a full system replacement."),
        ],
    },
}
