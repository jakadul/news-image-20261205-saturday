"""Every story on the page, with the outlets that dated it to Saturday 5 December 2026.

Badges: CONFIRMED = two or more independent outlets; OFFICIAL = a government, army, league or institution's own
statement; REPORTED = one outlet so far; CLAIM = one side's unverified claim.
Each story also carries its continent and field, so the masthead counts are computed, not typed.
"""

DATE = "Saturday 5 December 2026"

# (value, label) for the numbers strip: counts stated by officials or two outlets, nothing estimated
NUMBERS = [
    ("12", "killed by Russian strikes in Ukraine"),
    ("8", "hostages killed at a Pakistan mine"),
    ("35", "civilians killed by drones in Sudan"),
    ("570", "meningitis cases in Gaza since Oct"),
    ("1961", "last US military execution"),
]

# The day in UTC (local times converted)
TIMELINE = [
    ("03:59", "Tianwen-2 lands on asteroid"),
    ("08:00", "Gambia polls open"),
    ("12:30", "Chelsea 3-0 Liverpool"),
        ("17:00", "Gambia polls close"),
    ("19:17", "Hasan executed"),
]

LEADS = [
    dict(id=1, scene="ukraine", kicker="Ukraine · War", tag="12 KILLED", cont="Europe", field="war",
         head="Russian strikes kill at least 12 across Ukraine",
         body="Missiles hit Kyiv; the Kaniv dam on the Dnipro is shut to traffic.",
         why="Kyiv lacks Patriot missiles.",
         src="Reuters · Al Jazeera", badge="CONFIRMED", lon=31.5, lat=49.8),
    dict(id=2, scene="rekodiq", kicker="Pakistan · Attack", tag="8 HOSTAGES DEAD", cont="Asia", field="terror",
         head="Pakistan mine siege ends: 8 hostages dead",
         body="Army kills all 7 gunmen at Reko Diq; 3 foreigners among the dead.",
         why="A big foreign mine is shut.",
         src="BBC · Reuters", badge="CONFIRMED", lon=62.2, lat=29.1),
    dict(id=3, scene="forthood", kicker="United States · Justice", tag="FIRST SINCE 1961", cont="N. America",
         field="justice",
         head="Firing squad executes Fort Hood gunman",
         body="Nidal Hasan killed 13 people at the Texas base in 2009.",
         why="Army's first since 1961.",
         src="Military Times · CBS", badge="CONFIRMED", lon=-97.8, lat=31.1),
]

# Twelve drawn panels, two rows of six
PANELS = [
    dict(id=4, scene="gaza", kicker="Gaza · Aid", tag="CAMPS FLOODED", cont="Asia", field="health",
         head="Storms flood Gaza tents",
         body="WHO: 570 meningitis cases since October.",
         src="Al Jazeera · WHO", badge="REPORTED", lon=34.4, lat=31.4),
    dict(id=5, scene="sudan", kicker="Sudan · War", tag="35 KILLED", cont="Africa", field="war",
         head="Drones kill 35 civilians",
         body="Wedding guests among the dead.",
         src="Radio Tamazuj · Darfur24", badge="CONFIRMED", lon=28.4, lat=12.7),
    dict(id=6, scene="riyadh", kicker="Saudi · Yemen", tag="INTERCEPTED", cont="Asia", field="war",
         head="Riyadh missile shot down",
         body="Saudi-led coalition says it was Houthi.",
         src="Coalition · CNBC", badge="OFFICIAL", lon=46.7, lat=24.7),
    dict(id=7, scene="tanker", kicker="Iran · Gulf", tag="IRAN'S CLAIM", cont="Asia", field="security",
         head="Iran claims 5 tankers hit",
         body="Unverified: no ship or crew named.",
         src="AP · Times of Israel", badge="CLAIM", lon=56.3, lat=26.6),
    dict(id=8, scene="gambia", kicker="The Gambia · Vote", tag="MARBLE VOTE", cont="Africa", field="politics",
         head="Gambia votes with marbles",
         body="Barrow seeks a third term.",
         src="AP · France 24", badge="CONFIRMED", lon=-16.6, lat=13.4),
    dict(id=9, scene="convoy", kicker="Venezuela · Politics", tag="CONVOY HIT", cont="S. America", field="politics",
         head="Machado convoy stoned",
         body="The opposition leader was unhurt.",
         src="Reuters · Jerusalem Post", badge="CONFIRMED", lon=-69.7, lat=9.0),
    dict(id=10, scene="asteroid", kicker="China · Space", tag="FIRST SAMPLES", cont="Space", field="space",
         head="Tianwen-2 takes samples",
         body="Touched down on Kamo'oalewa.",
         src="CNSA · SpaceNews", badge="OFFICIAL", lon=116.4, lat=39.9),
    dict(id=11, scene="uganda", kicker="Uganda · Roads", tag="10 KILLED", cont="Africa", field="disaster",
         head="Bus-taxi crash kills 10",
         body="Six more badly hurt in Kassanda.",
         src="Xinhua · Daily Monitor", badge="CONFIRMED", lon=31.8, lat=0.6),
    dict(id=12, scene="cipher", kicker="Tech · Security", tag="CRYPTO FLAWS", cont="N. America", field="tech",
         head="AI finds web crypto flaws",
         body="Anthropic, OpenAI: no immediate threat.",
         src="AP · joint statement", badge="OFFICIAL", lon=-122.4, lat=37.8),
    dict(id=13, scene="football", kicker="England · Football", tag="CHE 3-0 LIV", cont="Europe", field="sport",
         head="Chelsea beat Liverpool 3-0",
         body="Liverpool had a man sent off.",
         src="ESPN · Kickoff", badge="CONFIRMED", lon=-0.19, lat=51.48),
    dict(id=14, scene="f1", kicker="Abu Dhabi · F1", tag="POLE", cont="Asia", field="sport",
         head="Hadjar takes first F1 pole",
         body="Red Bull driver starts first on Sunday.",
         src="Formula1.com · Road & Track", badge="CONFIRMED", lon=54.6, lat=24.5),
    dict(id=15, scene="pope", kicker="Vatican · Faith", tag="8,000 GUESTS", cont="Europe", field="culture",
         head="Pope's concert for the poor",
         body="3,000 people in need among the guests.",
         src="Catholic World Report", badge="REPORTED", lon=12.45, lat=41.9),
]

# Briefs: (number, place, text, source, continent, field)
BRIEFS = [
    (16, "Ukraine", "Zaporizhzhia strike kills 4", "Reuters", "Europe", "war"),
    (17, "Saudi", "Missile hits Farasan pier", "Coalition", "Asia", "war"),
    (18, "Hormuz", "Tanker hit, 3 hurt", "Times of Israel", "Asia", "security"),
    (19, "Iran", "Says US jet downed own F-16", "Reuters", "Asia", "security"),
    (20, "Russia", "Claims 92 drones downed", "MoD", "Europe", "war"),
    (21, "Lebanon", "Hezbollah vows protests", "Reuters", "Asia", "politics"),
    (22, "Qatar", "Guterres: Gaza 'punishment'", "AP", "Asia", "politics"),
    (23, "Israel", "Ties Gaza exit to disarming", "AP", "Asia", "politics"),
    (24, "Belgium", "De Wever calls talks", "Reuters", "Europe", "politics"),
    (25, "Pakistan", "Barrick halts Reko Diq", "Barrick", "Asia", "business"),
    (26, "India", "SpiceJet grounds flights", "PTI", "Asia", "business"),
    (27, "Crypto", "Bitcoin at 2024 low", "FX Leaders", "N. America", "business"),
    (28, "US", "Court denies Hasan's last stay", "ABC", "N. America", "justice"),
    (29, "US", "Mangione: 'certainly not a hero'", "NPR", "N. America", "justice"),
    (30, "US", "Thousands march for slain chef", "AP", "N. America", "politics"),
    (31, "Myanmar", "Monks rally against ICJ", "AP", "Asia", "politics"),
    (32, "Nauru", "HIV tests for Fiji travellers", "ABC", "Oceania", "health"),
    (33, "Afghanistan", "Kunar landslide kills 3", "Xinhua", "Asia", "disaster"),
    (34, "Fr. Guiana", "Human-zoo dead buried", "AP", "S. America", "culture"),
]

DATE_CHECK = [
    "Fujian tunnel fire (late 4 Dec)",
    "the F-16 crash itself (4 Dec)",
    "Nigeria's Plateau attacks (3-4 Dec)",
    "Sydney heat (4 Dec)",
]


def coverage():
    """(stories, continents on Earth, fields) counted from the data above."""
    conts = {s["cont"] for s in LEADS + PANELS} | {b[4] for b in BRIEFS}
    fields = {s["field"] for s in LEADS + PANELS} | {b[5] for b in BRIEFS}
    return len(LEADS) + len(PANELS) + len(BRIEFS), len(conts - {"Space"}), "Space" in conts, len(fields)
