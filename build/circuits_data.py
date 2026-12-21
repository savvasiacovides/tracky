"""Circuit guides for trackyapp.eu/circuits/ (Growth, 21 December 2026; owner 20 Dec: circuit pages "ok to all").

Each fact comes from the circuit's own website (layouts, lengths, what the circuit publishes about track days
and noise), with the pages listed under Sources; where a circuit publishes nothing on a subject, the page says so
and points to the booking page instead of guessing. Positions and the circuit list come from Tracky's own catalogue
(Wikidata, CC0). No leaderboards, no photos, no other apps, no prices. Nearby circuits: Tracky's curated circuit
list, straight-line distance from the catalogue positions. Pages go live on their publish date (Cyprus time), about
three a week from 22 December 2026, like the guides.
"""

UPDATED = "2026-12-22"

COUNTRIES = [("Cyprus", "cy"), ("United Kingdom", "uk"), ("United States", "us"), ("Australia", "au")]

CIRCUITS = [
dict(
 slug="achna-speedway", name="Achna Speedway", short="Achna Speedway", country="Cyprus",
 place="Achna, Famagusta District, near Ayia Napa, Protaras, Paralimni and Larnaca",
 publish="2026-12-22", lat=35.0291, lon=33.8021, official="https://achnaspeedway.com/",
 desc="Achna Speedway in Cyprus: the 2.2 km full track, public track days, the 100 dB noise limit, what to bring and how to time your laps with Tracky.",
 lede="A circuit for cars, bikes and karts in the east of Cyprus, near Ayia Napa and Larnaca. It is also where we test Tracky.",
 layouts=[("Full Track (cars and bikes)", "2.2 km", "11", ""), ("Karting, main layout", "1.2 km", "9", "Other karting layouts can be set up.")],
 layouts_note="The circuit also has a large asphalt area for drifting and driver tuition, and a 0.5 km oval where young drivers learn kart control.",
 ours="<p>On our own test session (8 November 2026, 21 laps, 25 Hz GPS) Tracky measured 1.92 km for each lap of the layout we drove. The circuit publishes 2.2 km for its full track.</p>"
      "<p>The circuit's own map names two of its corners Degner 1 and Degner 2, after the corners at Suzuka. Tracky uses the circuit's names, so \"Degner 1\" in an Achna session is not a mistake.</p>",
 trackdays="<p>Public sessions run most weekends and public holidays, with no booking needed. They are for adults (18+) and include a safety briefing. On weekdays the circuit can be hired privately by clubs, car and bike groups and companies.</p>"
           "<p>The circuit's regulations ask for:</p><ul>"
           "<li>a full-face or open helmet made for motorsport (cycling and skate helmets are not accepted);</li>"
           "<li>a road car with working seat belts, headlights, brake lights and wipers, and tyres in good condition;</li>"
           "<li>a roll cage in a convertible; a 2 kg fire extinguisher is recommended in road cars;</li>"
           "<li>race, time-attack and drift cars: a HANS device, race suit, gloves and boots, a bucket seat with a 6-point harness and a roll cage.</li></ul>"
           "<p>Overtaking is allowed under green flags only, never under yellow; under a blue flag, let the faster car past.</p>",
 noise="<p>The circuit's regulations set an exhaust noise limit of up to 100 dB for road and race cars.</p>",
 nearby=[("Daytona Raceway", 39, None)],
 faqs=[("How long is Achna Speedway?", "The circuit publishes 2.2 km and 11 turns for its full track (cars and bikes), and 1.2 km and 9 turns for the main karting layout."),
       ("What is the noise limit at Achna Speedway?", "The circuit's regulations give an exhaust noise limit of up to 100 dB for road and race cars."),
       ("Can I time my laps at Achna with my phone?", "Yes. Tracky knows Achna Speedway, finds the start line by itself and times every lap and sector with the phone's own GPS. A Bluetooth GPS receiver makes the timing more precise.")],
 sources=[("Achna Speedway: home page (layouts, lengths, location)", "https://achnaspeedway.com/"),
          ("Achna Speedway: track days", "https://achnaspeedway.com/track-days"),
          ("Achna Speedway: track regulations (equipment, noise, flags)", "https://achnaspeedway.com/race-track-regulations")],
 keywords=["achna speedway", "achna speedway track day", "cyprus track day", "achna circuit length"],
),
dict(
 slug="brands-hatch", name="Brands Hatch", short="Brands Hatch", country="United Kingdom",
 place="Fawkham, Kent, south-east of London",
 publish="2026-12-24", lat=51.3567, lon=0.2625, official="https://www.brandshatch.co.uk/",
 desc="Brands Hatch track days: the Indy and Grand Prix layouts and their lengths, how car track days work there, and how to time your laps with Tracky.",
 lede="Two layouts in a Kent valley: the short, fast Indy circuit and the Grand Prix loop through the woods. Track days run on both.",
 layouts=[("Grand Prix circuit", "2.433 miles / 3.916 km", "11 (3 left, 8 right)", ""), ("Indy circuit", "1.208 miles / 1.944 km", "7 (2 left, 5 right)", "")],
 layouts_note="",
 trackdays="<p>Brands Hatch works with a range of track day operators, and car track days run nearly every week of the season on both the Indy and the Grand Prix layouts, with summer evening sessions as well. The circuit's car track day calendar lists the dates; MSV Trackdays is the circuit group's own operator.</p>",
 noise="<p>The circuit's layout and track day pages don't give one noise limit. Check the noise rules on the booking page for your day before you go.</p>",
 nearby=[("Lydden Hill Race Circuit", 68, None), ("Goodwood Circuit", 90, None), ("Silverstone Circuit", 119, "silverstone")],
 faqs=[("How long is Brands Hatch?", "The Grand Prix circuit is 2.433 miles (3.916 km) and the Indy circuit 1.208 miles (1.944 km), as the circuit publishes."),
       ("Do track days at Brands Hatch use the Indy or the GP circuit?", "Both. The circuit says car and bike track days run on the Indy and the Grand Prix layouts; the booking page says which one your day uses."),
       ("Can I time my laps at Brands Hatch with my phone?", "Yes. Tracky knows Brands Hatch, finds the start line by itself and times every lap and sector with the phone's own GPS. A Bluetooth GPS receiver makes the timing more precise.")],
 sources=[("Brands Hatch: circuit layouts", "https://www.brandshatch.co.uk/about/circuit-map"),
          ("Brands Hatch: track days information", "https://www.brandshatch.co.uk/trackdays/info"),
          ("Brands Hatch: car track day calendar", "https://www.brandshatch.co.uk/calendar/trackdays/car")],
 keywords=["brands hatch track day", "brands hatch indy", "brands hatch gp circuit length", "brands hatch lap times"],
),
dict(
 slug="laguna-seca", name="WeatherTech Raceway Laguna Seca", short="Laguna Seca", country="United States",
 place="Monterey County, California",
 publish="2026-12-27", lat=36.5847, lon=-121.7528, official="https://www.weathertechraceway.com/",
 desc="Laguna Seca track days: the 2.238-mile course and the Corkscrew, how HPDE days work there, sound limits by day, and how to time your laps with Tracky.",
 lede="A 2.238-mile course in Monterey County, best known for the Corkscrew. Track days are run by clubs and organisers who rent the raceway.",
 layouts=[("Full course", "2.238 miles", "", "The original course was 1.9 miles.")],
 layouts_note="The raceway describes the Corkscrew as a 59-foot drop from the entrance of Turn 8 to the exit of Turn 8A in only 450 feet of track, and the elevation falls 109 feet from Turn 8 to Turn 9.",
 trackdays="<p>Driving days at Laguna Seca are run by HPDE clubs and track day organisers who rent the raceway; you book through them, not through the raceway.</p>",
 noise="<p>The raceway's own pages don't publish one sound limit. Organisers state the limit for each day on their event pages, and it changes from day to day: 2025 listings ranged from 90 dB to 105 dB. Read the limit for your day before you book.</p>",
 nearby=[("Sonoma Raceway", 186, None), ("Thunderhill Raceway Park", 333, None), ("Willow Springs International Motorsports Park", 368, None)],
 faqs=[("How long is Laguna Seca?", "The raceway gives its current length as 2.238 miles. The original course was 1.9 miles."),
       ("What is the sound limit at Laguna Seca?", "It depends on the day. The raceway doesn't publish one limit; each organiser's event page states it, and 2025 events ranged from 90 dB to 105 dB."),
       ("Can I time my laps at Laguna Seca with my phone?", "Yes. Tracky knows Laguna Seca, finds the start line by itself and times every lap and sector with the phone's own GPS. A Bluetooth GPS receiver makes the timing more precise.")],
 sources=[("WeatherTech Raceway Laguna Seca: raceway information (length, the Corkscrew)", "https://weathertechraceway.com/pages/track-information"),
          ("Example organiser listing: Laguna Seca, 90 dB day (MotorsportReg)", "https://www.motorsportreg.com/events/laguna-seca-90db-weathertech-raceway-hooked-on-driving-northern-california-292908"),
          ("Example organiser listing: Laguna Seca, 105 dB day (MotorsportReg)", "https://www.motorsportreg.com/events/1-trackmasters-at-laguna-seca-raceway-weathertech-racing-335281")],
 keywords=["laguna seca track day", "laguna seca hpde", "laguna seca sound limit", "laguna seca length"],
),
dict(
 slug="silverstone", name="Silverstone Circuit", short="Silverstone", country="United Kingdom",
 place="Northamptonshire, England",
 publish="2026-12-29", lat=52.075, lon=-1.0167, official="https://www.silverstone.co.uk/",
 desc="Silverstone track days: the Grand Prix, National and International layouts, the 102 dB drive-by limit, how the day runs and how to time laps with Tracky.",
 lede="Silverstone runs its own car track days on three layouts, from the full Grand Prix circuit to the short National.",
 layouts=[("Grand Prix circuit", "3.660 miles / 5.890 km", "", ""), ("International circuit", "1.85 miles / 2.97 km", "", ""), ("National circuit", "1.640 miles / 2.639 km", "", "")],
 layouts_note="",
 trackdays="<p>Silverstone runs two formats, open pit lane and premium track days. On the day, gates open at 07:00 for the licence check, the safety briefing follows, the circuit goes live at 09:00 and there is a one-hour lunch break between 13:00 and 14:00.</p>"
           "<ul><li>Drivers must be at least 17 and bring a full, valid UK manual driving licence.</li>"
           "<li>Radicals and sports prototypes are not allowed.</li>"
           "<li>Each booking can add one more driver and two passengers.</li></ul>",
 noise="<p>Silverstone's car track days run with a 102 dB(A) drive-by noise limit.</p>",
 nearby=[("Donington Park", 87, "donington-park"), ("Thruxton Circuit", 104, None), ("Castle Combe Circuit", 105, None), ("Brands Hatch", 119, "brands-hatch")],
 faqs=[("How long is Silverstone?", "The circuit gives 3.660 miles (5.890 km) for the Grand Prix layout, 1.85 miles (2.97 km) for the International and 1.640 miles (2.639 km) for the National."),
       ("What is the noise limit for Silverstone track days?", "102 dB(A) drive-by, as Silverstone states on its car track day page."),
       ("Can I time my laps at Silverstone with my phone?", "Yes. Tracky knows Silverstone, finds the start line by itself and times every lap and sector with the phone's own GPS. A Bluetooth GPS receiver makes the timing more precise.")],
 sources=[("Silverstone: car track days (layouts, noise limit, the day, requirements)", "https://www.silverstone.co.uk/track-and-testing/car-track-days")],
 keywords=["silverstone track day", "silverstone national circuit", "silverstone noise limit", "silverstone circuit length"],
),
dict(
 slug="phillip-island", name="Phillip Island Grand Prix Circuit", short="Phillip Island", country="Australia",
 place="Phillip Island, Victoria",
 publish="2026-12-31", lat=-38.5031, lon=145.236, official="https://www.phillipislandcircuit.com.au/",
 desc="Phillip Island Circuit drive days: the 4.445 km circuit, who runs track days there, its published noise classes, and how to time your laps with Tracky.",
 lede="A 4.445 km circuit on Phillip Island in Victoria, open to the public through drive days and ride days run by several operators.",
 layouts=[("Grand Prix circuit", "4.445 km", "", "")],
 layouts_note="",
 trackdays="<p>The circuit lists the operators who run days for the public. For cars:</p><ul>"
           "<li><strong>On Track Events</strong>: road car track days, race car test days and dealer drive days;</li>"
           "<li><strong>Drive Events</strong>: track days for almost any car;</li>"
           "<li><strong>Evolve Driving</strong> and the <strong>Audi Driving Experience</strong>: performance driving courses.</li></ul>"
           "<p>For bikes, Phillip Island Ride Days (with a free first-timers programme) and the California Superbike School. Car clubs also run sprints. Each operator sets its own requirements, so check theirs when you book.</p>",
 noise="<p>The circuit publishes a noise and weather report with a class for every day. Drive days and ride days are Class B, with a predicted trackside maximum of 95 dB(A); the report also lists the level actually measured on each day.</p>",
 nearby=[("Sandown Raceway", 62, None), ("Winton Motor Raceway", 233, None)],
 faqs=[("How long is Phillip Island?", "The circuit gives 4.445 km for its Grand Prix circuit."),
       ("How loud can my car be at a Phillip Island drive day?", "Drive days are in the circuit's Class B, with a predicted trackside maximum of 95 dB(A). The operator running your day sets its own checks, so read theirs too."),
       ("Can I time my laps at Phillip Island with my phone?", "Yes. Tracky knows Phillip Island, finds the start line by itself and times every lap and sector with the phone's own GPS. A Bluetooth GPS receiver makes the timing more precise.")],
 sources=[("Phillip Island Circuit: about", "https://www.phillipislandcircuit.com.au/circuit-info/about/"),
          ("Phillip Island Circuit: get on track (operators)", "https://www.phillipislandcircuit.com.au/get-on-track/"),
          ("Phillip Island Circuit: noise and weather reports (noise classes)", "https://www.phillipislandcircuit.com.au/circuit-info/noise-weather-reports/")],
 keywords=["phillip island track day", "phillip island drive day", "phillip island circuit length", "phillip island noise"],
),
dict(
 slug="road-america", name="Road America", short="Road America", country="United States",
 place="Elkhart Lake, Wisconsin",
 publish="2027-01-03", lat=43.7975, lon=-87.9939, official="https://www.roadamerica.com/",
 desc="Road America track days: the 4.048-mile track, run groups from Novice to Advanced, what to bring, quiet hours, and how to time your laps with Tracky.",
 lede="A 4.048-mile road course at Elkhart Lake, Wisconsin. Road America runs its own track days, with three run groups from Novice to Advanced.",
 layouts=[("Road course", "4.048 miles", "", "Track days run the Bend in corner 11, not the Kink.")],
 layouts_note="",
 trackdays="<p>Road America's own track days run from 7:30am to 5:00pm on the dates it lists. They are non-competitive and not timed by the organiser, with flag and passing rules for everyone. Run groups:</p><ul>"
           "<li><strong>Novice</strong>: 0 to 5 track events; lead-follow behind instructors, with classroom time.</li>"
           "<li><strong>Intermediate</strong>: 6 to 10 track days, signed off to drive solo.</li>"
           "<li><strong>Advanced</strong>: approved for the advanced group at Road America or an equivalent road course.</li></ul>"
           "<p>Requirements include a valid driver's licence, a street car or a track-prepared car (no trucks, vans or SUVs), no passengers, rollover protection in convertibles, and for 2027 a Snell M2020 or SA2020 helmet at least.</p>",
 noise="<p>Road America's general rules don't give a dB limit for track days. They do set quiet hours: no vehicle movement from 10:00pm until sunrise.</p>",
 nearby=[("Blackhawk Farms Raceway", 171, None), ("Autobahn Country Club", 261, None)],
 faqs=[("How long is Road America?", "Road America gives 4.048 miles for its track."),
       ("Can beginners do a Road America track day?", "Yes. The Novice group is for drivers with 0 to 5 track events and runs lead-follow behind instructors, with classroom time."),
       ("Can I time my laps at Road America with my phone?", "Yes. Tracky knows Road America, finds the start line by itself and times every lap and sector with the phone's own GPS. A Bluetooth GPS receiver makes the timing more precise.")],
 sources=[("Road America: about (track length)", "https://www.roadamerica.com/about"),
          ("Road America: track days (run groups, requirements)", "https://www.roadamerica.com/track-days"),
          ("Road America: general rules (quiet hours)", "https://www.roadamerica.com/general-rules")],
 keywords=["road america track day", "road america hpde", "road america length", "road america novice"],
),
dict(
 slug="donington-park", name="Donington Park", short="Donington Park", country="United Kingdom",
 place="Castle Donington, Leicestershire, England",
 publish="2027-01-05", lat=52.8292, lon=-1.375, official="https://www.donington-park.co.uk/",
 desc="Donington Park track days: the GP and National layouts with their lengths and corners, how track days work there, and how to time your laps with Tracky.",
 lede="A Midlands circuit with two layouts, the GP circuit and the shorter National circuit, and car and bike track days on both.",
 layouts=[("GP circuit", "2.49 miles / 4.02 km", "12 (5 left, 7 right)", ""), ("National circuit", "1.98 miles / 3.186 km", "10 (4 left, 6 right)", "")],
 layouts_note="",
 trackdays="<p>Donington Park works with a range of track day operators, and car and bike track days run on both the National and the GP layouts. The circuit's car track day calendar lists the dates; MSV Trackdays is the circuit group's own operator.</p>",
 noise="<p>The circuit's layout and track day pages don't give one noise limit. Check the noise rules on the booking page for your day before you go.</p>",
 nearby=[("Silverstone Circuit", 87, "silverstone"), ("Oulton Park", 92, None), ("Cadwell Park", 103, None)],
 faqs=[("How long is Donington Park?", "The circuit gives 2.49 miles (4.02 km) for the GP circuit and 1.98 miles (3.186 km) for the National circuit."),
       ("Which layout do Donington track days use?", "Both run track days: the circuit says car and bike days use the National and the GP layouts. Your booking page says which."),
       ("Can I time my laps at Donington Park with my phone?", "Yes. Tracky knows Donington Park, finds the start line by itself and times every lap and sector with the phone's own GPS. A Bluetooth GPS receiver makes the timing more precise.")],
 sources=[("Donington Park: circuit layouts", "https://www.donington-park.co.uk/about/circuit-layouts"),
          ("Donington Park: track days information", "https://www.donington-park.co.uk/trackdays/info")],
 keywords=["donington park track day", "donington national circuit", "donington gp circuit length", "donington lap times"],
),
dict(
 slug="sydney-motorsport-park", name="Sydney Motorsport Park", short="Sydney Motorsport Park", country="Australia",
 place="Eastern Creek, western Sydney, New South Wales",
 publish="2027-01-07", lat=-33.8042, lon=150.8706, official="https://www.sydneymotorsportpark.com.au/",
 desc="Sydney Motorsport Park track days: the Gardner GP, Brabham, Druitt and Amaroo layouts, what you need on the day, and how to time laps with Tracky.",
 lede="Four circuit layouts at Eastern Creek, from the 4.5 km Brabham circuit to the 1.8 km Amaroo, with regular track days, track nights and open pit lane days.",
 layouts=[("Brabham Circuit", "4.5 km", "", "The Gardner GP circuit plus about 830 m."), ("Gardner GP Circuit", "3.93 km", "", ""), ("Druitt (North) Circuit", "2.8 km", "", ""), ("Amaroo (South) Circuit", "1.8 km", "", "")],
 layouts_note="All layouts run anticlockwise.",
 trackdays="<p>The park (run by the ARDC) holds track days with Driving Solutions as the experience provider, plus track nights, open pit lane track days and ride days. Race cars and advanced road cars run in the morning (8:30am to 12:30pm); beginner and intermediate road cars in the afternoon (12:30pm to 4:30pm).</p>"
           "<ul><li>At least a P1 (red P-plate) licence, shown at registration.</li>"
           "<li>A helmet to Australian standard AS1698; long sleeves and long trousers, and closed flat shoes.</li>"
           "<li>A roadworthy car with the right oil and water levels, a full tank and the maker's tyre pressures.</li>"
           "<li>No passengers; one driver per car.</li></ul>",
 noise="<p>The park's track day page doesn't give a noise limit. Ask when you book, or check the conditions of entry for your day.</p>",
 nearby=[("Mount Panorama Circuit", 128, None)],
 faqs=[("How long is Sydney Motorsport Park?", "It depends on the layout: the park gives 4.5 km for the Brabham circuit, 3.93 km for the Gardner GP circuit, 2.8 km for Druitt (North) and 1.8 km for Amaroo (South)."),
       ("What licence do I need for an SMSP track day?", "At least a P1 (red P-plate) licence, which you show at registration."),
       ("Can I time my laps at Sydney Motorsport Park with my phone?", "Yes. Tracky knows Sydney Motorsport Park, finds the start line by itself and times every lap and sector with the phone's own GPS. On a layout it doesn't know, draw your own start and finish.")],
 sources=[("Sydney Motorsport Park: circuits (layouts and lengths)", "https://www.sydneymotorsportpark.com.au/pages/circuits"),
          ("Sydney Motorsport Park: track days (requirements, sessions)", "https://www.sydneymotorsportpark.com.au/products/smsp-track-days")],
 keywords=["sydney motorsport park track day", "eastern creek track day", "smsp gardner gp length", "smsp brabham circuit"],
),
dict(
 slug="watkins-glen", name="Watkins Glen International", short="Watkins Glen", country="United States",
 place="about three miles south of the village of Watkins Glen, New York",
 publish="2027-01-10", lat=42.3369, lon=-76.9272, official="https://www.theglen.com/",
 desc="Watkins Glen track days: the 3.4-mile Grand Prix course and the 2.45-mile course, the clubs that rent The Glen, and how to time your laps with Tracky.",
 lede="The Glen, about three miles south of the village of Watkins Glen, has two courses: the 3.4-mile Grand Prix course and the 2.45-mile short course.",
 layouts=[("Grand Prix course", "3.4 miles", "11", ""), ("Short course", "2.45 miles / 3.94 km", "7", "")],
 layouts_note="The Glen gives 6 to 10 degrees of banking in its turns.",
 trackdays="<p>Individual drivers get on track at The Glen through the clubs and organisers that rent it. The track's rental page lists about 30 of them, including HPDE clubs, regional car clubs, SCCA regions, NASA Northeast and track day companies. Book through one of them; each sets its own run groups and requirements.</p>",
 noise="<p>The Glen's track rental page doesn't give a sound limit. The club running your day states its own rules, so check them when you book.</p>",
 nearby=[("Shannonville Motorsport Park", 211, None), ("Canadian Tire Motorsport Park", 238, None), ("Lime Rock Park", 296, None)],
 faqs=[("How long is Watkins Glen?", "The Glen gives 3.4 miles and 11 turns for the Grand Prix course, and 2.45 miles (3.94 km) and 7 turns for the short course."),
       ("How do I drive at Watkins Glen?", "Through one of the clubs or organisers that rent the track; The Glen's track rental page lists them."),
       ("Can I time my laps at Watkins Glen with my phone?", "Yes. Tracky knows Watkins Glen, finds the start line by itself and times every lap and sector with the phone's own GPS. A Bluetooth GPS receiver makes the timing more precise.")],
 sources=[("Watkins Glen International: FAQ (Grand Prix course facts)", "https://www.theglen.com/faq/"),
          ("Watkins Glen International: FAQ (2.45-mile course)", "https://www.theglen.com/faq-b/"),
          ("Watkins Glen International: track rentals (clubs and organisers)", "https://www.theglen.com/track-rental/")],
 keywords=["watkins glen track day", "watkins glen hpde", "watkins glen length", "the glen lapping day"],
),
dict(
 slug="the-bend", name="The Bend Motorsport Park", short="The Bend", country="Australia",
 place="Tailem Bend, South Australia",
 publish="2027-01-12", lat=-35.3083, lon=139.5167, official="https://www.thebend.com.au/",
 desc="The Bend Motorsport Park track days: the GT, International, East and West circuits, casual sessions and open track days, and lap timing with Tracky.",
 lede="Eight layouts at Tailem Bend in South Australia, from the 3.41 km West circuit to the 7.77 km GT circuit, with casual sessions and open track days.",
 layouts=[("GT Circuit", "7.77 km", "", ""), ("International Circuit", "4.95 km", "18", ""), ("East Circuit", "3.93 km", "22", "Has its own pit building and can run on its own."), ("West Circuit", "3.41 km", "12", "")],
 layouts_note="The Bend has 8 configurations in all; these are the four it describes in detail.",
 trackdays="<p>The Bend runs its own days for road cars:</p><ul>"
           "<li><strong>Casual sessions</strong> on the West circuit: three hours, capped at 60 cars with about 20 on track at once; you need a road driver's licence. Made for beginners.</li>"
           "<li><strong>Open track days</strong>: seven hours on the International circuit in five 20-minute sessions, or on the GT circuit in four 25-minute sessions.</li>"
           "<li>Performance test days and memberships for experienced drivers and race teams.</li></ul>",
 noise="<p>The Bend's track pages we used don't state a noise limit. Ask when you book.</p>",
 nearby=[("Mallala Motor Sport Park", 136, None), ("Phillip Island Grand Prix Circuit", 620, "phillip-island")],
 faqs=[("How long is The Bend?", "It depends on the layout: 7.77 km for the GT circuit, 4.95 km for the International, 3.93 km for the East and 3.41 km for the West, as The Bend publishes."),
       ("Can beginners drive at The Bend?", "Yes. The casual sessions on the West circuit are made for beginners: three hours, about 20 cars on track at a time, with a road licence."),
       ("Can I time my laps at The Bend with my phone?", "Yes. Tracky knows The Bend, finds the start line by itself and times every lap and sector with the phone's own GPS. On a layout it doesn't know, draw your own start and finish.")],
 sources=[("The Bend: motor racing circuit (configurations and lengths)", "https://www.thebend.com.au/motor-racing-circuit"),
          ("The Bend: get on track (casual sessions, open track days)", "https://thebend.com.au/get-on-track"),
          ("The Bend: circuit hire guide (turns per circuit, PDF)", "https://thebend.com.au/_files/ugd/d9effc_bee760ebc8f248eb97c08ac01cf0012c.pdf")],
 keywords=["the bend track day", "the bend motorsport park", "the bend gt circuit", "tailem bend track day"],
),
]
