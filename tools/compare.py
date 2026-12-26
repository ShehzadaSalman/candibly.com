"""Copy and structured data for /compare/ pages."""

COMPARE_UPDATED = "2026-12-27"

LINK = 'class="font-medium text-signal-deep underline decoration-signal/40 underline-offset-4 hover:decoration-signal"'

COMPARE_CARDS = [
    (
        "candibly-vs-voicemail.html",
        "Candibly vs voicemail",
        "Voicemail is free and built into your phone. Here is what it handles well, and where missed callers hang up instead of leaving a message.",
    ),
    (
        "candibly-vs-answering-service.html",
        "Candibly vs a live answering service",
        "Live operators bring human judgment on hard calls. Here is how per-call pricing, response speed, and after-hours coverage compare.",
    ),
    (
        "candibly-vs-receptionist.html",
        "Candibly vs hiring a receptionist",
        "A full-time receptionist does far more than answer phones. Here is where a person wins and how shops cover the gaps they cannot.",
    ),
]

COMPARE_PAGES = {
    "candibly-vs-voicemail.html": {
        "name": "Candibly vs voicemail",
        "title": "Candibly vs Voicemail for Home Service Shops | Candibly",
        "desc": "Compare an AI receptionist with voicemail for home service calls. See the trade-offs on cost, after-hours bookings, and when voicemail is still enough.",
        "eyebrow": "Comparison",
        "h1": "Candibly vs voicemail",
        "sub": "Voicemail is already on your phone. Here is when that is enough, and when it costs you jobs.",
        "answer": (
            "Voicemail records a message for free after your phone rings out. "
            "Candibly picks up right away, asks for the name, address, job type, urgency, and preferred time, "
            "books the visit, and texts your dispatcher a summary."
        ),
        "rows": [
            ("How it answers", "Answers right away, 24/7, nights and weekends included.", "Plays a greeting and asks the caller to leave a message."),
            ("Collects job details", "Asks for name, address, job type, urgency, and preferred time on every call.", "Only captures what the caller chooses to say."),
            ("Books the job", "Books the appointment while the caller is on the line.", "No. You have to call back to schedule."),
            ("Notifies your team", "Texts your dispatcher a summary when the call ends.", "Saves a recording or transcript you have to check."),
            ("Simultaneous calls", "Can take more than one call at the same time.", "Usually takes messages without blocking other callers."),
            ("Cost and contract", "Month to month, no setup fee, no contract. Price depends on call volume.", "Included with your phone plan at no extra cost."),
            ("Setup time", "Usually 24 to 48 hours. You keep your number and forward calls.", "Already turned on with most phone plans."),
            ("CRM or field-service sync", "Not yet. Sends a text summary to your dispatcher.", "No."),
        ],
        "other_wins_h2": "Where voicemail wins",
        "other_wins": [
            ("It costs nothing extra", "Voicemail is already built into almost every cell and business phone plan. If you get only a handful of missed calls a week, paying for another tool may not make sense yet."),
            ("Nothing to set up or test", "You record a short greeting and you are done. There are no forwarding rules to check or call flows to review."),
            ("Low-urgency callers do not mind", "Vendors, existing customers with a simple question, and billing calls often leave a message and wait for a callback the next morning."),
            ("Some callers dislike talking to software", "A few people prefer leaving a short note for a person rather than answering questions from an AI."),
        ],
        "candibly_wins_h2": "Where Candibly wins",
        "candibly_wins": [
            ("Callers who will not wait for a callback", "If a pipe is leaking or the AC quit in July, callers often hang up on voicemail and call the next contractor on the list."),
            ("Complete intake before you call back", "Instead of a vague message saying 'call me about my roof', your dispatcher gets a text with the name, address, job type, urgency, and preferred time."),
            ("Booking happens on the first call", "Candibly asks for a preferred time and books the visit while the caller is still on the phone, so there is less phone tag."),
            ("After-hours and busy-stretch coverage", "When your crew is on a job or the office is closed, calls are answered instead of stacking up in a voicemail box."),
        ],
        "fit_h2": "Which one fits your shop?",
        "fit_other": "Stick with voicemail if your phone is mostly answered in person, your missed calls are mostly non-urgent, or you are not ready to spend money on call handling.",
        "fit_candibly": "Consider Candibly if missed calls happen during jobs, nights, or weekends, and you want callers booked with structured job details before they dial someone else.",
        "faqs": [
            ("Do I have to turn off voicemail to use Candibly?", "No. You keep your existing phone number and forward the calls you miss, such as after hours or when no one picks up. You can test forwarding and turn it off through your carrier at any time."),
            ("What if a caller has a quick non-job question?", "Candibly answers using the hours, service area, and rules you give during setup. If it cannot help, your dispatcher gets a text with the caller's details so a person can follow up."),
            ("Is Candibly better than an iPhone Live Voicemail?", f'iPhone <a {LINK} href="https://support.apple.com/guide/iphone/set-up-voicemail-iph3c99490e/ios">Live Voicemail</a> transcribes a message as the caller speaks so you can read it in real time, which is free and handy if you are near your phone. It still does not ask follow-up questions or book a visit.'),
        ],
        "cta_h2": "Hear how Candibly answers instead of voicemail",
        "cta_p": "Play the recorded call on the homepage or book a short demo to test it with your own questions.",
    },
    "candibly-vs-answering-service.html": {
        "name": "Candibly vs answering service",
        "title": "AI Receptionist vs Live Answering Service | Candibly",
        "desc": "Compare an AI receptionist with a live answering service. Honest look at pricing models, human judgment, intake consistency, and after-hours calls.",
        "eyebrow": "Comparison",
        "h1": "Candibly vs a live answering service",
        "sub": "Both answer your phone when you cannot. The real difference is human judgment versus speed, consistency, and cost structure.",
        "answer": (
            "A live answering service puts a real person on the line who works from your script. "
            "Candibly uses AI to answer 24/7, collect the same intake fields, book the visit, "
            "and text your dispatcher a summary when the call ends."
        ),
        "rows": [
            ("Who answers", "AI receptionist configured for your trade and rules.", "Live human operators answering for multiple businesses."),
            ("Availability", "24/7, including nights, weekends, and holidays.", "Many services offer 24/7 coverage, though some charge more after hours."),
            ("Simultaneous calls", "Takes multiple calls at once with no hold time.", "Depends on how many operators are free when calls spike."),
            ("Intake consistency", "Asks the same fields on every call: name, address, job type, urgency, preferred time.", "Follows a script, though quality varies by operator."),
            ("Complex or upset callers", "Best for standard intake, booking, and routing. Escalates edge cases.", "Stronger when a caller is frustrated or has an unusual situation."),
            ("Published example pricing", "Month to month, no setup fee, no contract. Ask on a demo for your volume.", f'Varies by provider. For example, <a {LINK} href="https://smith.ai/pricing/receptionists">Smith.ai lists</a> $300/month for 30 live calls, $810/month for 90 calls, and $2,100/month for 300 calls.'),
            ("Setup time", "Usually 24 to 48 hours.", "Often a few days to a couple of weeks depending on script setup."),
            ("CRM or field-service sync", "Not yet. Texts your dispatcher a summary.", "Some live services offer CRM integrations on select plans."),
        ],
        "other_wins_h2": "Where a live answering service wins",
        "other_wins": [
            ("Human empathy on stressful calls", "A homeowner dealing with a burst pipe or an electrical outage is often anxious. A calm, experienced person handles upset or rambling callers better than software."),
            ("Unusual requests and judgment calls", "When a caller asks something outside your normal script, a live operator can think on their feet and ask sensible follow-up questions."),
            ("Callers who want a person", "Some customers simply hang up if they think they are talking to an AI. A live answering service avoids that friction."),
            ("Established integrations at some providers", "Candibly does not connect to CRMs or field-service software yet. Some live answering services already push call notes into outside tools."),
        ],
        "candibly_wins_h2": "Where Candibly wins",
        "candibly_wins": [
            ("No hold queue during call spikes", "When a storm hits or the first heat wave arrives, multiple calls come in at the same time. Candibly answers them side by side instead of putting callers on hold."),
            ("The same questions on every single call", "You do not have to worry about a new operator skipping the address or forgetting to ask whether the leak is active."),
            ("Booking and dispatch text together", "Candibly asks for a preferred time, books the visit, and texts your dispatcher the summary right after the call ends."),
            ("Month-to-month with no setup fee", "No long-term contract and no upfront onboarding fee, so you can try it for your shop and cancel anytime."),
        ],
        "fit_h2": "Which one fits your shop?",
        "fit_other": "A live answering service fits well if your callers expect a person every time, your calls often need judgment outside a script, or you already need direct CRM integration today.",
        "fit_candibly": "Candibly fits well if you want fast, consistent intake and booking 24/7, especially during busy stretches when multiple calls arrive at once, with month-to-month terms.",
        "faqs": [
            ("How much does a live answering service cost?", f'Pricing varies by provider and whether they bill per call or per minute. As one published example, <a {LINK} href="https://smith.ai/pricing/receptionists">Smith.ai’s virtual receptionist page</a> lists $300/month for 30 calls ($11.50 overage), $810/month for 90 calls ($10.50 overage), and $2,100/month for 300 calls ($8.50 overage).'),
            ("Will callers know Candibly is an AI?", "Some will, some won't. Listen to the recorded booking call on the homepage and judge how it sounds. If you want callers told at the start, ask us about the greeting on the demo."),
            ("Can I use Candibly only after hours?", "Yes. Many shops keep their existing team or answering setup during the day and forward only after-hours, weekend, or unanswered calls to Candibly."),
        ],
        "cta_h2": "Compare it with a real recorded call",
        "cta_p": "Listen to how Candibly handles an after-hours booking call, then book a demo to ask about your call volume.",
    },
    "candibly-vs-receptionist.html": {
        "name": "Candibly vs receptionist",
        "title": "AI Receptionist vs Hiring a Receptionist | Candibly",
        "desc": "Should you hire a full-time receptionist or use an AI receptionist? Compare coverage hours, non-phone work, hiring costs, and how shops use both.",
        "eyebrow": "Comparison",
        "h1": "Candibly vs hiring a receptionist",
        "sub": "A great office receptionist is hard to beat. They are also a full-time hire who still goes home at five.",
        "answer": (
            "Hiring a receptionist gives you a dedicated teammate who handles phones, customers, paperwork, and office tasks during business hours. "
            "Candibly only handles inbound calls—but it covers nights, weekends, holidays, and busy spikes with no contract and no setup fee."
        ),
        "rows": [
            ("Hours covered", "24/7, including nights, weekends, and holidays.", "Typically one 40-hour shift, Monday to Friday."),
            ("Simultaneous calls", "Handles multiple inbound calls at once.", "One live call at a time; others wait on hold or go to voicemail."),
            ("Tasks beyond the phone", "No. Only answers inbound calls, books, and texts a summary.", "Yes. Estimates, invoicing, walk-ins, scheduling crews, and office admin."),
            ("Relationship with repeat callers", "Follows your rules, but does not build real personal rapport.", "Gets to know regular customers, vendors, and your crew."),
            ("Hiring and training", "Setup usually takes 24 to 48 hours.", "Recruiting, interviewing, onboarding, payroll, and backup for sick days."),
            ("Cost structure", "Month to month, no setup fee, no contract. Cancel anytime.", "Ongoing salary plus payroll taxes, benefits, and paid time off."),
            ("Urgent call handling", "Follows the emergency rules you set and can route urgent calls.", "Uses judgment and knows your team personally."),
            ("CRM or field-service sync", "Not yet. Texts your dispatcher a summary.", "Can type directly into whatever software your office uses."),
        ],
        "other_wins_h2": "Where hiring a receptionist wins",
        "other_wins": [
            ("Everything that happens off the phone", "A receptionist chases estimates, sends invoices, greets walk-ins, coordinates parts, and keeps the office running. An AI receptionist only answers calls."),
            ("Real judgment and customer relationships", "Regular customers love hearing a familiar voice who knows their property, their pets, and the last time your crew was out."),
            ("Typing directly into your software", "A person can update your CRM, dispatch board, and spreadsheets without waiting for integrations to be built."),
            ("Complex scheduling puzzles", "If a job needs two techs, a special truck, and a permit check before confirming a slot, a human dispatcher handles that far better."),
        ],
        "candibly_wins_h2": "Where Candibly wins",
        "candibly_wins": [
            ("Nights, weekends, and holidays", "Emergency roofing, plumbing, and HVAC calls do not wait for 8 a.m. Monday. Candibly answers when the office is dark."),
            ("Zero hold time during busy stretches", "When three lines ring at once, a single person has to put two callers on hold. Candibly can take them side by side."),
            ("No sick days or turnover", "You do not lose phone coverage when someone is on vacation, out sick, or quits right before your busy season."),
            ("Faster to turn on and easier to stop", "Setup takes 24 to 48 hours with no setup fee and no contract. Hiring takes weeks and comes with ongoing payroll commitments."),
        ],
        "fit_h2": "Using both together",
        "fit_other": "Hire a receptionist when your shop has enough office work—dispatch, invoicing, estimates, and walk-ins—to keep a full-time person busy every day.",
        "fit_candibly": "Use Candibly alone if you are a small crew not ready for a full-time hire, or alongside your receptionist to catch overflow, lunch breaks, nights, and weekends.",
        "faqs": [
            ("We already have a receptionist. Do we still need Candibly?", "Only if calls are still going to voicemail after hours, at lunch, or when the line is busy. Forward just those missed calls and let your receptionist keep handling the rest."),
            ("Can Candibly replace a full-time office manager?", "No. Candibly answers inbound calls, collects job details, books visits, and texts a summary to your dispatcher. It does not handle invoicing, crew management, or walk-in customers."),
            ("What if I want to pause during a slow season?", "Candibly is month to month with no contract, so you can cancel anytime."),
        ],
        "cta_h2": "Cover the hours your office is closed",
        "cta_p": "Keep your team focused on jobs and office work. Book a demo to see how Candibly catches the calls that slip through.",
    },
}
