"""Copy for the six trade pages. build_pages.py turns each entry into a page.

Rules for editing:
- No sentence of eight words or more may appear on two trade pages
  (tools/seo_check.py enforces it).
- Only describe what the product does today. Routing rules and intake
  questions are written as the starting point we suggest, because the owner
  sets the final ones.
- Text may contain HTML. Outside facts need a link to a primary source.
"""


def src(url, text):
    return ('<a class="font-medium text-signal-deep underline decoration-signal/40 underline-offset-4 '
            f'hover:decoration-signal" href="{url}">{text}</a>')


NSSL_STORMS = "https://www.nssl.noaa.gov/education/svrwx101/thunderstorms/"
NSSL_HAIL = "https://www.nssl.noaa.gov/education/svrwx101/hail/"
NHC = "https://www.nhc.noaa.gov/climo/"
ENERGY_STAR = "https://www.energystar.gov/saveathome/heating-cooling/maintenance-checklist"
READY_GAS = "https://www.ready.gov/safety-skills"
READY_OUTAGE = "https://www.ready.gov/power-outages"
READY_STORM = "https://www.ready.gov/thunderstorms-lightning"
READY_FLOOD = "https://www.ready.gov/floods"
EPA_CO = "https://www.epa.gov/indoor-air-quality-iaq/carbon-monoxides-impact-indoor-air-quality"
EPA_MOLD = "https://www.epa.gov/mold/brief-guide-mold-moisture-and-your-home"
EPA_SPRINKLER = "https://www.epa.gov/watersense/sprinkler-spruce"
EPA_SALT = "https://www.epa.gov/snep/winter-coming-and-it-tons-salt-our-roads"
RED_CROSS = ("https://www.redcross.org/get-help/how-to-prepare-for-emergencies/"
             "types-of-emergencies/winter-storm/frozen-pipes.html")
AFDC = "https://afdc.energy.gov/fuels/electricity-charging-home"


TRADES_UPDATED = "2026-12-27"  # shown as lastmod in the sitemap

TRADES = {
    "roofing.html": dict(
        name="Roofing",
        title="AI Receptionist for Roofing Contractors | Candibly",
        desc="Candibly answers roofing calls day and night, asks about the leak or storm damage, and books the estimate while your crew is still up on the roof.",
        h1="AI receptionist for roofing companies",
        sub="Answer every roofing lead before another contractor does.",
        answer="Candibly is an AI receptionist that answers your roofing company's phone day and night. It finds out whether the caller has an active leak, storm damage or an old roof, takes the address, books the inspection and texts your office the details. Your crew stays on the roof and the caller still gets an answer.",
        calls_h2="Five calls every roofer gets",
        calls=[
            ("\"Water is coming through my ceiling\"", "The caller has a bucket on the floor. Candibly asks which room, how fast it is coming in, and whether the water is near a light or outlet. Your rules decide if that reaches your on-call person tonight or takes the first slot tomorrow."),
            ("\"We had hail last night, can you look?\"", "Most of these callers can't tell if the roof is hurt. Candibly takes the storm date and what they can see from the ground, like loose shingles or dented gutters, then books an inspection."),
            ("\"How much for a new roof?\"", "Candibly asks the age of the roof, the material and the number of stories, then sets up a visit with your estimator. The caller gets a date instead of a guess at the price."),
            ("\"My insurance adjuster is coming Thursday\"", "The date is what matters here. Candibly writes down the insurer and the appointment time so you can plan to be on site. Questions about coverage are best left to you."),
            ("\"A few shingles blew off\"", "Small repairs fill gaps between big jobs. Candibly notes how many shingles, which side of the house, and if there is any sign of water inside."),
        ],
        intake_h2="What to ask a roofing caller",
        intake_intro="This is the list we suggest starting with. Tell us what to add or cut during setup.",
        intake=[
            ("Is water getting inside right now?", "Separates tonight's problem from next week's."),
            ("What is the property address, and do you own it?", "A renter usually needs the landlord's approval first."),
            ("What kind of roof is it: shingle, tile, metal or flat?", "Sends the right crew and the right materials."),
            ("About how old is the roof?", "Hints at repair or replacement."),
            ("How many stories is the house?", "Tells you which ladder and safety gear to load."),
            ("When did the storm hit, if this is storm damage?", "You will need the date if there is a claim."),
            ("Have you filed an insurance claim?", "Shows whether an adjuster is involved yet."),
            ("When can someone be home for the inspection?", "Lets the visit go on the calendar."),
        ],
        route_h2="Which roof calls can't wait",
        urgent=["Water coming in during the call", "A ceiling that is sagging or bulging", "A tree or branch through the roof", "An opening left by wind with more rain on the way"],
        routine=["An old stain with no fresh water", "Hail checks when the inside is dry", "Replacement quotes", "Gutter, flashing and vent repairs"],
        route_note="A tarp job at 2 a.m. only makes sense if you offer one. If you don't, set the rule so night leaks get the first opening of the day, and callers hear that plainly.",
        season_h2="Storms set your call volume",
        season=[
            f"Roofing calls come in bursts. Thunderstorms are {src(NSSL_STORMS, 'most likely in spring and summer')}, mostly in the afternoon and evening, which is right when your office is closing. In the Atlantic and Gulf states, {src(NHC, 'hurricane season runs June 1 to November 30')} and peaks around September 10.",
            f"Hail has its own map. {src(NSSL_HAIL, 'Nebraska, Colorado and Wyoming')} usually see the most hailstorms. One bad evening can put a whole neighborhood on the phone at once, so decide early which streets and job types you want first.",
        ],
        receive_h2="What your office gets after a roofing call",
        receive="A text goes to whoever runs your schedule. An estimator can read it in the truck and know what to bring.",
        message=[("Job", "Active leak, back bedroom"), ("Roof", "Asphalt shingle, about 18 years, 2 stories"), ("Cause", "Wind and rain last night"), ("Insurance", "No claim filed yet"), ("Booked", "Inspection, tomorrow 8 to 10 am")],
        faq_h2="Roofing questions",
        faqs=[
            ("Can it tell a real roof emergency from an old stain?", "It goes by what the caller says. Water moving now, a sagging ceiling or a hole gets treated as urgent if that is your rule. It can't see the roof, so for unclear cases we suggest playing it safe and flagging the call."),
            ("Will it quote a price for a new roof?", "We suggest it doesn't. A fair number needs measurements and a look at the decking. Its job is to get your estimator in front of the homeowner."),
            ("What happens when a hailstorm sends everyone to the phone?", "Callers don't get a busy signal. Each one goes through the same questions, and you end up with a list you can sort by street, damage and urgency."),
            ("Can it handle calls about insurance claims?", "It can write down the insurer, the claim status and the adjuster's visit. It should not tell anyone what their policy covers. That talk belongs with you or their insurance company."),
            ("We do commercial flat roofs too. Does that work?", "Yes, if you tell us during setup. Commercial calls need different questions, such as the building's use, roof access and who can approve the work."),
            ("Can it turn away jobs we don't do?", "Give us your service area and the roof types you don't touch. Then a caller with a slate roof two counties away hears a clear no instead of waiting on a callback."),
        ],
        cta_h2="Turn missed roofing calls into booked estimates.",
        cta_p="Bring your worst storm week to the demo. We'll walk through how those calls would go.",
    ),

    "hvac.html": dict(
        name="HVAC",
        title="AI Receptionist for HVAC Companies, 24/7 | Candibly",
        desc="Candibly answers HVAC calls 24/7, takes down the system, the problem and the urgency, and books the repair or tune-up straight onto your calendar.",
        h1="AI receptionist for HVAC companies",
        sub="Book more HVAC jobs when the phone gets hot.",
        answer="Candibly is an AI receptionist for heating and cooling companies. It picks up around the clock, asks what the system is doing and who is in the house, then books the repair, tune-up or replacement quote. Your dispatcher gets a text with the unit, the symptom and the time window before a tech rolls.",
        calls_h2="Five HVAC calls and how each one goes",
        calls=[
            ("No cooling in a heat wave", "Candibly asks if the unit is running but blowing warm, or not starting at all. It also asks about babies, older adults or anyone sick at home, because that can move a call up your list."),
            ("No heat overnight", "It takes the thermostat reading, the fuel type and how long the heat has been off. If the caller mentions a gas smell or a carbon monoxide alarm, that is a safety call, not a service booking."),
            ("Time for a tune-up", "These callers are flexible. Candibly offers the slow days you want filled and notes the system type, so the tech brings the right filters and parts."),
            ("Repair or replace?", "The unit is 15 years old and just quit again. Candibly records its age, past repairs and what the owner hopes to do, then books a visit with someone who can quote a new system."),
            ("\"I'm on your maintenance plan\"", "Plan members expect to be looked after. Candibly takes the name on the plan and flags the call so your team can check the account and honor whatever you promised."),
        ],
        intake_h2="Intake questions for heating and cooling",
        intake_intro="A solid first draft for most HVAC shops. You approve the final version before calls go live.",
        intake=[
            ("Is it heating, cooling or airflow?", "Points the call at the right tech."),
            ("What is the system doing, or not doing?", "\"Won't start\" and \"blows warm\" are different visits."),
            ("What does the thermostat say right now?", "Shows how bad it is inside."),
            ("Is it a furnace, heat pump, central air or mini-split?", "Not every tech works on every type."),
            ("Do you know the brand and rough age?", "Helps with parts and warranty checks."),
            ("Is anyone at home very young, elderly or ill?", "Can raise the priority under your rules."),
            ("Where is the unit: attic, closet, roof or yard?", "Access changes how long the job takes."),
            ("Do you have a maintenance plan with us?", "Members may get different treatment."),
        ],
        route_h2="Emergency or next available?",
        urgent=["No heat in freezing weather", "No cooling with someone at risk in the home", "A burning smell from the air handler", "Water pouring from an indoor unit"],
        routine=["One room warmer than the rest", "Spring and fall tune-ups", "Thermostat swaps", "Quotes for a new system"],
        route_note=f"Gas and carbon monoxide sit above everything else. Ready.gov tells people who smell gas to {src(READY_GAS, 'get everyone out and call the gas company from a neighbor&#39;s home')}. The EPA lists {src(EPA_CO, 'leaking furnaces')} as a carbon monoxide source. We suggest those callers are told to leave and call 911 or the gas company before anything gets booked.",
        season_h2="Two rushes a year, and the quiet weeks between",
        season=[
            f"The first hot week and the first cold week are the hard ones. ENERGY STAR tells homeowners that {src(ENERGY_STAR, 'contractors get busy once summer and winter come')}, and to have cooling checked in spring and heating in fall.",
            "That advice is useful for your schedule. In March and September, have the AI offer tune-ups to every flexible caller. In July and January, hold the open slots for breakdowns and push routine work out a week or two.",
        ],
        receive_h2="What your dispatcher sees",
        receive="The text lands when the caller hangs up. It is short enough to read between two other calls.",
        message=[("Problem", "AC runs, blows warm air"), ("System", "Central air, about 12 years old"), ("Inside temp", "86 degrees"), ("Priority", "Infant at home"), ("Booked", "Repair, today 4 to 6 pm")],
        faq_h2="What HVAC owners ask us",
        faqs=[
            ("Can it troubleshoot a system over the phone?", "Not the way a tech would. Its job is to collect symptoms and book the visit. If you'd like callers asked simple things first, like checking the breaker or the filter, raise it at setup."),
            ("How do after-hours no-heat calls reach my on-call tech?", "You tell us what counts as an emergency and who is on call. Calls that match get routed to that person. Everything else is booked for normal hours."),
            ("Can it tell callers about our diagnostic fee?", "Tell us the fee and when it applies, and ask to hear it on the demo. Saying it up front saves an argument at the door."),
            ("What if the caller doesn't know what system they have?", "That happens all the time. Candibly takes what they do know, such as an outdoor unit or a flame in the closet, and the tech confirms the rest on site."),
            ("Does it work for commercial HVAC?", "It can take rooftop unit and light commercial calls if you want them. Add questions about the building, roof access hours and who signs the work order."),
            ("Can we use it only in peak season?", "Candibly is month to month, so you can. Many slow-season calls are tune-ups, though, and those keep techs busy when the weather is mild."),
        ],
        cta_h2="Keep HVAC calls moving from first ring to booked job.",
        cta_p="Tell us what your phones look like in July. We'll show you how Candibly would sort that day.",
    ),

    "plumbing.html": dict(
        name="Plumbing",
        title="AI Receptionist for Plumbing Contractors | Candibly",
        desc="Candibly answers plumbing calls day and night, sorts a burst pipe from a slow drain, and books the visit or alerts your on-call plumber by the rules.",
        h1="AI receptionist for plumbing companies",
        sub="Catch urgent plumbing calls before they become lost revenue.",
        answer="Candibly is an AI receptionist for plumbers. It answers when you're under a sink, asks if the water is still running and whether it can be shut off, then books the job or passes a true emergency to your on-call plumber. You get a text with the address, the fixture and what went wrong.",
        calls_h2="Five plumbing calls, start to finish",
        calls=[
            ("Burst pipe or major leak", "First question: is the water still running? Next: have they found the main shutoff? Candibly gets the address early, in case the caller has to drop the phone, and follows your emergency rule."),
            ("Sewage coming up", "Candibly asks which drains are affected. One slow sink is a clog. Every drain in the house backing up points to the main line, and your plumber needs to know that before loading the van."),
            ("No hot water", "It asks gas or electric, tank or tankless, the age, and if there is water around the base. A leaking tank gets a faster slot than one that has simply gone cold."),
            ("Toilet, faucet or disposal", "Bread and butter work. Candibly finds out if it's a repair or a new install, if the customer already bought the part, and what time suits them."),
            ("Repipe or remodel quote", "Bigger jobs need a site visit. Candibly takes the size of the house, the pipe material if known, and whether a builder is involved, then books your estimator."),
        ],
        intake_h2="The plumbing intake sheet",
        intake_intro="Eight questions cover most calls. Swap in your own wording when we set up your line.",
        intake=[
            ("Is water running or leaking right now?", "Decides how fast someone has to move."),
            ("Can you reach the main shutoff, and is it off?", "A closed valve turns a crisis into a repair."),
            ("Which fixture or room is it?", "Narrows the parts and tools."),
            ("Is it one drain or all of them?", "Tells a branch clog from a main line problem."),
            ("Is the water clear, or is it sewage?", "Changes the gear and the cleanup."),
            ("Is it a house, condo or rental?", "Shared walls and landlords add steps."),
            ("Is there a cleanout, and do you know where?", "Saves time on drain jobs."),
            ("Is there parking for a van, a gate or a dog?", "Avoids a wasted trip."),
        ],
        route_h2="Wake the plumber, or book the morning?",
        urgent=["Water that can't be shut off", "Sewage inside the building", "A leak near the electrical panel", "No water at all in an occupied home"],
        routine=["A drip caught in a bucket", "One slow drain", "A running toilet", "Fixture installs and quotes"],
        route_note=f"Speed matters with water. The EPA says mold usually won't grow if wet areas are {src(EPA_MOLD, 'dried within 24 to 48 hours')}, so a leak that starts Friday night shouldn't sit in voicemail until Monday. For a gas smell near a water heater, we suggest the caller hears one thing: get out and call the gas company.",
        season_h2="Cold snaps, holidays and full houses",
        season=[
            f"Freezing nights bring the worst plumbing calls. The Red Cross says the pipes that freeze most often are {src(RED_CROSS, 'outdoor hose bibs, sprinkler lines, and pipes in unheated basements, attics and garages')}. Many of those breaks show up later, when things thaw and the water starts to flow.",
            "Other spikes follow people, not weather. Big holiday meals are hard on kitchen drains, and a house full of guests finds the weak toilet. If your office closes that week, check your emergency rule before you leave.",
        ],
        receive_h2="The text your plumber gets",
        receive="No voicemail to decode and no pen needed. The basics arrive in one message.",
        message=[("Problem", "Main line backup, all drains"), ("Water", "Sewage in downstairs tub"), ("Shutoff", "Found, closed"), ("Access", "Cleanout by side fence, dog in yard"), ("Status", "Urgent, on-call plumber alerted")],
        faq_h2="Plumbers want to know",
        faqs=[
            ("Will it tell a panicked caller how to shut off the water?", "It can ask if the main valve is closed. How much more it should say is your call, because a wrong step on an old valve can make things worse. Decide the wording with us at setup."),
            ("Can it tell a clog from a sewer main problem?", "It asks how many drains are affected and what is coming up. That is enough to sort most calls. Your plumber still makes the diagnosis on site."),
            ("What if two pipes burst at the same time across town?", "Both callers get answered. You then see both addresses and both shutoff answers, so you can choose who to visit first."),
            ("Can it weed out price shoppers?", "It won't be rude to them. It asks about the job and offers a time. People who only want a number over the phone tend to say so, and that shows up in your notes."),
            ("Do you handle calls from property managers?", "Yes. Those need the unit number, the tenant's contact and who pays the bill. Let us know if you have managers whose calls should always come first."),
            ("Can it cover nights only, while my office does days?", "Yes. Forward your line when the office closes and take it back in the morning. Plenty of plumbing emergencies happen in that gap."),
        ],
        cta_h2="Make every plumbing call easier to capture and route.",
        cta_p="Describe your last 2 a.m. call. We'll show you how Candibly would have taken it.",
    ),

    "electrical.html": dict(
        name="Electrical",
        title="AI Receptionist for Electrical Contractors | Candibly",
        desc="Candibly answers calls for electricians 24/7, flags the ones that sound unsafe, and books panel, lighting and EV charger work onto your calendar.",
        h1="AI receptionist for electrical companies",
        sub="Keep electrical service calls organized from the first ring.",
        answer="Candibly is an AI receptionist for electrical contractors. It answers every call, listens for danger signs like burning smells or sparks, and sorts those from everyday work such as outlets, lighting, panels and EV chargers. Safe jobs go on the calendar. Risky ones follow the emergency plan you gave us.",
        calls_h2="Five calls electricians take every week",
        calls=[
            ("Something smells like it's burning", "This one skips the small talk. Candibly asks if there is smoke, heat or sparking now. Flames or smoke mean 911 first. After that, your emergency rule takes over."),
            ("Half the house has no power", "Candibly asks if the neighbors are out too. If they are, the utility is the right call. If they aren't, it asks which rooms are dead and whether any breaker has tripped."),
            ("The breaker keeps tripping", "It finds out which circuit, what was plugged in, and if anything new was added. A space heater on an old bedroom circuit is a very different visit from a panel that hums."),
            ("I bought an electric car", "Candibly asks where the car parks, how far that is from the panel, and if the charger is already in the garage. Then it books a site visit."),
            ("We need a panel upgrade", "Often this comes from a home sale, an insurer or a remodel. Candibly asks what is driving it and if there is a deadline, so your estimator can plan around the permit."),
        ],
        intake_h2="Questions that make an electrical call safe to book",
        intake_intro="Safety comes first in this list on purpose. We build your version from it.",
        intake=[
            ("Do you see smoke, sparks or scorch marks?", "Anything here jumps the line."),
            ("Do you smell burning, or feel heat at an outlet?", "A warning sign even if the lights still work."),
            ("Is the power out everywhere or only in part?", "Splits a utility outage from a house fault."),
            ("Is there water near the outlets or panel?", "Changes what the caller should touch: nothing."),
            ("What is the job: repair, new install or inspection fix?", "Picks the right electrician and time slot."),
            ("Roughly when was the home built?", "Older wiring needs a longer visit."),
            ("Do you have an inspection or closing date?", "Real deadlines need to be seen early."),
            ("Are you the owner, a tenant or the builder?", "Permits and approval depend on it."),
        ],
        route_h2="When an electrical call jumps the line",
        urgent=["A burning smell or a hot outlet", "Sparks from a panel, switch or fixture", "Wet wiring after a leak or flood", "No power in one home while the street is lit"],
        routine=["A single dead outlet", "New lights and ceiling fans", "EV charger and generator quotes", "Fixes from a home inspection report"],
        route_note=f"Some calls aren't yours to fix. Ready.gov says fallen power lines should be {src(READY_STORM, 'reported immediately')}, and people should {src(READY_FLOOD, 'not touch electrical equipment that is wet')} or while standing in water. We suggest sending line-down calls straight to the utility and 911.",
        season_h2="Outages, heat waves and EV chargers",
        season=[
            f"Storms drive two waves of calls. First come the outages, then a week of generator questions. Ready.gov warns that generators belong {src(READY_OUTAGE, 'outdoors and away from windows')}, a good reason for those buyers to want a proper hookup from a licensed electrician.",
            f"Heat brings the second kind of rush, when window units and old circuits meet. EV charger work doesn't follow the weather at all. The Department of Energy notes that some homes {src(AFDC, 'may lack the electric capacity for Level 2 charging')} and that permits may be required, so those calls often grow into panel jobs.",
        ],
        receive_h2="What reaches your phone after the call",
        receive="You see the safety answers at the top, then the scope. Nobody has to ring back just to find out what the job is.",
        message=[("Safety", "No smoke, no heat, no water"), ("Job", "Level 2 EV charger, garage"), ("Panel", "Same wall, about 15 feet away"), ("Home", "Built 1978, owner on call"), ("Booked", "Site visit, Wednesday 1 to 3 pm")],
        faq_h2="Electricians ask, we answer",
        faqs=[
            ("Is it safe to let an AI take electrical emergencies?", "Treat it as the person who answers, not the person who decides. You write the danger list. Anything on it should go to a human, and a caller in danger should hear one instruction: hang up and dial 911. Fixing wiring by phone is off the table."),
            ("How does it know if it's the utility's problem?", "It asks whether neighbors are dark too. That one answer settles many outage calls and saves you a truck roll."),
            ("Can it qualify EV charger leads?", "Yes. Parking spot, distance to the panel, home age and whether the charger is bought are enough for a useful first visit."),
            ("Will it tell people to reset a breaker?", "Only if you want that. Some shops are happy with one reset. Others would rather nobody touch the panel. Pick one and we'll set it that way."),
            ("We mostly work for builders. Is this any use?", "It can take the job site, the phase of work and the site contact. If homeowners are not your market, it can say so politely."),
            ("Can it explain permits to customers?", "Keep that with your team. Rules change from city to city. It can note that a customer asked, so whoever visits comes prepared."),
        ],
        cta_h2="Give every electrical caller a clear next step.",
        cta_p="Bring your list of danger words. We'll go through how each one should be handled.",
    ),

    "landscaping.html": dict(
        name="Landscaping",
        title="AI Receptionist for Landscaping Companies | Candibly",
        desc="Candibly answers landscaping and lawn care calls while your crews are outside, takes the property details, and books estimates on your calendar.",
        h1="AI receptionist for landscaping companies",
        sub="Book more landscaping estimates while your crews stay in the field.",
        answer="Candibly is an AI receptionist for landscaping and lawn care companies. While mowers and blowers are running, it answers the phone, learns whether the caller wants weekly mowing, a cleanup or a new patio, and books the estimate. You get a text with the property, the job and when they want it done.",
        calls_h2="Five landscaping calls that ring while you mow",
        calls=[
            ("\"Do you mow in my neighborhood?\"", "Route density pays the bills. Candibly checks the address against your service area, asks lot size and how often they want service, and books a look at the yard."),
            ("\"The yard is a mess, can you clean it up?\"", "One-time cleanups vary a lot. Candibly asks about leaves, beds, brush and hauling, and how soon it has to be done. A house going on the market has a date attached."),
            ("\"My sprinklers are flooding the driveway\"", "Candibly asks if the system can be turned off at the controller or valve, and which zone is acting up. A stuck zone is as close as this trade gets to an emergency."),
            ("\"We want a patio\"", "This is the call you don't want in voicemail. Candibly takes the rough size, the material they have in mind, their budget range if they'll share it, and a time for a design visit."),
            ("\"You skipped my house this week\"", "Existing customers call too. Candibly takes the name, the address and the complaint, then texts your office so a person can put it right the same day."),
        ],
        intake_h2="What to find out before you drive to an estimate",
        intake_intro="Good answers here mean fewer wasted trips. Trim or grow the list to match the work you want.",
        intake=[
            ("What is the address, and roughly how big is the lot?", "Tells you if it fits a route."),
            ("Is this ongoing care or a one-time job?", "Weekly accounts and projects go to different people."),
            ("What do you want done?", "Mowing, beds, trees, irrigation, stone or snow."),
            ("Is it a home, an HOA or a business?", "Commercial work needs bids and proof of insurance."),
            ("Is there a gate, and how wide is it?", "A 36-inch gate won't take a 48-inch mower."),
            ("Any pets, slopes or sprinkler heads to know about?", "Protects your crew and their yard."),
            ("Do you have a budget in mind for the project?", "Sorts a refresh from a full rebuild."),
            ("When would you like it finished?", "Parties, sales and seasons set the pace."),
        ],
        route_h2="Few emergencies, but some can't sit",
        urgent=["A sprinkler line that won't shut off", "A limb down across a drive or walkway", "Snow or ice at a business before opening", "A commercial client with a complaint"],
        routine=["Mowing and maintenance quotes", "Mulch, planting and bed work", "Patio and retaining wall designs", "Spring and fall cleanups"],
        route_note="Tree limbs touching a power line are for the utility, not a landscaper. We suggest saying that clearly and ending the booking there.",
        season_h2="Your year in phone calls",
        season=[
            "Spring is the crush. Everyone notices the yard on the same warm Saturday, and your crews are already out. Whoever answers that weekend can fill a mowing route for the whole season.",
            f"Irrigation calls follow close behind. The EPA suggests homeowners {src(EPA_SPRINKLER, 'inspect their sprinkler system before they ramp up watering')}, which makes early spring the time to offer startups. Fall means leaves and winterizing. In snow country, a storm forecast makes the phone jump again, so switch your questions to plowing before the first one arrives.",
        ],
        receive_h2="What lands on your phone in the field",
        receive="Read it at the next stop. You'll know if it's a five-minute quote or a project worth an evening visit.",
        message=[("Job", "Weekly mowing plus spring cleanup"), ("Property", "Home, about a quarter acre, corner lot"), ("Access", "Side gate, 42 inches, friendly dog"), ("Timing", "Wants to start by April 1"), ("Booked", "Estimate, Friday 5 pm")],
        faq_h2="Good questions from landscapers",
        faqs=[
            ("Can it give a mowing price by lot size?", "If you have flat rates, bring them to the demo and ask how they'd be quoted. If every yard is different, have it book the estimate and leave pricing to you."),
            ("How does it keep me from quoting tiny jobs?", "Set a minimum. Tell us the smallest job you'll take, and callers below it can be told kindly that it isn't a fit."),
            ("Does it make sense for a two-person crew?", "That's when it helps most. Nobody is in an office, and you can't hear a phone over a trimmer. The call gets answered and you read the text at lunch."),
            ("Can we change the script from mowing to snow?", "Yes. Send us the new services and questions when the season turns. Do it a few weeks early so it's ready for the first storm."),
            ("Will it separate design projects from lawn care?", "Yes, that's one of the first things it asks. A patio lead can go to the owner while a mowing lead goes to whoever plans routes."),
            ("What about calls from HOAs and property managers?", "They get their own questions: number of sites, contract dates and who collects bids. Those accounts are worth a quick personal callback."),
        ],
        cta_h2="Keep landscaping leads from sitting in voicemail.",
        cta_p="Show us the services you want more of. We'll shape the questions to bring those in.",
    ),

    "auto-detailing.html": dict(
        name="Auto detailing",
        title="AI Receptionist for Auto Detailing Shops | Candibly",
        desc="Candibly answers detailing calls while your hands are on a car, asks about the vehicle and the package, and books the job in the shop or on the road.",
        footer="An AI receptionist for US auto detailers. Shop and mobile bookings answered, qualified and scheduled, evenings and weekends included.",
        h1="AI receptionist for auto detailing companies",
        sub="Book more detailing jobs while your team stays on the vehicles.",
        answer="Candibly is an AI receptionist for auto detailers, both shops and mobile rigs. It picks up while you're polishing, asks about the vehicle, its condition and the service wanted, and puts the job in an open slot. You get a text with the car, the package and the location, so you arrive ready.",
        calls_h2="Five detailing calls worth answering",
        calls=[
            ("The full detail", "The most common request, and the vaguest. Candibly asks what \"full\" means to the caller, inside, outside or both, and what shape the car is in, so the time slot fits the work."),
            ("Ceramic coating", "High-ticket and full of questions. Candibly asks if the paint is new or has swirls, where the car is parked, and whether they've had coating before. Then it books a look at the paint."),
            ("Mobile appointment", "Location is everything. Candibly gets the address, asks about shade, water and power, and checks that there's room to work around the vehicle."),
            ("Stains, smells and pet hair", "A spilled milkshake is not the same as a flooded floor. Candibly asks what happened, when, and which seats, so you can judge whether it's an extractor job or a longer stay."),
            ("Fleet or dealership work", "One call could be 20 vans. Candibly takes the count, the vehicle types, how often they need service and who approves it, and marks the call for the owner."),
        ],
        intake_h2="Vehicle questions that set the right slot",
        intake_intro="Use these as a base. Coating studios and mobile washers will each want their own changes.",
        intake=[
            ("What is the year, make and model?", "A coupe and a three-row SUV need different time."),
            ("Inside, outside or both?", "Turns \"a detail\" into a real package."),
            ("How would you describe its condition?", "Pet hair, sand, smoke and stains all add hours."),
            ("What color is the paint, and any scratches or swirls?", "Dark paint shows more and may need correction."),
            ("Should we come to you, or will you drop it off?", "Sets travel time or shop space."),
            ("For mobile: is there water, power and shade?", "Tells you what to load on the rig."),
            ("Is there an event or a sale date coming up?", "Weddings and trade-ins won't move."),
            ("How did it get wet, if there's water inside?", "Clean water and flood water are different jobs."),
        ],
        route_h2="Rush jobs and regular bookings",
        urgent=["Water inside the car, still wet", "Fresh paint, tar or sap on the body", "A car needed today for a sale or event", "A fleet manager ready to start"],
        routine=["Maintenance washes", "Full details with no deadline", "Coating and correction consults", "Gift card and package questions"],
        route_note="Nobody's safety is on the line here, so urgent means \"text me now\" instead of \"wake me up.\" Pick the hours when a rush text is welcome, and let the rest wait for morning.",
        season_h2="Salt, pollen, road trips and gifts",
        season=[
            f"In snow states, winter leaves a mess behind. The EPA notes that road salt has {src(EPA_SALT, 'corrosive effects on cars and trucks')}, so the first warm week brings people asking for an undercarriage rinse and a deep clean.",
            "After that come pollen, graduation parties and summer trips, then sand and crushed snacks in September. December is gift season. Rain works the other way for mobile crews, since one wet day means a string of calls to move bookings, all while you're trying to rebuild the week.",
        ],
        receive_h2="What you see when you put the polisher down",
        receive="One text per call, with the car first. Glance at it between panels and carry on.",
        message=[("Vehicle", "2021 Tahoe, black"), ("Service", "Full detail, inside and out"), ("Condition", "Dog hair, light swirls"), ("Where", "Mobile, driveway, water and power on site"), ("Booked", "Saturday, 9 am to 1 pm")],
        faq_h2="Detailers ask about this",
        faqs=[
            ("Can it explain my packages?", "Send us your package list and what each one includes. It can then describe them the way you do, so the caller picks before you ever pick up a towel."),
            ("Does it know how long each job takes?", "It uses the times you give it. A sedan wash and a paint correction shouldn't take the same slot, so set a length for each service and vehicle size."),
            ("How does it deal with rain and rescheduling?", "Callers who want to move a mobile job can ask for a new time, and you get the change by text. Have a rain policy ready so everyone hears the same thing."),
            ("Will it promise that a scratch will come out?", "It shouldn't, and we suggest a rule for that. Nobody can judge a scratch by phone. It books an inspection and you make the call in good light."),
            ("I work alone out of a van. Is it worth it?", "Think about what you do now when the phone rings mid-job. If you stop, the work suffers. If you don't, the booking may go elsewhere. This covers that moment."),
            ("Can it sort coating clients from quick washes?", "Yes, by service, vehicle and paint condition. You can have coating leads sent to you personally and let simple washes book themselves."),
        ],
        cta_h2="Keep detailing calls moving from question to booked slot.",
        cta_p="Send your package list before the demo and hear how we'd set it up.",
    ),
}
