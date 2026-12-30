"""Track-day guides for trackyapp.eu/guides/ (Growth, 20 December 2026).

Each guide answers what drivers search for (Google Keyword Planner, US + UK + Australia, 20 Dec 2026: "track day",
"hpde", "racing line", "trail braking" and "lap timer" 1k-10k searches a month; "track day for beginners",
"how to prepare for a track day", "braking points", "how to read telemetry" 100-1k).
Rules: general, widely accepted driving and preparation advice only; no invented figures; the organiser's and the
circuit's own rules always come first, and every guide says so. Tracky's own claims match the app and the store pages.
"""

UPDATED = "2026-12-20"
UPDATED_TEXT = "20 December 2026"

CATEGORIES = [("start", "Start here"), ("driving", "Drive faster"), ("prep", "Car preparation and mods"),
              ("data", "Lap timing and data"), ("compare", "Lap timers compared"), ("tested", "Equipment we tested")]
CATEGORY_BLURBS = [
    ("start", "New to track days? How the day works, what to bring and the rules on track."),
    ("driving", "Technique that finds time: lines, braking, vision and how to use your laps to learn."),
    ("prep", "What to check, change and pack before the car goes on track, starting with the changes that matter most."),
    ("data", "How lap timers, GPS receivers and car data work, and how to read what they record."),
    ("compare", "Tracky beside other lap timers, from their makers' own pages, and where each is the better choice."),
    ("tested", "Gear we have used with Tracky ourselves: how we tested it, what we measured, what it does well and where something else is better."),
]

GUIDES = [
dict(
 slug="first-track-day",
 category="start",
 nav="First track day",
 title="Your first track day: a complete beginner's guide (and what HPDE means)",
 h1="Your first track day",
 desc="What a track day is, how HPDE and open pit lane days work, what happens on the day, the flags, overtaking rules and how to get faster safely.",
 lede="A track day is a day when you drive your own car on a real circuit, with no race and no stopwatch against anyone else. This guide covers how the day works, what to expect and how to make the most of your first one.",
 keywords=["track day", "what is a track day", "first track day", "track day for beginners", "hpde"],
 body="""
<h2 id="what">What is a track day?</h2>
<p>A track day is an organised day on a race circuit for ordinary drivers in their own cars (or bikes). It is not a race: there is no grid, no winner and no lap time that counts. You drive at your own pace, in sessions shared with other drivers of a similar level, with marshals, flags and medical cover in place.</p>
<p>In the United States the same idea is often called <strong>HPDE</strong>, High Performance Driving Education. HPDE days are run by clubs and organisers in groups by experience, and beginners normally drive with an instructor in the passenger seat. In the UK, Europe and Australia, track days are often <strong>open pit lane</strong> (you go out whenever you like during the day) or run in <strong>sessions</strong> by experience group.</p>

<h2 id="who">Who can do one?</h2>
<p>Anyone with a full driving licence and a roadworthy car can usually book a track day. You do not need a race licence, a race car or previous experience. Most organisers ask for:</p>
<ul>
<li>a valid driving licence (bring the card on the day),</li>
<li>a helmet that meets the standard the organiser names (many hire them out),</li>
<li>a car in good mechanical condition, usually checked at the start of the day,</li>
<li>a car that meets the circuit's noise limit, which differs from track to track.</li>
</ul>
<p>Read your organiser's rules before you book: they decide the details, not this guide.</p>

<h2 id="day">How the day works</h2>
<ol>
<li><strong>Sign-on.</strong> You arrive early, sign the disclaimer, show your licence and get a wristband or sticker.</li>
<li><strong>Noise test and car check.</strong> The car is checked at the circuit's noise limit, and sometimes for loose items, tyres and fluid leaks.</li>
<li><strong>Drivers' briefing.</strong> It is compulsory. It covers the flags, where you may overtake, the pit lane rules and anything special about the circuit. Listen carefully: each circuit has its own rules.</li>
<li><strong>Sighting laps.</strong> Many days start with slow laps behind a lead car, so you learn the layout before you drive at speed.</li>
<li><strong>Sessions or open pit lane.</strong> You drive in short stints, then come in to let the car and the tyres cool, check pressures and talk to an instructor if you have one.</li>
</ol>

<h2 id="flags">The flags</h2>
<p>Marshals use flags to warn you. Their exact meaning is explained at the briefing and can differ between countries and organisers, but these are common:</p>
<table>
<tr><th>Flag</th><th>Usual meaning</th></tr>
<tr><td>Green</td><td>The track is clear. Often shown after a hazard.</td></tr>
<tr><td>Yellow</td><td>Danger ahead: slow down, no overtaking, be ready to stop.</td></tr>
<tr><td>Red</td><td>The session is stopped: slow down and return to the pit lane carefully.</td></tr>
<tr><td>Blue</td><td>A faster car is behind you: let it past where overtaking is allowed.</td></tr>
<tr><td>Black</td><td>Come into the pit lane, often with your number shown.</td></tr>
<tr><td>Chequered</td><td>The session is over: do a slow lap and come in.</td></tr>
</table>
<p>Every flag, and what to do when you see it: <a href="/guides/track-day-flags/">track day flags explained</a>.</p>

<h2 id="overtaking">Overtaking and etiquette</h2>
<p>Most track days only allow overtaking on straights, and some only on the left or the right. Many ask the car behind to wait for the car in front to signal it past with an indicator or a hand. Check your mirrors often, especially on straights, and let faster cars through early. A clean, predictable day matters more than a fast one. More in <a href="/guides/track-day-etiquette/">track day etiquette and overtaking</a>.</p>

<h2 id="faster">How to get faster, safely</h2>
<ul>
<li><strong>Build up gradually.</strong> Start at about seven tenths. Speed comes from smoothness and from braking in the same place every lap.</li>
<li><strong>Look far ahead.</strong> Your hands follow your eyes. Look through the corner to the exit, not at the kerb in front of you.</li>
<li><strong>Learn one corner at a time.</strong> Pick the corner where you feel least sure and work on it in each session.</li>
<li><strong>Use an instructor.</strong> A few laps with an instructor are the quickest way to learn a circuit.</li>
<li><strong>Measure, don't guess.</strong> A lap timer shows which change actually made you quicker. See <a href="/guides/lap-timer/">how lap timers work</a>.</li>
<li><strong>Cool down.</strong> Do a slower lap before you come in, so the brakes and tyres cool, and don't use the handbrake on hot brakes.</li>
</ul>

<h2 id="tracky">How Tracky helps on your first day</h2>
<p>Tracky times every lap and sector by itself at more than a thousand known circuits, on iPhone or Android, with no extra hardware. After each session it shows your best lap, your consistency and the corner where you lose the most time, so you know what to work on in the next session. Prepare the car with our <a href="/guides/track-day-checklist/">track day checklist</a>.</p>
""",
 faqs=[
  ("Do I need a race licence for a track day?", "No. Track days and HPDE days are for drivers with an ordinary driving licence. Race licences are only needed for racing."),
  ("Can I use my everyday car?", "Yes, most track-day cars are road cars. It should be in good condition, with good tyres, brake pads with plenty of material left and fresh brake fluid. See our track day checklist."),
  ("Is a track day a race?", "No. There is no race and no official timing. You drive at your own pace and overtake only where the briefing allows."),
  ("Does my car insurance cover a track day?", "Often it does not: many road policies exclude use on a circuit. Ask your insurer, and look at specialist track day insurance if you want cover."),
  ("What is the difference between HPDE and a track day?", "HPDE is the usual American name for an instructed track day, run in groups by experience. Elsewhere, track days are often open pit lane or run in sessions."),
 ]),

dict(
 slug="track-day-checklist",
 category="start",
 nav="Track day checklist",
 title="Track day checklist: how to prepare your car and what to bring",
 h1="Track day checklist",
 desc="How to prepare your car for a track day (tyres, brakes, fluids, wheels) and everything to bring on the day, as a checklist you can work through the week before.",
 lede="Most problems on a track day start before it: worn brake pads, old fluid, tyres at the wrong pressure. Work through this list the week before, then pack the second half the night before.",
 keywords=["track day checklist", "how to prepare for a track day", "track day preparation", "track day car preparation", "what to bring to a track day"],
 body="""
<h2 id="week">The week before: the car</h2>
<h3>Tyres</h3>
<ul>
<li>Check the tread depth and look for cuts, bulges and uneven wear on both edges.</li>
<li>Note your normal cold pressures. On track, pressures rise as the tyres heat up, so you will check them again after each session (see <a href="/guides/track-day-tyre-pressures/">track day tyre pressures</a>).</li>
<li>Track tyres are optional for a first day. A good road tyre in good condition is fine. Compare tyres for track use on our <a href="/tyres/">tyres page</a>.</li>
</ul>
<h3>Brakes</h3>
<ul>
<li>Check the pad thickness on every wheel. A track day can use as much pad as weeks on the road.</li>
<li>Change the brake fluid if it is old or you don't know its age. Fluid absorbs water over time, and wet fluid boils at a lower temperature, which feels like a soft or long pedal. More in <a href="/guides/brake-fluid-track-days/">brake fluid for track days</a>.</li>
<li>Look at the discs for deep grooves or cracks.</li>
</ul>
<h3>Fluids and the engine</h3>
<ul>
<li>Engine oil at the correct level, coolant topped up, no leaks under the car.</li>
<li>A recent oil change is a good idea if one is due soon.</li>
</ul>
<h3>Wheels and the rest</h3>
<ul>
<li>Check the wheel nuts or bolts with a torque wrench at the maker's figure.</li>
<li>Check that the tow eye is in the car and that you know where it screws in.</li>
<li>Make sure the exhaust is quiet enough for the circuit's noise limit.</li>
</ul>

<h2 id="night">The night before: what to bring</h2>
<ul>
<li>Driving licence (the card), booking confirmation and the organiser's rules.</li>
<li>Helmet to the standard the organiser names, or book a hire helmet (see <a href="/guides/track-day-helmets/">helmets for track days</a>).</li>
<li>Long sleeves and trousers, and thin-soled shoes for good pedal feel. Gloves if you like them.</li>
<li>Tyre pressure gauge, torque wrench and the right socket.</li>
<li>Fuel: track driving uses far more than road driving. Arrive with a full tank and know where to refuel.</li>
<li>Spare oil and coolant, a bottle of brake fluid of the type the car uses.</li>
<li>Water, food, sun cream or warm layers. Circuits are exposed places.</li>
<li>A phone mount and a charging cable, if you time laps with your phone.</li>
</ul>

<h2 id="morning">On the morning</h2>
<ul>
<li>Empty the car: loose items fly around under braking. Take the floor mats out of the driver's footwell if they can move.</li>
<li>Set the tyre pressures cold, and note them.</li>
<li>Fit the number stickers if the organiser gives you some.</li>
<li>Mount the phone or camera securely where it can't fall into the pedals.</li>
</ul>

<h2 id="between">Between sessions</h2>
<ul>
<li>Check the hot tyre pressures straight after you come in and compare them with the cold ones.</li>
<li>Check the oil and look under the car for leaks.</li>
<li>Don't hold the car on the handbrake with hot brakes: park on the flat in gear (or in P) instead.</li>
<li>Look at your laps: which corner cost the most time? Pick one thing to change in the next session.</li>
</ul>

<h2 id="tracky">Keep it all in one place</h2>
<p>In Tracky, add your car, your tyres and their pressures to each session, so the next track day starts where this one ended. Tracky times every lap by itself and shows where the time went. New to track days? Start with our guide to <a href="/guides/first-track-day/">your first track day</a>.</p>
""",
 faqs=[
  ("What tyre pressures should I use on a track day?", "Start from your car maker's road pressures, then check them hot after each session: they rise as the tyres heat up. Organisers, tyre makers and instructors can give you hot targets for your car and tyre."),
  ("Do I need to change my brake fluid before a track day?", "If it is old or you don't know its age, yes. Brake fluid absorbs water over time and then boils at a lower temperature, which shows as a soft or long pedal on track."),
  ("Do I need track tyres for a track day?", "No. Road tyres in good condition are fine for a first track day. Track tyres give more grip and last longer on track, but wear faster on the road."),
  ("What should I wear on a track day?", "Long sleeves, long trousers and thin-soled shoes, plus a helmet to the organiser's standard. Some organisers have their own clothing rules."),
 ]),

dict(
 slug="racing-line",
 category="driving",
 nav="The racing line",
 title="The racing line explained: braking point, turn-in, apex and exit",
 h1="The racing line explained",
 desc="What the racing line is, why it is faster, and how to find the braking point, turn-in, apex and exit of a corner on a track day.",
 lede="The racing line is the path through a corner that lets you carry the most speed onto the next straight. It is less about the corner itself than about the exit.",
 keywords=["racing line", "braking points", "how to drive on a track", "track driving tips"],
 body="""
<h2 id="what">What the racing line is</h2>
<p>A car can only use so much grip at once, for braking, for turning or for accelerating. The racing line uses the full width of the track to make the corner as wide and as gentle as possible, so the car needs less grip to turn and can go faster. In most corners that means starting wide, clipping the inside at the apex and running wide again at the exit.</p>

<h2 id="parts">The four parts of a corner</h2>
<ol>
<li><strong>Braking point.</strong> Where you start braking, in a straight line, with the car pointing straight. Pick a fixed marker: a board, a kerb, a change in the tarmac.</li>
<li><strong>Turn-in.</strong> Where you start to steer. Turn in smoothly from the outside of the track.</li>
<li><strong>Apex.</strong> The point where the car is closest to the inside of the corner.</li>
<li><strong>Exit.</strong> Where you unwind the steering and are back to full throttle, using the width of the track.</li>
</ol>

<h2 id="late">Why a late apex is usually safer</h2>
<p>For most corners onto a straight, a <strong>late apex</strong> is the best starting point: you turn in a little later, clip the inside later in the corner, and the car is already pointing down the straight when you open the throttle. It also leaves more room if you have braked a little late. An early apex feels fast in the corner, but sends the car wide at the exit, just when you want to accelerate.</p>

<h2 id="exit">Exit speed matters most</h2>
<p>A slightly slower corner entry that gives a better exit is almost always quicker, because the extra speed is carried all the way down the next straight. When you have to choose, give up a little in the slow corner before a long straight to be faster out of it.</p>

<h2 id="braking">Finding your braking points</h2>
<ul>
<li>Start braking early and move the point later a little at a time, never by a big jump.</li>
<li>Brake hard first and ease off as the car slows, rather than pressing harder and harder.</li>
<li>Keep the same braking marker every lap. Consistency comes before speed.</li>
<li>Advanced drivers carry some brake into the turn-in: see <a href="/guides/trail-braking/">trail braking</a>.</li>
</ul>

<h2 id="data">Check your line with data</h2>
<p>Feel is a poor judge of speed. A lap timer with sector times, or a speed trace, shows whether a new line was really faster. In Tracky, the coach finds the corner where you lose the most time against your best lap, and the graphs show your speed and braking point there on every lap. Learn to read them in <a href="/guides/how-to-read-telemetry/">how to read telemetry</a>.</p>
""",
 faqs=[
  ("What is the racing line?", "The path through a corner that uses the full width of the track to make the corner as gentle as possible, so you can carry more speed, especially onto the next straight."),
  ("What is a late apex?", "Turning in later and touching the inside of the corner later than its geometric middle. The car points down the straight sooner, so you can accelerate earlier."),
  ("Where should I brake for a corner?", "Pick a fixed marker, brake in a straight line, and start early. Move the point later a little at a time as you gain confidence."),
  ("Is the racing line the same in the wet?", "Often not. Rubber and oil on the dry line can make it slippery in the rain, so drivers often use a different line in the wet. Ask an instructor at the circuit."),
 ]),

dict(
 slug="trail-braking",
 category="driving",
 nav="Trail braking",
 title="Trail braking explained: what it is and how to learn it on a track day",
 h1="Trail braking explained",
 desc="What trail braking is, why it helps the car turn, and how to practise it safely on a track day, step by step.",
 lede="Trail braking means easing off the brake gradually as you turn into a corner, instead of releasing it all before you steer. Done well, it helps the car turn and shortens the corner.",
 keywords=["trail braking", "braking points", "track driving tips"],
 body="""
<h2 id="what">What trail braking is</h2>
<p>In basic track driving you finish braking in a straight line, release the brake, then turn in. With trail braking you keep a little brake pressure as you start to turn, and release it smoothly as the steering goes on, so the brake is fully off around the apex.</p>

<h2 id="why">Why it works</h2>
<p>Braking moves weight onto the front tyres. More weight on the front tyres gives them more grip, so the car turns in more willingly. Releasing the brake gradually, instead of all at once, also keeps the car settled: there is no sudden shift of weight to the rear in the middle of the turn-in.</p>

<h2 id="risk">The risk</h2>
<p>Tyres have only so much grip. Braking and turning at the same time share it. Too much brake with too much steering can make the front slide wide (understeer) or, in some cars, make the rear step out (oversteer). That is why trail braking is learned gradually, and why your first track day is better spent on braking in a straight line.</p>

<h2 id="learn">How to learn it, step by step</h2>
<ol>
<li>First, brake in a straight line at a consistent marker every lap.</li>
<li>Then, instead of snapping off the brake before turning, release it slowly over the last metres before turn-in.</li>
<li>Next, keep that slow release going into the first part of the turn: a small amount of brake as the steering starts.</li>
<li>Release the brake as the steering increases. The more steering, the less brake.</li>
<li>Practise in one slow or medium corner with run-off space, ideally with an instructor.</li>
</ol>

<h2 id="signs">Signs you are doing too much</h2>
<ul>
<li>The car pushes wide at turn-in even though you have slowed enough.</li>
<li>The rear feels light or starts to rotate before the apex.</li>
<li>You arrive at the apex too slowly and have to wait to accelerate.</li>
</ul>

<h2 id="data">See it in the data</h2>
<p>A speed trace shows it clearly: with trail braking, the speed keeps falling smoothly into the corner and the lowest speed point moves closer to the apex. With an OBD reader, Tracky also records the throttle, so you can see where you went back to the power on each lap. Read more in <a href="/guides/how-to-read-telemetry/">how to read telemetry</a>.</p>
""",
 faqs=[
  ("What does trail braking mean?", "Keeping a little brake pressure as you turn into a corner and releasing it gradually as the steering goes on, so the brake is off around the apex."),
  ("Is trail braking safe for beginners?", "It is better learned after you can brake consistently in a straight line. Practise it gradually, in one corner with run-off, ideally with an instructor."),
  ("Why does trail braking help the car turn?", "Braking moves weight onto the front tyres, which gives them more grip, so the car turns in more willingly."),
 ]),

dict(
 slug="lap-timer",
 category="data",
 nav="How lap timers work",
 title="Lap timer apps and GPS lap timers: how they work and how accurate they are",
 h1="How lap timers work",
 desc="How a GPS lap timer or lap timer app finds the start line, why phone GPS is less accurate, and what a 10 Hz or 25 Hz GPS receiver changes.",
 lede="A modern lap timer does not need a beacon at the side of the track. It knows where the start line is and uses GPS to see when you cross it. How exact the time is depends mostly on how often the GPS reports your position.",
 keywords=["lap timer", "lap timer app", "gps lap timer", "best lap timer app", "motorcycle lap timer"],
 body="""
<h2 id="how">How a GPS lap timer works</h2>
<p>The timer knows the circuit's start and finish line, and the lines that split the lap into sectors. As you drive, it receives your position many times a second. When two positions fall either side of a line, the timer works out where between them you crossed it, and when. That moment starts and ends each lap and each sector.</p>

<h2 id="rate">Why the update rate matters</h2>
<p>A phone's own GPS usually gives about one position a second. At 160 km/h that is 44 metres between positions, so the exact crossing point, your line and the sector times are partly estimated. A dedicated receiver at 25 positions a second gives one about every 1.8 metres at the same speed. Positions closer together mean crossing times, speeds and lines you can trust.</p>
<table>
<tr><th>Positions a second</th><th>Distance between them at 160 km/h</th></tr>
<tr><td>1 (typical phone GPS)</td><td>about 44 m</td></tr>
<tr><td>10</td><td>about 4.4 m</td></tr>
<tr><td>25</td><td>about 1.8 m</td></tr>
</table>

<h2 id="phone">Is a phone good enough?</h2>
<p>For a first track day, yes. It shows your lap times, how consistent you are and which laps were best. If you want to compare small changes, sector by sector, add a GPS receiver. See the receivers we compare on our <a href="/gear/">gear page</a> and <a href="/guides/racebox-mini-tested/">our RaceBox Mini test</a>; for mounting and heat, <a href="/guides/phone-lap-timer-mount-heat/">using your phone as a lap timer</a>.</p>

<h2 id="features">What to look for in a lap timer app</h2>
<ul>
<li><strong>Automatic circuit detection</strong>, so you don't set the line by hand at known tracks.</li>
<li><strong>Sector times</strong> and an <strong>ideal lap</strong> built from your best sectors.</li>
<li><strong>A live gap</strong> to your best lap while you drive, large enough to read at a glance.</li>
<li><strong>External GPS support</strong> for 10 Hz or faster receivers.</li>
<li><strong>Engine data</strong> from an OBD reader, on the same graphs as your laps.</li>
<li><strong>Video</strong> with your data drawn on, lined up with each lap.</li>
<li><strong>Import</strong> of logs from other loggers, so your older sessions are not lost.</li>
</ul>

<h2 id="tracky">Tracky as your lap timer</h2>
<p>Tracky does all of the above, free, on iPhone and Android. It finds the circuit by itself among more than a thousand known circuits, lets you draw your own lines anywhere else, and works with the phone alone or with Bluetooth GPS receivers such as RaceBox. On iPhone, CarPlay shows your gap to your best lap on the car's own screen.</p>
<p>Choosing between apps? See <a href="/guides/how-to-choose-a-lap-timer-app/">how to choose a lap timer app</a> and <a href="/guides/lap-timer-apps-compared/">lap timer apps compared</a>.</p>
""",
 faqs=[
  ("How accurate is a phone as a lap timer?", "A phone's GPS usually reports about one position a second, which is fine for lap times and consistency on a first track day but too coarse for comparing small changes sector by sector."),
  ("What is a 10 Hz or 25 Hz GPS?", "It reports your position 10 or 25 times a second instead of about once. Positions closer together give more exact crossing times, speeds and lines."),
  ("Do I need a beacon or transponder for lap timing?", "Not with a GPS lap timer. It knows where the start line is and times the moment you cross it."),
  ("What is an ideal lap?", "Your best sectors added together. It shows the lap you could do if you put your best sector times into one lap."),
 ]),

dict(
 slug="how-to-read-telemetry",
 category="data",
 nav="Reading telemetry",
 title="How to read telemetry: speed traces, braking points and time gained",
 h1="How to read telemetry",
 desc="A simple way to read car telemetry after a track day: speed traces, braking points, minimum corner speed and the time gained or lost against your best lap.",
 lede="Telemetry shows what the car actually did on every lap. You don't need an engineer to read it. Start with three graphs: speed, time gained and throttle.",
 keywords=["how to read telemetry", "racing telemetry", "car telemetry", "speed trace", "obd2 data logger", "car data logger"],
 body="""
<h2 id="speed">The speed trace</h2>
<p>The speed trace draws your speed along the lap: up on the straights, down into each corner. Each dip is a corner. Compare two laps on top of each other, against distance rather than time, so the corners line up.</p>
<ul>
<li><strong>Where the line starts to fall</strong> is your braking point. A later drop means you braked later.</li>
<li><strong>The bottom of the dip</strong> is your minimum corner speed. A higher minimum, with the same exit, usually means a faster corner.</li>
<li><strong>The climb after the dip</strong> shows the exit. A steeper, earlier climb means you got back to the throttle sooner.</li>
</ul>

<h2 id="delta">Time gained or lost</h2>
<p>A time graph, often called the delta, shows how far ahead or behind your best lap you are at each point. Where the line goes down you are gaining time, where it goes up you are losing it. It points you straight to the corners worth working on.</p>

<h2 id="inputs">Throttle</h2>
<p>With an OBD reader, the car's own throttle and, in many cars, the accelerator pedal can be recorded next to your speed. Together with the speed trace they show:</p>
<ul>
<li>how long you coast between braking and throttle, which is usually lost time,</li>
<li>whether you are back to full throttle at the exit,</li>
<li>where you lift on a straight or in a fast corner.</li>
</ul>

<h2 id="method">A simple method after each session</h2>
<ol>
<li>Pick your best lap and one slower lap.</li>
<li>Look at the delta: find the one corner where the slower lap lost the most time.</li>
<li>Look at the speed trace in that corner: braking point, minimum speed, exit.</li>
<li>Choose one change for the next session, for example "brake at the same marker, carry more speed to the apex".</li>
</ol>
<p>One change at a time makes it clear what worked.</p>

<h2 id="obd">Engine data: what an OBD reader adds</h2>
<p>Most cars sold in the US since the late 1990s and in Europe since the early 2000s have an OBD port, usually under the dashboard. A Bluetooth OBD reader plugged into it sends revs, throttle, speed and temperatures to your phone. Not every car sends every value: gear and oil pressure, for example, are often missing on standard OBD. See the readers we compare on our <a href="/gear/">gear page</a> and <a href="/guides/obdlink-mx-plus-tested/">our OBDLink MX+ test</a>.</p>

<h2 id="tracky">Telemetry in Tracky</h2>
<p>Tracky draws speed, revs, pedal and time gained against any other lap, beside the map or the lap's video, and its coach finds the corner where you lose the most time and what your quickest pass did differently there. It imports VBO, GPX, NMEA and CSV logs and .rcz sessions from other loggers. For the driving side, read <a href="/guides/racing-line/">the racing line explained</a>.</p>
""",
 faqs=[
  ("What is a speed trace?", "A graph of your speed along the lap. Each dip is a corner: where it starts is your braking point, the bottom is your minimum corner speed and the climb is your exit."),
  ("What is a delta in telemetry?", "A graph of how far ahead or behind your reference lap you are at each point of the lap. It shows where you gain and lose time."),
  ("What does an OBD reader record?", "Data the car itself reports, such as revs, throttle, speed and temperatures. Not every car reports every value over standard OBD."),
  ("Should I compare laps by time or by distance?", "By distance, so each corner lines up on both laps."),
 ]),
]

from guides_library import LIBRARY  # noqa: E402  (dated library articles; each goes live on its publish date)
from guides_compare import COMPARE  # noqa: E402  (Tracky beside other lap timers; rules at its top)
GUIDES = GUIDES + LIBRARY + COMPARE
