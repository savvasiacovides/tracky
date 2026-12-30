"""How to choose a lap timer app, and Tracky beside other lap timers (owner, 29 December 2026: "build the guide too yes,
and build comparison as well to other apps where we show the better things tracky has").

Rules, because these pages name other makers' products (Directive 2006/114/EC, art. 4: compare like with like, objectively,
only facts that can be checked, without belittling):
- Every line about another product comes from its maker's own page, listed under Sources, read on CHECKED.
- What a maker's page does not mention is written "Not listed", never "No".
- Each page says where the other product is the better choice, and that Tracky is ours.
- No prices, no user reviews, no logos. Check all of it again when CHECKED is three months old or a maker changes its page.
"""

CHECKED = "29 December 2026"
MADE = "Tracky is ours, so read this page knowing that. "
DISCLOSE = (MADE + "Everything about other products comes from their makers' own pages, listed under Sources and read on " + CHECKED
            + ". “Not listed” means the maker's page does not mention it, not that it cannot be done. Product names belong to their owners, "
            "who have no part in this page.")

T_STORE = ("Tracky on the App Store", "https://apps.apple.com/app/id6834075653")
RC = [("RaceChrono Pro on the App Store (maker's description)", "https://apps.apple.com/app/id1129429340"), ("RaceChrono, the maker's website", "https://racechrono.com/")]
HL = [("LapTimer editions, the maker's website", "https://gps-laptimer.de/products"), ("Harry's LapTimer Grand Prix on the App Store (maker's description and release notes)", "https://apps.apple.com/us/app/id363556704")]
TA = [("TrackAddict on the App Store (maker's description)", "https://apps.apple.com/us/app/trackaddict/id632355692"), ("TrackAddict on Google Play", "https://play.google.com/store/apps/details?id=com.hptuners.trackaddict")]
GC = [("Garmin Catalyst 2, the maker's announcement", "https://www.garmin.com/en-AU/blog/optimise-time-on-the-track-with-the-cutting-edge-garmin-catalyst-2/")]
NL = "Not listed"


def table(names, rows):
    head = "<tr><th></th>" + "".join(f"<th>{n}</th>" for n in names) + "</tr>"
    return f'<table class="vs c{len(names)}">' + head + "".join(
        "<tr><th>" + r[0] + "</th>" + "".join(f'<td data-n="{n}">{c}</td>' for n, c in zip(names, r[1:])) + "</tr>" for r in rows) + "</table>"


GPS = "Phone, or Bluetooth receivers such as RaceBox, Qstarz, Dragy and Dual XGPS"
COACH = "Yes: names the corners with the most time and what your quickest pass did differently, and calls it out before the corner on your next session"
PADDOCK = "Yes: posts, stories, groups, events and messages"

COMPARE = [
# ------------------------------------------------------------------ the guide
dict(
 slug="how-to-choose-a-lap-timer-app", category="data", publish="2026-12-30", nav="Choose a lap timer app",
 title="How to choose a lap timer app for track days",
 h1="How to choose a lap timer app",
 desc="Eight things to check before you trust a lap timer app on a track day: circuits, GPS receivers, the live screen, analysis, video, car data, cost and your files.",
 lede="Most lap timer apps can time a lap. What separates them is what happens when the signal is poor, what you can read at speed, and whether they tell you anything useful afterwards. Check these eight things before the day, not in the pit lane.",
 keywords=["how to choose a lap timer app", "best lap timer app for track days", "track day app", "lap timer app iphone", "lap timer app android", "gps lap timer app"],
 related=["lap-timer-apps-compared", "lap-timer", "racebox-mini-tested", "how-to-read-telemetry"],
 disclosure="We make Tracky, the lap timer and telemetry app for track days. The checks below apply to any app, and each says how Tracky does.",
 body="""
<h2 id="short">The short answer</h2>
<p>Choose an app that <strong>knows your circuit</strong>, <strong>connects to a faster GPS receiver</strong> if you may buy one, shows <strong>one large figure you can read at a glance</strong>, and tells you <strong>where in the lap the time is</strong>, not only how long the lap took. Then try it on an ordinary road drive before you rely on it.</p>

<h2 id="circuit">1. Does it know your circuit?</h2>
<p>A lap timer needs the start and finish line. Good apps find a known circuit by themselves and let you draw your own lines anywhere else. Look your circuit up before the day, and check the layout: many circuits run more than one. <em>Tracky finds more than a thousand circuits by itself and lets you draw a start, finish and sectors anywhere.</em></p>

<h2 id="gps">2. Which GPS receivers does it read?</h2>
<p>A phone's own GPS gives about one position a second. That is fine for a first day. For comparing small changes you want 10 or 25 positions a second from an external receiver, and not every app reads every receiver. If you already own one, start from its name. <em>Tracky works with the phone alone and reads RaceBox, Qstarz, Dragy, Dual XGPS and other receivers over Bluetooth.</em> See <a href="/guides/lap-timer/">why the rate matters</a>.</p>

<h2 id="live">3. Can you read it while driving?</h2>
<p>At speed you have a fraction of a second. One large number, such as the gap to your best lap, beats ten small ones. Better still is not having to look: spoken lap times, or the car's own screen. Set the screen up before you go out. <em>In Tracky you build your own live screens, lap times are spoken at the line, and on iPhone the gap shows on CarPlay.</em></p>

<h2 id="after">4. What does it tell you afterwards?</h2>
<p>A list of lap times tells you whether you were quicker. To know why, you need sectors, a speed trace of one lap over another, and ideally something that points at the corner. Ask of any app: after a session, how many steps until I know which corner to work on? <em>Tracky's coach names the corners with the most time and what your quickest pass did differently there.</em> See <a href="/guides/how-to-read-telemetry/">how to read telemetry</a>.</p>

<h2 id="video">5. How does it handle video?</h2>
<p>Three questions: can it film with the phone, can it use the action camera you own, and does it line the video up with the data by itself? Lining video up by hand is the job people give up on. Check too whether an exported video carries the app's logo. <em>Tracky films with the phone, starts and stops a GoPro, and draws your figures over the lap.</em></p>

<h2 id="car">6. Does it read your car?</h2>
<p>With an OBD reader an app can record revs, speed and throttle beside the lap. The reader and the car both matter, and few cars send brake pressure or steering angle this way. Make sure the app names the reader you plan to buy. <em>Tracky reads OBDLink MX+, Carista and most Bluetooth ELM327 readers.</em></p>

<h2 id="cost">7. What is free, and what is not?</h2>
<p>Read the limits, not the word "free". Common ones are a small number of saved sessions, a logo on videos, no external GPS, or analysis behind a subscription. <em>Everything in Tracky is free.</em></p>

<h2 id="files">8. Can you take your data with you?</h2>
<p>You will change phones, and perhaps apps. Check that sessions are kept somewhere other than the phone, which formats the app imports, and which it exports. <em>Tracky keeps your sessions with your account and imports RaceChrono, VBO, GPX, NMEA and CSV files. It does not export CSV or VBO today; if you work in other analysis software, choose an app that does.</em></p>

<h2 id="try">Try it before the day</h2>
<ol>
<li>Install it, connect everything you will use, and record an ordinary drive within the law.</li>
<li>Check the recording: is the line where you drove, is the video lined up, did every device stay connected?</li>
<li>Fix the phone firmly, plug it in, and switch notifications off. See <a href="/guides/phone-lap-timer-mount-heat/">your phone as a lap timer</a>.</li>
<li>Ask the organiser whether timing is allowed. Some track days do not permit it.</li>
</ol>
<p>Ready to compare names? See <a href="/guides/lap-timer-apps-compared/">lap timer apps compared</a>.</p>
""",
 faqs=[
  ("What is the best lap timer app for track days?", "The one that knows your circuit, reads the GPS receiver you own and shows you which corner to work on. Tracky does all three free on iPhone and Android; our comparison page says where other apps are the better choice."),
  ("Do I need a GPS receiver to use a lap timer app?", "No. The phone alone is enough for lap times on a first track day. A 10 Hz or 25 Hz receiver gives more exact times, speeds and lines."),
  ("Are lap timer apps allowed on track days?", "It depends on the organiser. Some do not permit timing at all. Ask before the day."),
  ("Can a lap timer app work without mobile signal?", "Timing uses GPS, not the mobile network. Install the app and open your circuit before you leave home."),
 ],
),

# ------------------------------------------------------------------ all of them
dict(
 slug="lap-timer-apps-compared", category="compare", publish="2026-12-30", nav="Lap timer apps compared",
 title="Best lap timer apps for track days, compared",
 h1="Lap timer apps for track days, compared",
 desc="Tracky, RaceChrono Pro, Harry's LapTimer and TrackAddict side by side: cost, circuits, GPS, OBD, video, coaching and CarPlay, from each maker's own page.",
 lede="Four apps that turn a phone into a lap timer, asked the same questions. All four time laps with sectors, read external GPS receivers and OBD readers, and put data over video. This is where they differ.",
 keywords=["best lap timer app", "lap timer apps compared", "racechrono alternative", "harry's laptimer alternative", "trackaddict alternative", "best track day app", "free lap timer app"],
 related=["tracky-vs-racechrono", "tracky-vs-harrys-laptimer", "tracky-vs-trackaddict", "how-to-choose-a-lap-timer-app"],
 disclosure=DISCLOSE,
 body="""
<h2 id="table">Side by side</h2>
""" + table(["Tracky", "RaceChrono Pro", "Harry's LapTimer", "TrackAddict"], [
  ("Cost", "Free, everything included", "Paid app (a basic RaceChrono exists for Android)", "Paid, three editions", "Free edition with limits; paid Pro"),
  ("Runs on", "iPhone, Android", "iPhone, iPad, Android", "iPhone, iPad, Android", "iPhone, iPad, Android"),
  ("Known circuits", "More than 1,000", "More than 2,600", "More than 1,300", "More than 1,000"),
  ("Draw your own track", "Yes", "Yes", "Yes", "Yes"),
  ("Coach that names the corners", "Yes", NL, NL, NL),
  ("Spoken cues before a corner", "Yes", NL, NL, NL),
  ("CarPlay", "Yes", NL, "Yes", NL),
  ("Data over video", "Yes", "Yes", "Petrolhead and Grand Prix editions", "Yes; the free edition adds a logo"),
  ("Several cameras in one picture", "Yes", "Yes", "Grand Prix edition", NL),
  ("Heart rate", "Yes", "Yes", "Health integration in Grand Prix", NL),
  ("Posts, groups and events with other drivers", "Yes", NL, "Online racing and a Hall of Fame", NL),
  ("Exports CSV or VBO", "No", "Yes", "See the maker's page", "Exports to RaceRender"),
 ]) + """
<p>Apps change often. If you find something out of date here, write to <a href="mailto:info@trackyapp.eu">info@trackyapp.eu</a> and we will correct it.</p>

<h2 id="which">Which one for whom</h2>
<ul>
<li><strong>Choose Tracky</strong> if you want to be told which corner to work on, want everything without paying, and like sharing track days with other drivers in the same app. <a href="https://trackyapp.eu/#app">See the app</a>.</li>
<li><strong>Choose RaceChrono Pro</strong> if you use an iPad, work in other analysis software and need CSV or VBO files, or drive somewhere only the largest circuit list covers. <a href="/guides/tracky-vs-racechrono/">Tracky and RaceChrono</a>.</li>
<li><strong>Choose Harry's LapTimer</strong> if you want an app with an Apple Watch version, or film with Sony cameras that it can control. <a href="/guides/tracky-vs-harrys-laptimer/">Tracky and Harry's LapTimer</a>.</li>
<li><strong>Choose TrackAddict</strong> if you also drag race or rally, want to read and clear engine codes in the same app, or edit in RaceRender. <a href="/guides/tracky-vs-trackaddict/">Tracky and TrackAddict</a>.</li>
</ul>
<p>Thinking of a dedicated device instead? See <a href="/guides/tracky-vs-garmin-catalyst/">Tracky and the Garmin Catalyst 2</a>.</p>

<h2 id="accuracy">Which is the most accurate?</h2>
<p>Any of them can only be as exact as the GPS it is given. With the phone alone every app sees about one position a second; with the same 25 Hz receiver they all see 25. The receiver makes a bigger difference than the app. We have not timed these apps against each other on track, so we do not claim that one times a lap better than another.</p>
""",
 faqs=[
  ("What is the best free lap timer app?", "Tracky is free with everything included on iPhone and Android. TrackAddict has a free edition that, according to its maker, stores three recordings and adds a logo to videos."),
  ("Which lap timer apps work with CarPlay?", "Tracky does, and Harry's LapTimer lists CarPlay support in its release notes. RaceChrono Pro and TrackAddict do not list it on their pages as of " + CHECKED + "."),
  ("Which lap timer app has the most tracks?", "RaceChrono Pro lists the most of these four, more than 2,600. Harry's LapTimer lists more than 1,300; Tracky and TrackAddict more than 1,000 each. All four let you add your own."),
  ("Which lap timer app has a coach?", "Of these four, Tracky is the only one whose page lists a coach: it names the corners with the most time and what the quickest pass did differently."),
 ],
 sources=[T_STORE] + RC + HL + TA,
),

# ------------------------------------------------------------------ RaceChrono
dict(
 slug="tracky-vs-racechrono", category="compare", publish="2026-12-30", nav="Tracky vs RaceChrono",
 title="Tracky vs RaceChrono: features compared",
 h1="Tracky and RaceChrono compared",
 desc="Tracky or RaceChrono Pro? Cost, circuits, GPS receivers, analysis, coaching, CarPlay, video and file export compared, and how to open RaceChrono sessions in Tracky.",
 lede="RaceChrono is one of the best-known lap timer apps, with a long list of supported devices. Tracky is newer, and its coach tells you which corners hold the most time. Here is how they differ, and when RaceChrono is the better choice.",
 keywords=["racechrono", "racechrono alternative", "tracky vs racechrono", "racechrono pro", "apps like racechrono", "racechrono carplay", "racechrono rcz import"],
 related=["lap-timer-apps-compared", "how-to-choose-a-lap-timer-app", "racebox-mini-tested", "how-to-read-telemetry"],
 disclosure=DISCLOSE,
 body="""
<h2 id="short">The short answer</h2>
<p><strong>Tracky</strong> is free, coaches you corner by corner, shows the gap on CarPlay and has the Paddock, where drivers share their track days. <strong>RaceChrono Pro</strong> is a paid app with a larger circuit list, an iPad version and export to CSV and VBO for other analysis software.</p>

<h2 id="table">Side by side</h2>
""" + table(["Tracky", "RaceChrono Pro"], [
  ("Cost", "Free, everything included", "Paid app; a basic version without video or OBD exists for Android"),
  ("Runs on", "iPhone (iOS 17 or later), Android 10 or later", "iPhone and iPad (iOS 15.6 or later), Android"),
  ("Known circuits", "More than 1,000", "More than 2,600"),
  ("Sectors and optimal lap", "Yes, and an achievable lap", "Yes"),
  ("Coach that names the corners", COACH, NL),
  ("Spoken lap times", "Yes", NL),
  ("CarPlay", "Yes, on iPhone", NL),
  ("GPS", GPS, "Phone, or RaceBox, Qstarz, Dragy, Columbus, Dual XGPS, VBOX Sport and Garmin GLO"),
  ("OBD readers", "OBDLink MX+, Carista and most Bluetooth ELM327 readers", "OBDLink, Carista, Veepeak, Vgate, Kiwi, Dragy OBD and others, also over Wi-Fi"),
  ("Heart rate", "Yes", "Yes"),
  ("Data over video", "Yes, 20 looks", "Yes, configurable"),
  ("Several cameras in one picture", "Yes", "Yes"),
  ("Starts a GoPro", "Yes", "Yes"),
  ("Feed, groups and events", PADDOCK, NL),
  ("Imports", "RaceChrono .rcz, VBO, GPX, NMEA, CSV", "See the maker's page"),
  ("Exports data", "PDF report and Tracky's own file", "ODS, NMEA, VBO, CSV"),
 ]) + """
<h2 id="tracky">Where Tracky does more</h2>
<ul>
<li><strong>It says what to do next.</strong> The coach lays every lap over your best one, names the three places with the most time and says what your quickest pass did differently: braked later, carried more speed, went back to full throttle sooner. On your next session it says so a few seconds before the corner.</li>
<li><strong>You need not look at the phone.</strong> Lap times are spoken, and on iPhone the gap to your best lap is on the car's own screen through CarPlay.</li>
<li><strong>It is free.</strong> No paid version, no limit on sessions.</li>
<li><strong>Other drivers are in it.</strong> Posts, stories, groups and events are part of the app.</li>
</ul>

<h2 id="racechrono">Where RaceChrono Pro is the better choice</h2>
<ul>
<li>You analyse in other software and need CSV, VBO, NMEA or ODS files. Tracky does not export those today.</li>
<li>You want to work on an iPad.</li>
<li>Your circuit is on its list of more than 2,600 and not on ours, and you would rather not draw the lines yourself.</li>
<li>You use a Wi-Fi OBD reader, or a receiver only RaceChrono lists.</li>
</ul>

<h2 id="move">Moving your RaceChrono sessions to Tracky</h2>
<p>Tracky opens RaceChrono's own <code>.rcz</code> session files. Share a session from RaceChrono as a file, open it with Tracky, and its laps, sectors and graphs are there, with the coach on top. You can keep using both.</p>
""",
 faqs=[
  ("Is Tracky a RaceChrono alternative?", "Yes. Both time laps with sectors, read external GPS receivers and OBD readers and draw data over video. Tracky is free and adds a corner-by-corner coach, CarPlay and a social feed; RaceChrono Pro has more circuits, an iPad version and CSV and VBO export."),
  ("Can Tracky open RaceChrono files?", "Yes. Tracky imports RaceChrono's .rcz sessions with their laps and sectors."),
  ("Does RaceChrono work with CarPlay?", "RaceChrono's website and App Store page do not list CarPlay as of " + CHECKED + ". Tracky works with CarPlay on iPhone."),
  ("Is RaceChrono more accurate than Tracky?", "Both depend on the GPS receiver. With the same receiver both get the same positions. We have not tested them against each other on track."),
 ],
 sources=[T_STORE] + RC,
),

# ------------------------------------------------------------------ Harry's
dict(
 slug="tracky-vs-harrys-laptimer", category="compare", publish="2026-12-30", nav="Tracky vs Harry's LapTimer",
 title="Tracky vs Harry's LapTimer: features compared",
 h1="Tracky and Harry's LapTimer compared",
 desc="Tracky or Harry's LapTimer? Editions and cost, circuits, video, CarPlay, Apple Watch, coaching and online features compared, from each maker's own page.",
 lede="Harry's LapTimer has been around for many years and comes in three editions, each adding more. Tracky is one free app with everything in it. Here is how they differ, and when Harry's LapTimer is the better choice.",
 keywords=["harry's laptimer", "harrys laptimer", "harry's laptimer alternative", "tracky vs harry's laptimer", "laptimer grand prix", "laptimer petrolhead", "harry's lap timer android"],
 related=["lap-timer-apps-compared", "how-to-choose-a-lap-timer-app", "lap-timer", "how-to-read-telemetry"],
 disclosure=DISCLOSE,
 body="""
<h2 id="short">The short answer</h2>
<p><strong>Tracky</strong> is one free app with a coach that names the corners to work on, and video, analysis and CarPlay included. <strong>Harry's LapTimer</strong> is a paid app in three editions (Rookie, Petrolhead, Grand Prix), with an Apple Watch version, online racing, and control of Sony as well as GoPro cameras in the top edition.</p>

<h2 id="table">Side by side</h2>
""" + table(["Tracky", "Harry's LapTimer"], [
  ("Cost", "Free, everything included", "Paid: Rookie, Petrolhead or Grand Prix; upgrades between them"),
  ("Runs on", "iPhone (iOS 17 or later), Android 10 or later", "iPhone and iPad (iOS 15 or later), Apple Watch, Android"),
  ("Known circuits", "More than 1,000", "More than 1,300"),
  ("Predicted lap", "Yes", "Yes"),
  ("Coach that names the corners", COACH, NL),
  ("Spoken lap times", "Yes", NL),
  ("CarPlay", "Yes, on iPhone", "Yes, in its release notes since 2025"),
  ("External GPS and OBD", "Yes", "Yes"),
  ("Data over video", "Yes, 20 looks", "Petrolhead and Grand Prix"),
  ("Several cameras", "Yes", "Grand Prix: iOS devices, GoPro and Sony"),
  ("Online", PADDOCK, "Online racing, a Hall of Fame and friends watched live"),
  ("Live view for your crew", "Yes", "Yes, peers in real time (Petrolhead and up)"),
 ]) + """
<h2 id="tracky">Where Tracky does more</h2>
<ul>
<li><strong>One app, nothing to unlock.</strong> Video, several cameras, analysis and the coach are all there from the first session, free.</li>
<li><strong>It reads the graphs for you.</strong> The coach names the corners with the most time and what your quickest pass did differently, then reminds you by voice before the corner.</li>
<li><strong>A feed made for track days.</strong> Posts, stories, groups and events for clubs and organisers.</li>
</ul>

<h2 id="harry">Where Harry's LapTimer is the better choice</h2>
<ul>
<li>You want the app on an Apple Watch or an iPad.</li>
<li>You film with Sony cameras and want the app to control them.</li>
<li>You want online racing against other drivers' laps.</li>
</ul>
""",
 faqs=[
  ("Is there a free alternative to Harry's LapTimer?", "Tracky is free with everything included, on iPhone and Android: lap and sector timing, external GPS, OBD, video with your data drawn on, and a coach."),
  ("Does Harry's LapTimer work with CarPlay?", "Yes, its App Store release notes list CarPlay support since 2025. Tracky works with CarPlay too."),
  ("What is the difference between Rookie, Petrolhead and Grand Prix?", "According to the maker, Rookie records laps and data, Petrolhead adds video, and Grand Prix adds several cameras and more analysis."),
 ],
 sources=[T_STORE] + HL,
),

# ------------------------------------------------------------------ TrackAddict
dict(
 slug="tracky-vs-trackaddict", category="compare", publish="2026-12-30", nav="Tracky vs TrackAddict",
 title="Tracky vs TrackAddict: features compared",
 h1="Tracky and TrackAddict compared",
 desc="Tracky or TrackAddict? What the free edition limits, circuits, video, coaching, CarPlay, drag racing and engine codes compared, from each maker's own page.",
 lede="TrackAddict, by HP Tuners, covers more kinds of driving than most lap timers, from circuits to drag strips. Tracky does one thing, track days, and coaches you afterwards. Here is how they differ, and when TrackAddict is the better choice.",
 keywords=["trackaddict", "track addict app", "trackaddict alternative", "tracky vs trackaddict", "trackaddict pro", "hp tuners trackaddict", "free lap timer app"],
 related=["lap-timer-apps-compared", "how-to-choose-a-lap-timer-app", "lap-timer", "how-to-read-telemetry"],
 disclosure=DISCLOSE,
 body="""
<h2 id="short">The short answer</h2>
<p><strong>Tracky</strong> is free without limits and tells you which corners to work on. <strong>TrackAddict</strong> has a free edition with limits and a paid Pro, times drag, rally and autocross runs as well as laps, and reads and clears engine codes.</p>

<h2 id="table">Side by side</h2>
""" + table(["Tracky", "TrackAddict"], [
  ("Cost", "Free, everything included", "Free edition; paid Pro"),
  ("Runs on", "iPhone (iOS 17 or later), Android 10 or later", "iPhone and iPad (iOS 13 or later), Android"),
  ("Limits of the free version", "None", "Three stored recordings, no live telemetry, a logo on videos"),
  ("Known circuits", "More than 1,000", "More than 1,000"),
  ("Predicted lap and sectors", "Yes", "Yes, in circuit mode"),
  ("Coach that names the corners", COACH, NL),
  ("Spoken lap times", "Yes", NL),
  ("CarPlay", "Yes, on iPhone", NL),
  ("Heart rate", "Yes", NL),
  ("Data over video", "Yes, 20 looks", "Yes"),
  ("Drag, rally and drift modes", "No drag mode; own start and finish anywhere", "Yes"),
  ("Reads and clears engine codes", "No", "Yes"),
  ("Feed, groups and events", PADDOCK, NL),
 ]) + """
<h2 id="tracky">Where Tracky does more</h2>
<ul>
<li><strong>Free means all of it.</strong> No limit on saved sessions and no logo to pay to remove.</li>
<li><strong>It tells you what to work on.</strong> The coach compares every pass through every corner and names where the time is.</li>
<li><strong>Eyes up.</strong> Spoken lap times, cues before a corner, and the gap on CarPlay on iPhone.</li>
</ul>

<h2 id="trackaddict">Where TrackAddict is the better choice</h2>
<ul>
<li>You drag race, rally or drift, and want a mode made for it.</li>
<li>You want to read and clear engine codes in the same app.</li>
<li>You edit your videos in RaceRender, which it exports to directly.</li>
</ul>
""",
 faqs=[
  ("Is TrackAddict free?", "It has a free edition. According to its maker, that edition stores three recordings, has no live telemetry and adds a logo to videos; the Pro edition removes those limits."),
  ("Is Tracky a TrackAddict alternative?", "Yes, for circuits and track days. Tracky is free without limits and adds a coach and CarPlay. For drag racing or reading engine codes, TrackAddict is the better choice."),
  ("Does TrackAddict have CarPlay?", "Its App Store page does not list CarPlay as of " + CHECKED + ". Tracky works with CarPlay on iPhone."),
 ],
 sources=[T_STORE] + TA,
),

# ------------------------------------------------------------------ Garmin
dict(
 slug="tracky-vs-garmin-catalyst", category="compare", publish="2026-12-30", nav="Tracky vs Garmin Catalyst",
 title="Tracky vs Garmin Catalyst 2: app or device?",
 h1="Tracky and the Garmin Catalyst 2 compared",
 desc="A free app on your phone or a dedicated device? Tracky and the Garmin Catalyst 2 compared on coaching, optimal lap, GPS, video, car data and cost.",
 lede="Both aim at the same thing: telling you where you can go faster, not just how fast you went. One is a device made for the job, with its own camera and GPS. The other is an app on the phone you already have.",
 keywords=["garmin catalyst", "garmin catalyst 2", "garmin catalyst alternative", "tracky vs garmin catalyst", "garmin catalyst app", "cheaper than garmin catalyst"],
 related=["lap-timer-apps-compared", "racebox-mini-tested", "how-to-choose-a-lap-timer-app", "how-to-get-faster-on-track"],
 disclosure=DISCLOSE,
 body="""
<h2 id="short">The short answer</h2>
<p>The <strong>Garmin Catalyst 2</strong> is one unit on the windscreen with a 25 Hz GPS, a camera and audio coaching built in: buy it, fit it, drive. <strong>Tracky</strong> does coaching, video and lap timing free on your phone, also records what the car and your heart are doing, and reaches 25 Hz when you add a receiver such as a RaceBox.</p>

<h2 id="table">Side by side</h2>
""" + table(["Tracky", "Garmin Catalyst 2"], [
  ("What it is", "An app for iPhone and Android", "A device with its own screen, plus an app"),
  ("Cost", "Free, everything included", "You buy the device; an optional Vault plan stores videos"),
  ("GPS", "About 1 Hz from the phone; up to 25 Hz with a receiver", "25 Hz, built in"),
  ("Camera", "Your phone, or a GoPro that Tracky starts", "Built in, 1440p"),
  ("Coaching while driving", "Yes, spoken before the corner", "Yes, audio cues"),
  ("After the session", "The three places with the most time, and what the quickest pass did differently", "Its top three opportunities"),
  ("Best lap you could do", "Ideal and achievable lap", "True Optimal Lap, with a video of it"),
  ("Engine data from the car", "Yes, with an OBD reader", NL),
  ("Heart rate", "Yes", NL),
  ("CarPlay", "Yes, on iPhone", NL),
  ("Leaderboards", "Yes", "Yes"),
  ("Drag times", "No", "Yes"),
  ("Feed, groups and events", PADDOCK, "Comparisons with friends"),
 ]) + """
<h2 id="tracky">Where Tracky does more</h2>
<ul>
<li><strong>It costs nothing to find out</strong> whether data helps you. Use the phone alone first, and add a receiver if you want finer detail.</li>
<li><strong>It records the car.</strong> Revs, throttle and speed from an OBD reader sit on the same graphs as the lap.</li>
<li><strong>It goes with your phone.</strong> Your sessions, videos and the Paddock are in one place.</li>
</ul>

<h2 id="garmin">Where the Catalyst 2 is the better choice</h2>
<ul>
<li>You want one device with everything built in and nothing to pair.</li>
<li>You would rather not put your phone in the car, or it overheats there.</li>
<li>You want to watch a video of your optimal lap, put together from your best lines. Tracky shows its achievable lap as a time, not as one video.</li>
<li>You also want drag strip times.</li>
</ul>
""",
 faqs=[
  ("Is there a free alternative to the Garmin Catalyst?", "Tracky is a free app with corner-by-corner coaching, spoken cues, an achievable lap and video with your data. It uses your phone, and for 25 positions a second you add a GPS receiver; the Catalyst 2 has both GPS and camera built in."),
  ("Does the Garmin Catalyst 2 read engine data?", "Garmin's announcement does not list engine data from the car. Tracky records it with an OBD reader."),
  ("Is a phone as accurate as a Garmin Catalyst?", "Not on its own: a phone gives about one position a second and the Catalyst 2 has 25 Hz GPS. With a 25 Hz receiver connected, Tracky gets 25 positions a second too. We have not tested the two side by side."),
 ],
 sources=[T_STORE] + GC,
),
]
