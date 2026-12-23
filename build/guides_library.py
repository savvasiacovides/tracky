"""The growing guide library (Growth, from 20 December 2026).

Owner, 20 December 2026: many more articles (driving faster, underrated mods, equipment we tested: how, what, the
experience, where it is better and where something else is), paced, with every relevant check.

Each entry goes live on its `publish` date (Cyprus time); the daily GitHub Action rebuilds the site.
Rules for every article:
- Tested numbers come only from our own recorded sessions (diagnostics and session files); each test says what was
  measured, on what firmware/app, and what we have NOT tested. The receiver's accuracy figure is its own estimate.
- Outside facts carry a source in `sources` (standards bodies, makers, governing bodies).
- No figures we cannot back; no prices (they change); brands named fairly, never belittled.
- Our test car is not named. The owner's name never appears.
- The organiser's and the circuit's rules come first (the article footer says so on every page).
"""

DISCLOSE_GPS = ("We bought the RaceBox Mini used in this test ourselves. RaceBox pays Tracky a commission when you buy with our code "
                "TRACKY20, which also gives you 20 % off. RaceBox did not pay for this test or see it before it was published.")
DISCLOSE_OBD = ("We bought the OBDLink MX+ used in this test ourselves. Veepeak sent us an OBDCheck BLE+ free of charge for testing. "
                "Some shop links on our Gear page earn Tracky a commission. No maker paid for this test or saw it before it was published.")

LIBRARY = [

# ------------------------------------------------------------------ 22 Dec: underrated mods
dict(
 slug="underrated-track-day-mods",
 category="prep",
 publish="2026-12-22",
 nav="Underrated mods",
 title="The most underrated track day mods (and the ones to skip at first)",
 h1="The most underrated track day mods",
 desc="The changes that make the biggest difference on track for the least money: brake fluid, pads, tyres, pressures, alignment, seating and tuition.",
 lede="Most drivers start with power. On track, the changes that pay back first are the ones that let you brake hard lap after lap, keep the tyres working and learn faster. Here they are, roughly in the order we would make them.",
 keywords=["track day mods", "best track day mods", "underrated mods", "track car modifications", "first mods for track days", "track day upgrades"],
 related=["brake-fluid-track-days", "track-day-tyre-pressures", "track-day-checklist", "how-to-get-faster-on-track"],
 body="""
<h2 id="short">The short answer</h2>
<p>Before adding power, make the car stop the same way every lap, keep the tyres in their working window and fit the driver properly. In order: <strong>fresh high-temperature brake fluid</strong>, <strong>brake pads made for track use</strong>, <strong>good tyres at the right pressures</strong>, an <strong>alignment check</strong>, a <strong>seating position that holds you</strong>, and <strong>time with an instructor</strong>. A data logger tells you which of these is holding you back.</p>

<h2 id="fluid">1. Brake fluid</h2>
<p>The cheapest change with the biggest effect on confidence. Road brake fluid absorbs water from the air over time, and water lowers its boiling point. On track, the brakes get far hotter than on the road; if the fluid boils, the pedal goes long and soft. Fresh fluid with a high boiling point, bled properly before the day, is the first thing we would do to any car. Our <a href="/guides/brake-fluid-track-days/">brake fluid guide</a> explains the ratings.</p>

<h2 id="pads">2. Brake pads</h2>
<p>Road pads are designed to work cold and quietly. Repeated stops from high speed take them past the temperature they were made for, and they start to fade: the pedal stays firm but the car stops less. A pad made for fast road and track use keeps its grip when hot. Fit new pads well before the event so they can be bedded in, and check the thickness before every day.</p>

<h2 id="tyres">3. Tyres, and the pressures you run</h2>
<p>Tyres are the biggest single change you can make to grip. A good track-biased road tyre transforms most cars. Just as important, and free: <strong>pressures</strong>. Tyres heat up on track and their pressure rises, so road pressures set cold can end up too high when hot. A good gauge and a routine of checking hot pressures as you come in is one of the most underrated tools in the paddock. See <a href="/guides/track-day-tyre-pressures/">track day tyre pressures</a> and our <a href="/tyres/">track-day tyre comparison</a>.</p>

<h2 id="alignment">4. Alignment</h2>
<p>A car that has hit a kerb or pothole, or has worn suspension parts, may pull, wear its tyres unevenly or feel different left and right. An alignment check by a specialist who knows track use is inexpensive and often makes a car feel more precise. Ask them what is sensible for a car that is also driven on the road.</p>

<h2 id="seat">5. The seating position</h2>
<p>If you are holding yourself in place with the steering wheel, you cannot feel what the car is doing. Set the seat so your wrists rest on top of the wheel with your shoulders against the seat, and so you can press the brake fully with your knee still bent. Many cars gain a lot from this alone. Bigger changes such as fixed-back seats and harnesses need the right mounting and safety structure: take advice before fitting them.</p>

<h2 id="tuition">6. An instructor</h2>
<p>Usually the best value for lap time. An instructor sees in a few laps what takes years to find alone: braking too early, turning in too soon, looking too close to the car. Many track days offer short sessions with one. Book one on your first days and again when you feel stuck.</p>

<h2 id="data">7. A lap timer that shows you where the time is</h2>
<p>Lap times tell you whether you got faster; sector times and a speed trace tell you <em>where</em>. Tracky is free on iPhone and Android and works with the phone alone; adding a fast external GPS receiver gives much finer detail. See <a href="/guides/lap-timer/">how lap timers work</a> and <a href="/guides/racebox-mini-tested/">our RaceBox Mini test</a>.</p>

<h2 id="skip">What to leave until later</h2>
<ul>
<li><strong>More power.</strong> It shows up first as more heat in the brakes and tyres. Until those cope, more power often makes laps slower and more tiring.</li>
<li><strong>Very stiff suspension.</strong> On bumpy circuits and on the road it can make a car harder to drive. Small, well-chosen changes beat big ones.</li>
<li><strong>Anything that costs you a pass at the noise test.</strong> Louder exhausts can get you sent home. Circuits set their own limits; check them before buying.</li>
</ul>
""",
 faqs=[
  ("What is the first mod for a track car?", "Fresh brake fluid with a high boiling point, bled properly before the day. It is inexpensive and stops the pedal going soft when the brakes get hot."),
  ("Are power upgrades worth it for track days?", "Usually not at first. More power puts more heat into the brakes and tyres; most drivers gain more from brakes, tyres, pressures, seating and tuition."),
  ("Do I need track brake pads for a track day?", "For a first, gentle day many road pads cope. If you feel the car stopping less when the brakes are hot, pads made for track use are the fix."),
  ("Is an alignment worth it before a track day?", "Often, yes. A check by a specialist who knows track use can make the car more precise and stop uneven tyre wear."),
 ],
 sources=[("FMVSS No. 116, Motor vehicle brake fluids (US eCFR)", "https://www.ecfr.gov/current/title-49/subtitle-B/chapter-V/part-571/subpart-B/section-571.116")],
),

# ------------------------------------------------------------------ 23 Dec: how we test
dict(
 slug="how-we-test-equipment",
 category="tested",
 publish="2026-12-23",
 nav="How we test",
 title="How we test track day equipment: GPS receivers, OBD readers and cameras",
 h1="How we test equipment",
 desc="Our method for testing lap timers, GPS receivers, OBD readers and cameras with Tracky: what we record, what we measure and what we disclose.",
 lede="Every equipment test on this site comes from gear we used ourselves, in our own cars, with Tracky recording. This page explains what we measure, how, and the limits of what a test can tell you.",
 keywords=["how we test", "lap timer test", "gps receiver test", "obd reader test", "equipment review method"],
 related=["racebox-mini-tested", "obdlink-mx-plus-tested", "lap-timer", "how-to-read-telemetry"],
 body="""
<h2 id="where">Where and how we drive</h2>
<p>We test on circuits and roads in Cyprus: track sessions at Achna Speedway, a closed test track, and public mountain and town roads driven within the law. Each test is a normal recording in Tracky, the same app you can download, so what we measure is what you would get.</p>

<h2 id="what">What we measure</h2>
<p>Tracky keeps a record of how every connected device behaved during a session. From it we report:</p>
<ul>
<li><strong>Update rate</strong>: how many readings per second actually arrived, not the number on the box.</li>
<li><strong>Gaps</strong>: the longest time between two readings, and how often a gap happened. A short gap at the wrong moment can cost a timing line.</li>
<li><strong>Satellites and the receiver's accuracy estimate</strong> for GPS receivers. The accuracy figure is the receiver's own estimate, not a measurement against a surveyed point; we say so every time.</li>
<li><strong>Agreement between sources</strong>, such as speed from the GPS against speed from the car, or the receiver's own G sensor against forces worked out from its positions.</li>
<li><strong>How fresh each car value really is</strong> for OBD readers: how often a value <em>changes</em>, which shows whether the reader or the car is the limit.</li>
<li><strong>Everyday behaviour</strong>: pairing, reconnecting, how long a fix takes, battery, heat, anything that went wrong.</li>
</ul>

<h2 id="rules">Our rules</h2>
<ul>
<li>We publish the numbers we recorded, with the firmware and the setup, and we say what we have <strong>not</strong> tested.</li>
<li>We say where another product is a better choice, including ones we sell no link for.</li>
<li>We tell you who paid for the unit and whether we earn a commission. Brands do not pay for a test or choose what we write.</li>
<li>When a firmware or app update changes a result, we test again and update the article with the date.</li>
</ul>

<h2 id="limits">What a test cannot tell you</h2>
<p>One car, one phone and a few sessions are not a laboratory. Results depend on the sky view, the mounting, the phone and the car: an OBD reader can only pass on values as fast as the car's own computers produce them. Treat our numbers as a careful real-world report, not a specification.</p>
""",
 faqs=[
  ("Do brands pay for your tests?", "No. We say in each test who paid for the unit and whether Tracky earns a commission from a link or code."),
  ("Is the GPS accuracy figure measured?", "It is the receiver's own estimate of its accuracy, reported during the session. We have not measured it against a surveyed reference point."),
  ("Why do you test with Tracky?", "Because it records how every device behaved during a session, so we can report real update rates and gaps rather than the figures on the box."),
 ],
),

# ------------------------------------------------------------------ 23 Dec: RaceBox Mini tested
dict(
 slug="racebox-mini-tested",
 category="tested",
 publish="2026-12-23",
 nav="RaceBox Mini tested",
 title="RaceBox Mini tested: 25 Hz GPS on track and road with Tracky",
 h1="RaceBox Mini tested",
 desc="Our test of the RaceBox Mini 25 Hz GPS receiver with Tracky: update rate, satellites, gaps, accuracy estimate, what it does well and where others are better.",
 lede="The RaceBox Mini is a small 25 Hz GPS receiver that connects to your phone by Bluetooth. We used it at Achna Speedway and on the road with Tracky and looked at what actually arrived, reading by reading.",
 keywords=["racebox mini", "racebox mini review", "racebox mini test", "25hz gps", "gps lap timer", "racebox"],
 related=["how-we-test-equipment", "lap-timer", "how-to-read-telemetry", "obdlink-mx-plus-tested"],
 disclosure=DISCLOSE_GPS,
 buy="RaceBox Mini",
 body="""
<h2 id="verdict">Verdict</h2>
<p>In every session we recorded, the RaceBox Mini delivered its 25 readings a second with 13 to 16 satellites on track, and lap after lap of clean data. It is the receiver we use ourselves. Its one habit to know: after Tracky let it go between sessions, it needed 10 to 30 seconds to find its position again. Connect it a minute before you leave the pits.</p>

<h2 id="what">What it is</h2>
<p>A palm-sized GPS receiver with its own motion sensors and battery. RaceBox lists 25 Hz updates, all four satellite systems (GPS, GLONASS, Galileo and BeiDou), Bluetooth 5.2, a battery rated for more than 20 hours, and IP54 splash resistance. The Mini needs a phone connected to record; the Mini S adds its own storage.</p>

<h2 id="how">How we tested</h2>
<p>Firmware 1.4, with Tracky on iPhone. Three sessions, each read from Tracky's device records (method: <a href="/guides/how-we-test-equipment/">how we test</a>):</p>
<ul>
<li><strong>Achna Speedway</strong>, a session of four laps;</li>
<li><strong>a 340-second road drive</strong> with an OBD reader and a camera connected at the same time;</li>
<li><strong>a 12.8 km mountain road run</strong> by one of our testers, a harder place for satellites.</li>
</ul>

<h2 id="results">What we measured</h2>
<table>
<tr><th>Session</th><th>Readings per second</th><th>Satellites</th><th>Accuracy estimate</th><th>Longest gap</th></tr>
<tr><td>Achna Speedway</td><td>25</td><td>13 to 16</td><td>0.43 m or better</td><td>no gap over 80 ms</td></tr>
<tr><td>Road, with OBD and camera</td><td>25.0</td><td>13 to 16</td><td>about 0.3 m</td><td>6 gaps of 80 to 240 ms in 340 s</td></tr>
<tr><td>Mountain road</td><td>25.0 for the whole run</td><td>9 to 15</td><td>0.9 to 1.7 m</td><td>no gap over 80 ms</td></tr>
</table>
<p>The accuracy column is the receiver's own estimate. On the mountain road, where hillsides block part of the sky, it reported fewer satellites and a wider estimate, but no missing readings. The sideways force from its own sensor matched the force worked out from its positions almost exactly (correlation 0.99), which is a good sign that both are right.</p>
<p>On an earlier day at Achna with the same receiver we recorded 21 laps of the 1.92 km circuit at 25 Hz, with a best of 1:10.548 and a top speed of 183.6 km/h.</p>

<h2 id="why25">Why 25 Hz matters</h2>
<p>At 160 km/h a car covers about 44 m a second. A phone's own GPS, which usually updates about once a second, places the car at points 44 m apart; at 25 Hz the points are under 2 m apart. That is the difference between a lap time that is close and one you can trust to a few hundredths, and between a speed trace that shows the shape of a corner and one that cuts across it. More in <a href="/guides/lap-timer/">how lap timers work</a>.</p>

<h2 id="good">What it does well</h2>
<ul>
<li>Steady 25 readings a second, even with other devices connected.</li>
<li>Small, light and runs on its own battery, so no cables across the dash.</li>
<li>Its own motion sensors add smooth G-force data.</li>
<li>Works with Tracky on iPhone and Android.</li>
</ul>

<h2 id="watch">What to watch</h2>
<ul>
<li><strong>Time to find its position.</strong> After reconnecting, it searched for 10 to 30 seconds before giving positions. If you press START straight away, the first part may have no position. Connect it early.</li>
<li><strong>It needs the phone.</strong> The Mini records only while connected; if your phone has to stay out of the car, look at the Mini S.</li>
<li><strong>Short gaps on one drive.</strong> On the road drive with three devices connected, we saw six gaps of 80 to 240 ms in nearly six minutes. Our track session had none over 80 ms.</li>
</ul>

<h2 id="alternatives">Where something else is better</h2>
<ul>
<li><strong>RaceBox Mini S</strong>: the same receiver with its own storage (RaceBox lists 130 minutes at 25 Hz). Better if you ride a bike or do not want to rely on the phone during a session. We have not tested it.</li>
<li><strong>Dual XGPS160</strong>: a 10 Hz GPS and GLONASS receiver that Tracky supports on iPhone. Fewer readings a second, but a good choice if you already own one. We have not tested it.</li>
<li><strong>Your phone alone</strong>: free, and fine for lap times and learning a circuit. Tracky works without any receiver.</li>
</ul>
""",
 faqs=[
  ("Is the RaceBox Mini really 25 Hz?", "In our sessions with Tracky it delivered 25 readings a second throughout, on track and on the road."),
  ("Does the RaceBox Mini work with iPhone and Android?", "Yes. It connects by Bluetooth, and Tracky supports it on both."),
  ("What is the difference between the RaceBox Mini and Mini S?", "The Mini S adds its own storage, so it can record without a phone connected. RaceBox lists 130 minutes at 25 Hz."),
  ("Why does the RaceBox take time to start?", "After reconnecting, a GPS receiver has to find satellites again. In our tests that took 10 to 30 seconds; connect it before you leave the pits."),
 ],
 sources=[("RaceBox Mini and Mini S technical specifications", "https://racebox.pro/products/racebox-mini/tech-specs"),
          ("RaceBox FAQ (IP54 rating, compatibility)", "https://www.racebox.pro/info/faq"),
          ("RaceBox Mini product page", "https://www.racebox.pro/mini"),
          ("Dual XGPS160 product page", "https://www.dualav.com/product/gps-receivers/xgps160/")],
),

# ------------------------------------------------------------------ 26 Dec: flags
dict(
 slug="track-day-flags",
 category="start",
 publish="2026-12-26",
 nav="Flags",
 title="Track day flags explained: what every flag means and what to do",
 h1="Track day flags explained",
 desc="What each flag means on a track day (yellow, red, blue, black, white, the oil flag and more) and exactly what to do when you see it.",
 lede="Flags are how marshals talk to you at speed. You will see some of them every session. Here is what each one means and what to do, based on the flag rules most circuits follow.",
 keywords=["track day flags", "racing flags meaning", "flag signals", "yellow flag", "black flag with orange disc", "motorsport flags"],
 related=["first-track-day", "track-day-etiquette", "track-day-checklist"],
 body="""
<h2 id="rule">First rule</h2>
<p>Look for the flags at every marshal post, every lap. When you see one, slow down first and work out what it means second. Your organiser's briefing explains the flags used on the day; if it says something different from this page, the briefing is right.</p>

<h2 id="table">The flags</h2>
<table>
<tr><th>Flag</th><th>Means</th><th>What to do</th></tr>
<tr><td><strong>Green</strong></td><td>Track clear</td><td>Normal speed again after the hazard.</td></tr>
<tr><td><strong>Yellow</strong></td><td>Danger ahead</td><td>Slow down, no overtaking, be ready to change line or stop. Two yellows mean slow right down: the track may be partly blocked.</td></tr>
<tr><td><strong>Yellow with red stripes</strong></td><td>Slippery surface: oil, water or debris</td><td>Expect less grip near that post.</td></tr>
<tr><td><strong>Blue</strong></td><td>A faster car is behind you</td><td>Check your mirrors and let it past where the organiser's rules allow.</td></tr>
<tr><td><strong>White</strong></td><td>Slow vehicle on track, such as a recovery truck</td><td>Slow down and take care, especially before passing it.</td></tr>
<tr><td><strong>Red</strong></td><td>Session stopped</td><td>Slow down at once, no overtaking, and return to the pits or stop where the marshals tell you.</td></tr>
<tr><td><strong>Black with an orange disc</strong></td><td>Your car has a problem (smoke, a leak, a loose part)</td><td>Come into the pits on this lap.</td></tr>
<tr><td><strong>Black</strong></td><td>Report to the organiser</td><td>Come into the pits. Often shown for driving that broke the day's rules.</td></tr>
<tr><td><strong>Black and white, split diagonally</strong></td><td>Warning about your driving</td><td>Calm it down; next time it may be the black flag.</td></tr>
<tr><td><strong>Chequered</strong></td><td>End of the session</td><td>Finish the lap at reduced speed (a cool-down lap) and come into the pits.</td></tr>
</table>
<p>Some events also use a <strong>purple</strong> flag for a "Code 60" neutralisation, where everyone slows to 60 km/h. It is more common in racing than on track days.</p>

<h2 id="numbers">Flags with a number</h2>
<p>The black, black-and-orange and black-and-white flags are usually shown with a board carrying your car's number, often near the start line. If you are not sure it is for you, come in and ask: that is always the safe answer.</p>

<h2 id="lights">Lights instead of flags</h2>
<p>Many circuits have light panels at marshal posts that show the same colours. Treat a flashing yellow light exactly like a yellow flag.</p>

<h2 id="tracky">Flags and your lap times</h2>
<p>A lap under yellow is not a lap to learn from. When you review your session in Tracky, ignore the slow sector rather than chasing the time you lost there.</p>
""",
 faqs=[
  ("What does a yellow flag mean on a track day?", "Danger ahead. Slow down, do not overtake and be ready to change line or stop. Two yellows mean slow right down."),
  ("What does a black flag with an orange circle mean?", "Your car has a mechanical problem, such as smoke, a leak or a loose part. Come into the pits on that lap."),
  ("What does a blue flag mean?", "A faster car is behind you. Check your mirrors and let it past where the day's rules allow."),
  ("What should I do on a red flag?", "Slow down at once, do not overtake, and return to the pits or stop where the marshals tell you."),
 ],
 sources=[("Motorsport UK National Competition Rules 2026: signal colours", "https://ebooks.motorsportuk.org/motorsport-uk-ncr-2026-edition-4/0952123001742394230/p421"),
          ("FIA Appendix H to the International Sporting Code (2026)", "https://api.fia.com/system/files/documents/appendix_h_2026_published_23062026.pdf")],
),

# ------------------------------------------------------------------ 29 Dec: how to get faster
dict(
 slug="how-to-get-faster-on-track",
 category="driving",
 publish="2026-12-29",
 nav="Get faster",
 title="How to get faster on track: 10 habits that find real lap time",
 h1="How to get faster on track",
 desc="Ten habits that make drivers faster on track days: vision, braking, patience at the apex, exits, consistency, one change at a time and using your data.",
 lede="Getting faster on track is rarely about bravery. It comes from looking further ahead, braking the same way every lap, being patient at the apex and learning from each session. These are the habits that work.",
 keywords=["how to get faster on track", "track driving tips", "how to be faster on a track day", "improve lap times", "driving faster"],
 related=["racing-line", "trail-braking", "how-to-read-telemetry", "learn-a-new-track"],
 body="""
<h2 id="look">1. Look further ahead</h2>
<p>Your hands follow your eyes. Look through the corner to where you want to go: to the turn-in point while braking, to the apex while turning in, to the exit as you reach the apex. Looking just ahead of the bonnet makes every input late and jerky.</p>

<h2 id="brake">2. Brake in the same place, the same way</h2>
<p>Pick a fixed marker for each braking zone, such as a board, a kerb or a change in the tarmac, and brake there every lap. Brake firmly at first, then ease off smoothly as the car slows. Only move the marker later once the corner feels easy. More in <a href="/guides/trail-braking/">trail braking</a>.</p>

<h2 id="slow">3. Slow in, fast out</h2>
<p>Most drivers lose more time with too much speed into a corner than with too little. Arriving slightly slower lets you turn in cleanly and get back on the throttle earlier, and that early throttle carries speed all the way down the next straight.</p>

<h2 id="exit">4. Care most about the corner before a long straight</h2>
<p>A small gain in exit speed is kept for the whole straight that follows. If you only work on one corner, work on the one that leads onto the longest straight. See <a href="/guides/racing-line/">the racing line</a>.</p>

<h2 id="smooth">5. Be smooth with every input</h2>
<p>Sudden steering, braking or throttle shifts the car's weight quickly and asks the tyres for more grip than they have. Smooth inputs keep the car balanced, and a balanced car is a faster car.</p>

<h2 id="one">6. Change one thing at a time</h2>
<p>If you brake later, turn in earlier and change gear somewhere new in the same lap, you will not know which one helped. Try one change for a few laps, look at the result, then keep it or drop it.</p>

<h2 id="consistent">7. Be consistent before you are fast</h2>
<p>Five laps within a few tenths of each other teach you more than one hero lap. Consistency shows you have a repeatable line, and that is the base every gain is built on.</p>

<h2 id="data">8. Use your data to find where the time is</h2>
<p>Your lap time tells you whether you improved; sectors and a speed trace tell you where. Compare your best lap with a slower one by distance, corner by corner. Tracky's ideal lap, built from your best sectors, shows what you can already do on a good lap. See <a href="/guides/how-to-read-telemetry/">how to read telemetry</a>.</p>

<h2 id="coach">9. Get someone to sit with you</h2>
<p>A good instructor fixes in a session what takes months alone. Even a passenger lap with an experienced driver, if your organiser allows it, shows you where the reference points are.</p>

<h2 id="rest">10. Look after yourself</h2>
<p>Drink water, eat, and rest between sessions. Tired drivers brake late in the wrong way and miss flags. Stop for the day before you are exhausted: most incidents happen in the last session.</p>
""",
 faqs=[
  ("What is the fastest way to improve lap times?", "Look further ahead, brake at a fixed marker every lap, and get the corner before the longest straight right. An instructor speeds all of this up."),
  ("Is it better to brake later to go faster?", "Only once the corner feels easy. Braking later often means arriving too fast, turning in badly and getting on the throttle late, which is slower."),
  ("How do I find where I am losing time?", "Compare sector times and speed traces of a fast and a slow lap by distance. The corners where the traces split are where the time is."),
 ],
),

# ------------------------------------------------------------------ 31 Dec: OBDLink MX+ tested
dict(
 slug="obdlink-mx-plus-tested",
 category="tested",
 publish="2026-12-31",
 nav="OBDLink MX+ tested",
 title="OBDLink® MX+™ tested on track day data: how fast car data really comes in",
 h1="OBDLink® MX+™ tested",
 desc="Our test of the OBDLink® MX+™ OBD reader with Tracky: answers per second, how fresh revs, throttle and speed really are, what it does well and its limits.",
 lede="An OBD reader plugs into your car's diagnostic port and passes on what the car's computers report: revs, throttle, speed, temperatures. We recorded the OBDLink® MX+™ with Tracky on several drives and measured how fresh each value really is.",
 keywords=["obdlink mx+", "obdlink mx+ review", "obd2 data logger", "obd reader for track days", "obd2 lap timer", "car data logger"],
 related=["how-we-test-equipment", "how-to-read-telemetry", "racebox-mini-tested", "lap-timer"],
 disclosure=DISCLOSE_OBD,
 body="""
<h2 id="verdict">Verdict</h2>
<p>The MX+ answered about 50 questions a second on our test car, fast enough that the car, not the reader, was the limit for revs and pedal position. It is the reader we use ourselves and it works with Tracky on iPhone and Android. Know its limits: OBD speed comes in whole km/h and slightly behind GPS, and no OBD reader gives you brake pressure or steering angle on standard OBD.</p>

<h2 id="how">How we tested</h2>
<p>Firmware 2.0.0, plugged into the port of our test car (a modern sports car with a dual-clutch gearbox), with Tracky on iPhone and a 25 Hz GPS receiver connected at the same time. We measured a mountain drive, a test-track session and a session at Achna Speedway from Tracky's device records (<a href="/guides/how-we-test-equipment/">how we test</a>).</p>

<h2 id="results">What we measured</h2>
<ul>
<li><strong>About 50 to 56 answers a second</strong> from the car's engine computers, usually 16 to 17 ms apart.</li>
<li>Revs, speed and pedal position <strong>about 23 times a second each</strong> at Achna, throttle and torque about 21 times; the longest pause in engine data in that session was 0.3 s.</li>
<li><strong>How often values changed</strong>: throttle and torque changed at almost every reading, so the reader set their pace. Revs changed only 7 to 11 times a second and pedal position 6 to 8 times, however often we asked: that is the car's own update rate.</li>
<li><strong>OBD speed</strong> comes in whole km/h, read 1.2 % higher than GPS speed and arrived about 0.16 s later. Tracky keeps GPS speed and OBD speed as separate channels for exactly this reason.</li>
<li>Slow values such as coolant and oil temperature are read about once every two seconds, which is plenty: they change slowly.</li>
</ul>

<h2 id="means">What this means for you</h2>
<p>For a track day, around 20 readings a second of throttle, revs and speed is enough to see where you lift, how early you get back on the power and which gear you use in each corner. You will not get the hundreds of readings a second of a professional data system; for that you need a logger wired into the car's network.</p>

<h2 id="good">What it does well</h2>
<ul>
<li>Fast enough that the car is the limit for revs and pedal.</li>
<li>Works on iPhone (it is approved by Apple for its accessory programme) and on Android.</li>
</ul>

<h2 id="watch">What to watch</h2>
<ul>
<li><strong>One question at a time.</strong> Every OBD reader asks for one value at a time, so asking for more values means each comes less often.</li>
<li><strong>It can get stuck.</strong> Once, after the app was closed and reopened, the reader stopped answering until we unplugged it and plugged it back in.</li>
<li><strong>Not every car reports every value</strong> over standard OBD, and brake pressure and steering angle are not part of it.</li>
</ul>

<h2 id="alternatives">Where something else is better</h2>
<ul>
<li><strong>Bluetooth LE readers</strong> such as the Veepeak OBDCheck BLE+ connect to an iPhone without Apple's accessory programme and usually cost less. Our side-by-side speed test of these readers is next; we will add the numbers here.</li>
<li><strong>A wired data logger</strong> reading the car's network directly gives far higher rates and more channels. It is the right tool for racing; it costs much more and needs fitting.</li>
</ul>
<p class="tm">OBDLink® is a registered trademark of OBD Solutions, LLC.</p>
""",
 faqs=[
  ("How fast is the OBDLink MX+?", "In our tests it answered about 50 to 56 requests a second, giving revs, speed and pedal position about 23 times a second each."),
  ("Does the OBDLink MX+ work with iPhone?", "Yes. It is approved by Apple's accessory programme, and Tracky supports it on iPhone and Android."),
  ("Can an OBD reader record brake pressure?", "Not on standard OBD. Brake pressure and steering angle are not part of the standard values cars report."),
  ("Is OBD speed accurate?", "It came in whole km/h, about 1 % higher than GPS and slightly behind it in our test. Use GPS speed for analysis."),
 ],
),

# ------------------------------------------------------------------ 3 Jan: brake fluid
dict(
 slug="brake-fluid-track-days",
 category="prep",
 publish="2027-01-03",
 nav="Brake fluid",
 title="Brake fluid for track days: boiling points, DOT 4 vs DOT 5.1 and when to bleed",
 h1="Brake fluid for track days",
 desc="Why brake fluid matters on track, what the DOT ratings and boiling points mean, wet vs dry boiling points, and when to bleed before a track day.",
 lede="Brake fluid is the part of the brakes nobody sees and the one most likely to let you down on track. Here is what the ratings mean and how to make sure your pedal stays firm all day.",
 keywords=["brake fluid for track days", "dot 4 vs dot 5.1", "brake fluid boiling point", "best brake fluid for track", "brake fade", "bleeding brakes"],
 related=["underrated-track-day-mods", "track-day-checklist", "track-day-tyre-pressures"],
 body="""
<h2 id="why">Why it matters on track</h2>
<p>When you brake, the pads turn speed into heat. On track you brake hard from high speed every few seconds, and some of that heat reaches the fluid in the calipers. If the fluid gets hot enough to boil, it forms vapour bubbles. Vapour squashes where liquid does not, so the pedal travels further and feels soft. That is the moment you do not want on the approach to a hairpin.</p>

<h2 id="ratings">What the DOT ratings mean</h2>
<p>The DOT grades come from the US federal brake fluid standard, FMVSS 116, and are used worldwide. Each grade sets a minimum boiling point for new fluid ("dry") and for fluid that has absorbed a set amount of water in the test ("wet"):</p>
<table>
<tr><th>Grade</th><th>Dry boiling point, at least</th><th>Wet boiling point, at least</th><th>Base</th></tr>
<tr><td>DOT 3</td><td>205 °C</td><td>140 °C</td><td>glycol</td></tr>
<tr><td>DOT 4</td><td>230 °C</td><td>155 °C</td><td>glycol</td></tr>
<tr><td>DOT 5.1</td><td>260 °C</td><td>180 °C</td><td>glycol</td></tr>
<tr><td>DOT 5</td><td>260 °C</td><td>180 °C</td><td>silicone</td></tr>
</table>
<p>These are minimums. Fluids sold for track use usually go well beyond them; their makers publish both figures.</p>

<h2 id="water">Why fluid gets worse with age</h2>
<p>Glycol fluids (DOT 3, 4 and 5.1) absorb water from the air through hoses and the reservoir. Water lowers the boiling point, which is why the standard sets a separate wet figure. Fluid that is fine for the road can be well below its original boiling point after a year or two, and it looks no different.</p>

<h2 id="which">Which one to use</h2>
<ul>
<li>Use what your car's maker allows. Most modern cars take DOT 4; many take high-performance DOT 4 fluids sold for track use.</li>
<li>DOT 3, DOT 4 and DOT 5.1 can be mixed, but for a track day replace the old fluid completely.</li>
<li><strong>Never put DOT 5 (silicone) in a system made for glycol fluid</strong>, or the other way round. They do not mix.</li>
</ul>

<h2 id="when">When to bleed</h2>
<p>Bleed or flush the brakes with fresh fluid before your first track day, and again regularly if you do many. Fresh fluid from a sealed bottle is at its dry boiling point; an opened bottle starts absorbing water, so use fresh stock. If you are not confident bleeding brakes yourself, have a garage do it.</p>

<h2 id="signs">Signs of boiled fluid on track</h2>
<ul>
<li>The pedal goes long or soft, and may firm up again after a lap of cooling.</li>
<li>That is different from pad fade, where the pedal stays firm but the car stops less.</li>
</ul>
<p>Either way, slow down, do a cool-down lap without heavy braking and come in. Do not hold the car on the foot brake or the parking brake with very hot brakes; it can leave pad material on the discs.</p>
""",
 faqs=[
  ("Is DOT 5.1 better than DOT 4 for track days?", "Its minimum boiling points are higher, but many DOT 4 fluids sold for track use exceed them. Use a fluid your car's maker allows and compare the published dry and wet boiling points."),
  ("Can I mix DOT 4 and DOT 5.1?", "Yes, both are glycol fluids. For a track day, replace the old fluid completely. Never mix either with DOT 5 silicone fluid."),
  ("How often should I change brake fluid for track days?", "Before your first track day, and regularly if you do many. Fluid absorbs water over time, which lowers its boiling point."),
  ("What does a soft brake pedal on track mean?", "Often boiled fluid. Slow down, do a gentle cool-down lap and come in. Have the fluid replaced before going out again."),
 ],
 sources=[("FMVSS No. 116, Motor vehicle brake fluids (US eCFR)", "https://www.ecfr.gov/current/title-49/subtitle-B/chapter-V/part-571/subpart-B/section-571.116"),
          ("Clariant: brake fluid standards and minimum values", "https://www.clariant.com/Business-Units/Care-Chemicals/Automotive/Brake-Fluids")],
),

# ------------------------------------------------------------------ 5 Jan: tyre pressures
dict(
 slug="track-day-tyre-pressures",
 category="prep",
 publish="2027-01-05",
 nav="Tyre pressures",
 title="Track day tyre pressures: hot vs cold, and how to set them",
 h1="Track day tyre pressures",
 desc="Why tyre pressures rise on track, hot vs cold pressures, how to check them in the pits and adjust in small steps, and what to do before driving home.",
 lede="Tyre pressure is the free setting that changes how the car feels more than almost anything else. On track the pressures rise as the tyres heat up, so the number you set in the paddock is not the number you drive on.",
 keywords=["track day tyre pressures", "track day tire pressure", "hot vs cold tyre pressure", "tyre pressures for track", "best tire pressure for track day"],
 related=["underrated-track-day-mods", "track-day-checklist", "brake-fluid-track-days"],
 body="""
<h2 id="why">Why pressures change on track</h2>
<p>Air expands when it heats up. On track, tyres get much hotter than on the road, so their pressure rises during a session. A tyre that is right when cold in the paddock can be well over its best pressure a few laps later, and an over-inflated tyre has a smaller contact patch and less grip.</p>

<h2 id="target">Hot pressure is what matters</h2>
<p>What you want is the right pressure <strong>when the tyre is hot</strong>. Tyre makers and experienced drivers for your tyre and car are the best guide to that target; it differs between tyres, cars and circuits, so we do not give one number here. Start from the maker's road pressure or the advice for your tyre, then adjust from what you measure.</p>

<h2 id="routine">A simple routine</h2>
<ol>
<li><strong>Morning, cold:</strong> set all four tyres with the same gauge, before the sun heats one side of the car.</li>
<li><strong>After the first session:</strong> come straight into the pits and check all four within a minute or two, before they cool. Write the numbers down.</li>
<li><strong>Adjust in small steps</strong> towards your hot target, by letting air out while hot or adjusting the cold pressures for next time.</li>
<li><strong>Repeat</strong> after the next session until the hot pressures settle.</li>
</ol>

<h2 id="feel">What the car tells you</h2>
<ul>
<li>A car that feels greasy and slides more as a session goes on may be running too high when hot.</li>
<li>Tyres that feel vague, roll onto their shoulders or wear the outer edge hard may be too low.</li>
<li>Look at the tyre surface after a session: even marks across the tread are a good sign.</li>
</ul>

<h2 id="home">Before you drive home</h2>
<p>If you let air out while the tyres were hot, the pressures will drop further as they cool. <strong>Reset the pressures for the road before you leave.</strong> It is easy to forget at the end of a long day.</p>

<h2 id="gauge">The gauge</h2>
<p>Use one good gauge all day so the numbers compare, rather than mixing forecourt gauges and the car's own display.</p>
""",
 faqs=[
  ("Should I lower tyre pressures for a track day?", "Not by guesswork. Pressures rise as tyres heat up, so check them hot after a session and adjust in small steps towards the hot target for your tyre."),
  ("What is the difference between hot and cold tyre pressure?", "Cold is the pressure before driving; hot is after a session, when the air has heated and expanded. On track, hot pressure is the one that matters."),
  ("When should I check tyre pressures at a track day?", "In the morning when cold, and straight after each session, within a minute or two, before the tyres cool."),
 ],
),

# ------------------------------------------------------------------ 8 Jan: etiquette
dict(
 slug="track-day-etiquette",
 category="start",
 publish="2027-01-08",
 nav="Etiquette",
 title="Track day etiquette and overtaking rules: how to share the track",
 h1="Track day etiquette and overtaking",
 desc="How overtaking works on track days (point-bys and passing zones), using mirrors, pit entry and exit, what to do after a spin and paddock manners.",
 lede="A track day works because everyone follows the same few rules. Get these right and you will be welcome at any event, and you will enjoy it more.",
 keywords=["track day etiquette", "track day overtaking rules", "point by", "hpde passing rules", "track day rules"],
 related=["track-day-flags", "first-track-day", "track-day-checklist"],
 body="""
<h2 id="passing">Overtaking</h2>
<p>Track days are not races. Most organisers allow overtaking only in certain places and only when the car in front agrees:</p>
<ul>
<li><strong>Point-by:</strong> the driver being caught points with a hand out of the window to the side they want you to pass. Pass only on that side.</li>
<li><strong>Passing zones:</strong> many beginner groups allow passing only on named straights. Some days allow passing anywhere it is safe.</li>
<li><strong>Never in braking zones or corners</strong> unless the day's rules say otherwise.</li>
</ul>
<p>The briefing will tell you the rules for that day. If in doubt, do not pass.</p>

<h2 id="mirrors">Use your mirrors</h2>
<p>Check your mirrors on every straight. If a faster car is behind you, let it past early and on a straight. Lifting slightly and staying on your line is the clearest, safest way.</p>

<h2 id="pits">Pit entry and exit</h2>
<ul>
<li>Raise a hand or indicate before slowing to enter the pit lane, so the driver behind knows.</li>
<li>Keep to the pit lane speed limit.</li>
<li>When leaving, stay on the exit line until the end of the white line; do not cut across the racing line.</li>
</ul>

<h2 id="offs">If you spin or go off</h2>
<ul>
<li>If you spin, brake hard with the clutch down (or in neutral) and stay in the car unless it is on fire or a marshal tells you to get out.</li>
<li>Do not rejoin until it is clear and a marshal waves you on.</li>
<li>Check for gravel or grass on the tyres; drive slowly back to the pits if anything feels wrong.</li>
</ul>

<h2 id="cool">Cool-down lap</h2>
<p>After the chequered flag, drive a lap at reduced speed with little braking so the brakes and engine cool. Avoid holding the car on the parking brake with very hot brakes.</p>

<h2 id="paddock">In the paddock</h2>
<ul>
<li>Keep your space tidy and your tools out of the way.</li>
<li>Drive slowly in the paddock; there are people walking.</li>
<li>Ask before filming other people's cars up close, and help a neighbour who is stuck: you may need the favour back.</li>
</ul>
""",
 faqs=[
  ("What is a point-by on a track day?", "A hand signal out of the window, pointing to the side the driver behind should pass on. Pass only on that side."),
  ("Can you overtake anywhere on a track day?", "It depends on the event. Many beginner groups allow passing only on named straights with a point-by. The briefing explains the day's rules."),
  ("What should I do if I spin on track?", "Brake hard with the clutch down, stay in the car unless it is on fire or a marshal says otherwise, and rejoin only when a marshal waves you on."),
 ],
),

# ------------------------------------------------------------------ 11 Jan: phone as lap timer
dict(
 slug="phone-lap-timer-mount-heat",
 category="data",
 publish="2027-01-11",
 nav="Phone on track",
 title="Using your phone as a lap timer: mounting, heat and battery on track days",
 h1="Using your phone as a lap timer",
 desc="How to mount a phone for lap timing on track days, keep it from overheating in the sun, keep the battery going and get the best GPS signal.",
 lede="A phone is a capable lap timer. To get through a whole track day it needs a solid mount, a view of the sky, and some help staying cool.",
 keywords=["phone lap timer", "iphone lap timer", "phone mount for track day", "iphone overheating in car", "lap timer app"],
 related=["lap-timer", "racebox-mini-tested", "how-to-read-telemetry"],
 body="""
<h2 id="mount">Mounting</h2>
<ul>
<li>Use a <strong>rigid mount</strong> that will not move under braking or over kerbs. A phone that falls into the footwell is a hazard.</li>
<li>Keep it <strong>out of airbag zones</strong> and away from anything you need to see or reach.</li>
<li>Place it where the screen is glanceable without looking down: low on the windscreen or on the dash.</li>
</ul>

<h2 id="sky">Signal</h2>
<p>The phone's GPS needs a view of the sky through the glass. Avoid mounting it under a metal roof edge or behind tinted strips at the top of the windscreen. For finer timing, an external GPS receiver on the windscreen does the positioning and the phone only records; see <a href="/guides/racebox-mini-tested/">our RaceBox Mini test</a>.</p>

<h2 id="heat">Heat</h2>
<p>Apple designs iPhones for use in ambient temperatures between 0 and 35 °C. Behind a windscreen in summer sun, a phone running GPS and the screen can get hotter than that. When it does, it protects itself: charging slows or stops and the screen dims, and in the end it can show a temperature warning.</p>
<ul>
<li>Keep the phone out of direct sun when you can, or shade it between sessions.</li>
<li>Turn the screen brightness down if you do not need to read it while driving.</li>
<li>Take the phone out of a thick case.</li>
<li>Let it cool in the shade between sessions rather than leaving it on the dash.</li>
</ul>

<h2 id="battery">Battery</h2>
<p>GPS, Bluetooth and a bright screen use a lot of power. Start the day full and charge between sessions. Charging while driving in the heat adds more heat, so on a hot day charging in the shade between sessions is often better than charging on the dash.</p>

<h2 id="tracky">Tracky tips</h2>
<ul>
<li>Tracky keeps recording when you lock the screen or switch apps, which saves battery and heat. Do not swipe it away: that ends the recording.</li>
<li>Connect your GPS receiver and any OBD reader before you leave the pits.</li>
<li>On iPhone with CarPlay, you can keep the timing on the car's screen.</li>
</ul>
""",
 faqs=[
  ("Can I use my phone as a lap timer?", "Yes. A phone's GPS is enough for lap times and learning a circuit. An external GPS receiver gives finer detail."),
  ("Why does my iPhone overheat in the car?", "Apple designs iPhones for 0 to 35 °C ambient. Sun through the windscreen, GPS, a bright screen and charging all add heat; the phone then slows charging and dims the screen."),
  ("Where should I mount my phone for a track day?", "On a rigid mount with a view of the sky, out of airbag zones, where you can glance at it without looking down."),
 ],
 sources=[("Apple: If your iPhone or iPad gets too hot or too cold", "https://support.apple.com/118431")],
),

# ------------------------------------------------------------------ 13 Jan: helmets
dict(
 slug="track-day-helmets",
 category="prep",
 publish="2027-01-13",
 nav="Helmets",
 title="Helmets for track days: Snell SA2025, FIA 8859 and ECE 22.06 explained",
 h1="Helmets for track days",
 desc="Which helmet you need for a track day: what Snell SA2025, SA2020, FIA 8859 and ECE 22.06 mean, car vs motorcycle helmets, fit and when to replace.",
 lede="Every track day asks for a helmet, and the labels inside them can be confusing. Here is what the main standards mean, so you can buy one your organiser accepts.",
 keywords=["track day helmet", "snell sa2025", "fia 8859", "ece 22.06", "helmet for hpde", "best helmet for track days"],
 related=["track-day-checklist", "first-track-day", "underrated-track-day-mods"],
 body="""
<h2 id="first">Start with your organiser's rules</h2>
<p>Each organiser decides which helmet standards it accepts. Many track days accept good motorcycle helmets; some clubs and HPDE groups ask for a car racing helmet. Check before you buy.</p>

<h2 id="standards">The standards you will see</h2>
<table>
<tr><th>Label</th><th>What it is</th></tr>
<tr><td><strong>Snell SA2025</strong></td><td>The current Snell standard for car racing helmets, in force from 1 October 2025. Its impact tests are aligned with FIA 8859-2024.</td></tr>
<tr><td><strong>Snell SA2020</strong></td><td>The previous Snell car racing standard, still widely accepted.</td></tr>
<tr><td><strong>FIA 8859-2024 / 8859-2015</strong></td><td>The FIA's helmet standards, usually required for international racing and accepted by most clubs.</td></tr>
<tr><td><strong>Snell M2025 / M2020</strong></td><td>Snell's motorcycle helmet standards.</td></tr>
<tr><td><strong>ECE 22.06 / 22.05</strong></td><td>The UN-ECE motorcycle helmet standards used in Europe, Australia and elsewhere for road helmets. Many track days accept them.</td></tr>
</table>
<p>A helmet can carry more than one label. Motorsport UK, for example, accepts a helmet as long as at least one of its standards is still valid.</p>

<h2 id="sa-vs-m">Car (SA) or motorcycle (M, ECE) helmet?</h2>
<p>Car racing helmet standards (Snell SA, FIA) include a fire-resistance test, and most such helmets can be fitted to a head and neck restraint. Motorcycle helmets are designed and tested for road riding. For an occasional track day in a road car, a good motorcycle helmet is often accepted; if you plan to move towards racing, buy a car racing helmet once.</p>

<h2 id="fit">Fit</h2>
<ul>
<li>Snug all round with no pressure points, cheek pads firm against your face.</li>
<li>It should not roll forward or back when you push it with the strap done up.</li>
<li>Try it on sitting in your car: check you have space to the roof and can see the mirrors.</li>
</ul>

<h2 id="replace">When to replace</h2>
<ul>
<li>After any significant impact, even if you cannot see damage.</li>
<li>When the standard on its label is no longer accepted by your organiser.</li>
<li>When the lining is worn and the fit is loose.</li>
</ul>
<p>Avoid second-hand helmets: you cannot know their history.</p>
""",
 faqs=[
  ("Can I use a motorcycle helmet for a track day?", "Often yes, if it meets a standard the organiser accepts, such as ECE 22.06 or Snell M2020 or M2025. Some clubs require a car racing helmet."),
  ("What is Snell SA2025?", "The current Snell standard for car racing helmets, in force from 1 October 2025, with impact tests aligned with FIA 8859-2024."),
  ("Is Snell SA2020 still accepted?", "Widely, yes. Check your organiser's rules for the standards they accept."),
 ],
 sources=[("Snell Foundation: SA2025 takes effect 1 October 2025", "https://smf.org/standards/sa/2025/SA2025_Press_Release.pdf"),
          ("Snell SA2025 standard (aligned with FIA 8859-2024)", "https://smf.org/standards/sa/2025/SA2025_cover_Final_04012024_Revision_1-04-25-2025.pdf"),
          ("Motorsport UK: dual standard helmets", "https://www.motorsportuk.org/?p=20457309")],
),

# ------------------------------------------------------------------ 15 Jan: understeer / oversteer
dict(
 slug="understeer-oversteer",
 category="driving",
 publish="2027-01-15",
 nav="Understeer and oversteer",
 title="Understeer and oversteer: what they are, why they happen and what to do",
 h1="Understeer and oversteer",
 desc="Understeer and oversteer explained for track days: what each feels like, the usual causes (entry speed, throttle, lifting) and how to correct them safely.",
 lede="Understeer is when the car turns less than you asked; oversteer is when the rear steps out and the car turns more. Both are the car telling you it has run out of grip at one end.",
 keywords=["understeer vs oversteer", "what is understeer", "what is oversteer", "lift off oversteer", "how to fix understeer"],
 related=["racing-line", "trail-braking", "how-to-get-faster-on-track"],
 body="""
<h2 id="under">Understeer</h2>
<p>The front tyres run out of grip first. You turn the wheel and the car keeps going wider than you want. It is the most common thing drivers meet on track days.</p>
<p><strong>Usual causes:</strong> arriving too fast, turning in too quickly, or getting on the throttle hard while still turning.</p>
<p><strong>What to do:</strong> do not add more steering; it rarely helps. Ease off the throttle smoothly to let the front grip return, and unwind a little steering. Next lap, arrive a little slower and turn in more gently.</p>

<h2 id="over">Oversteer</h2>
<p>The rear tyres run out of grip first and the back of the car slides out, so the car rotates more than you asked.</p>
<p><strong>Usual causes:</strong> too much throttle out of a slow corner in a powerful rear-wheel-drive car, or lifting off the throttle suddenly mid-corner (lift-off oversteer), which shifts weight to the front and unloads the rear.</p>
<p><strong>What to do:</strong> look where you want to go and steer that way, smoothly and only as much as needed. Avoid sudden lifts or stabs at the brake mid-slide. If it goes too far, both feet in (brake and clutch) and come to a stop.</p>

<h2 id="balance">Balance is the goal</h2>
<p>A car on the limit is always a little of one or the other. Smooth inputs keep the weight where you want it: gentle braking as you turn in helps the front grip; steady throttle from the apex keeps the rear settled. See <a href="/guides/trail-braking/">trail braking</a>.</p>

<h2 id="data">Seeing it in your data</h2>
<p>Understeer often shows as a lower minimum speed than on your best lap in the same corner and a later return to the throttle. Compare laps corner by corner in Tracky to find where it happens. See <a href="/guides/how-to-read-telemetry/">how to read telemetry</a>.</p>

<h2 id="setup">When it is the car</h2>
<p>If a car understeers or oversteers in every corner however you drive it, tyre pressures, alignment and worn suspension parts are the first things to check. See <a href="/guides/track-day-tyre-pressures/">tyre pressures</a> and <a href="/guides/underrated-track-day-mods/">the most underrated mods</a>.</p>
""",
 faqs=[
  ("What is the difference between understeer and oversteer?", "Understeer: the front loses grip first and the car runs wide. Oversteer: the rear loses grip first and the back slides out."),
  ("How do I correct understeer?", "Ease off the throttle smoothly and unwind a little steering so the front tyres grip again. Next lap, arrive slower and turn in more gently."),
  ("What is lift-off oversteer?", "Oversteer caused by lifting off the throttle suddenly mid-corner, which moves weight to the front and unloads the rear tyres."),
 ],
),

# ------------------------------------------------------------------ 18 Jan: learn a new track
dict(
 slug="learn-a-new-track",
 category="driving",
 publish="2027-01-18",
 nav="Learn a new track",
 title="How to learn a new track fast: maps, onboard video, reference points and sectors",
 h1="How to learn a new track",
 desc="How to learn a circuit quickly for a track day: study the map and onboard video, pick reference points, build speed in steps and use sector times.",
 lede="The first laps at a new circuit are about learning, not lap time. With some preparation at home and a plan for the day, you will be confident sooner and safer.",
 keywords=["how to learn a new track", "learning a race track", "track day new circuit", "reference points", "track map"],
 related=["racing-line", "how-to-get-faster-on-track", "first-track-day", "how-to-read-telemetry"],
 body="""
<h2 id="home">Before the day</h2>
<ul>
<li><strong>Study the map.</strong> Learn the order of the corners and which ones lead onto long straights.</li>
<li><strong>Watch onboard video</strong> from a car like yours, and say each corner out loud before it comes.</li>
<li><strong>Read the circuit's own guide</strong> if it has one: many list the tricky corners and the run-off areas.</li>
</ul>

<h2 id="walk">On the day, before you drive</h2>
<p>If the organiser offers a track walk or a sighting lap, take it. Look for bumps, camber, kerbs you can and cannot use, and fixed markers for braking and turn-in.</p>

<h2 id="points">Pick reference points</h2>
<p>For each corner, choose three fixed points: where you brake, where you turn in and where the apex is. Boards, kerb ends, marks on the tarmac and posts all work. Use the same points every lap, and change them one at a time.</p>

<h2 id="steps">Build speed in steps</h2>
<ol>
<li>First session: learn the way round and where the flag posts are. Drive well within the car.</li>
<li>Second: settle your reference points and a consistent line.</li>
<li>Then: bring braking points forward a little where the corner feels easy.</li>
</ol>

<h2 id="sectors">Use sector times</h2>
<p>Sectors split the lap into parts, so you can see which part improved. In Tracky, the ideal lap, built from your best sectors, shows what you can already do; the gap between it and your best lap is where consistency will find time. Tracky knows more than a thousand circuits, so lap and sector timing work from your first lap.</p>
""",
 faqs=[
  ("How do you learn a race track quickly?", "Study the map and onboard video at home, pick fixed reference points for each corner, and build speed in steps over several sessions."),
  ("What are reference points on a track?", "Fixed markers such as boards, kerbs and marks on the tarmac that you use every lap for braking, turning in and the apex."),
  ("How many laps does it take to learn a track?", "It varies. Many drivers feel confident after a few sessions; the key is a consistent line before chasing time."),
 ],
),

]
