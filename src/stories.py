"""Every story on the page, with the outlets that dated it to Saturday 5 December 2026.

Badges: CONFIRMED = two or more independent outlets; OFFICIAL = a government, army or league statement;
REPORTED = one outlet so far; CLAIM = one side's unverified claim.
"""

DATE = "Saturday 5 December 2026"

# (number, label, value) for the numbers strip
NUMBERS = [
    ("12", "killed by Russian strikes in Ukraine"),
    ("8", "hostages killed at Reko Diq mine"),
    ("570", "meningitis cases in Gaza since Oct"),
    ("1961", "last US military execution"),
    ("600k+", "Russian dead, MI6 estimate"),
]

# The day in UTC (local times converted)
TIMELINE = [
    ("03:59", "Tianwen-2 touches asteroid"),
    ("08:00", "Gambia polls open"),
    ("12:30", "Chelsea 3-0 Liverpool"),
    ("14:00", "Hadjar on F1 pole"),
    ("19:17", "Hasan executed"),
]

# Lead panels: id, scene, kicker, headline, body, why, sources, badge, flag, lon, lat
LEADS = [
    dict(id=1, scene="ukraine", kicker="UKRAINE · WAR", tag="12 KILLED",
         head="Russian strikes kill at least 12 across Ukraine",
         body="Ballistic missiles hit Kyiv and the Kaniv dam on the Dnipro, now shut to traffic.",
         why="Kyiv lacks Patriot interceptors.",
         src="Reuters · Al Jazeera", badge="CONFIRMED", lon=31.5, lat=49.8),
    dict(id=2, scene="rekodiq", kicker="PAKISTAN · ATTACK", tag="8 HOSTAGES DEAD",
         head="Pakistan mine siege ends: 8 hostages dead",
         body="All 7 Baloch gunmen killed; the dead include 2 South Africans, 1 Australian.",
         why="A flagship foreign mine is shut.",
         src="BBC · Reuters", badge="CONFIRMED", lon=62.2, lat=29.1),
    dict(id=3, scene="forthood", kicker="UNITED STATES · JUSTICE", tag="FIRST SINCE 1961",
         head="Firing squad executes Fort Hood gunman",
         body="14 soldiers shot Nidal Hasan, who killed 13 people at the Texas base in 2009.",
         why="First US military execution since 1961.",
         src="Military Times · CBS", badge="CONFIRMED", lon=-97.8, lat=31.1),
]

# Illustrated panels, two rows of five
PANELS = [
    dict(id=4, scene="gaza", kicker="GAZA · HUMANITARIAN", tag="12 CAMPS FLOODED",
         head="Storms flood Gaza tents as meningitis spreads",
         body="WHO counts 570 cases since mid-October.",
         src="Al Jazeera · WHO", badge="REPORTED", lon=34.4, lat=31.4),
    dict(id=5, scene="asteroid", kicker="CHINA · SPACE", tag="FIRST SAMPLES",
         head="China's Tianwen-2 grabs asteroid samples",
         body="Launched 2025, it touched Kamo'oalewa on Sat.",
         src="CNSA · SpaceNews", badge="OFFICIAL", lon=116.4, lat=39.9),
    dict(id=6, scene="riyadh", kicker="SAUDI ARABIA · YEMEN", tag="INTERCEPTED",
         head="Houthi missile aimed at Riyadh shot down",
         body="Saudi-led coalition also downs a Houthi drone.",
         src="Saudi coalition · CNBC", badge="OFFICIAL", lon=46.7, lat=24.7),
    dict(id=7, scene="tanker", kicker="IRAN · GULF", tag="IRAN'S CLAIM",
         head="Iran claims 5 tankers blew up in Hormuz",
         body="Unverified claim; no ships or crews named.",
         src="AP · Times of Israel", badge="CLAIM", lon=56.3, lat=26.6),
    dict(id=8, scene="gambia", kicker="THE GAMBIA · ELECTION", tag="MARBLE VOTE",
         head="Gambia votes with marbles",
         body="President Barrow seeks a third term against 6 rivals.",
         src="AP · France 24", badge="CONFIRMED", lon=-16.6, lat=13.4),
    dict(id=9, scene="convoy", kicker="VENEZUELA · POLITICS", tag="CONVOY HIT",
         head="Stones hit Machado's convoy",
         body="Opposition leader unhurt; first threat since her return.",
         src="Reuters · Jerusalem Post", badge="CONFIRMED", lon=-69.7, lat=9.0),
    dict(id=10, scene="doha", kicker="QATAR · DOHA FORUM", tag="600,000+",
         head="MI6 chief: 600,000+ Russians killed",
         body="Chief Blaise Metreweli's estimate, given in Doha.",
         src="AP · Times of Israel", badge="OFFICIAL", lon=51.5, lat=25.3),
    dict(id=11, scene="bitcoin", kicker="MARKETS · CRYPTO", tag="BELOW $42,000",
         head="Bitcoin sinks to lowest since 2024",
         body="Fell below $42,000; $3.8bn of bets wiped out.",
         src="FX Leaders · 24/7 Wall St", badge="CONFIRMED", lon=-74.0, lat=40.7),
    dict(id=12, scene="football", kicker="ENGLAND · FOOTBALL", tag="CHE 3-0 LIV",
         head="Chelsea beat Liverpool 3-0",
         body="3-0 at Stamford Bridge after Barcola's red card.",
         src="ESPN · Kickoff", badge="CONFIRMED", lon=-0.19, lat=51.48),
    dict(id=13, scene="cipher", kicker="TECH · SECURITY", tag="CRYPTO FLAWS",
         head="AI finds flaws in web encryption",
         body="Anthropic, OpenAI: weak spots found, no immediate threat.",
         src="AP · company statement", badge="OFFICIAL", lon=-122.4, lat=37.8),
]

# Short briefs (number, place, text, source, badge)
BRIEFS = [
    (14, "UKRAINE", "Zaporizhzhia strike kills 4", "Reuters", "OFFICIAL"),
    (15, "UGANDA", "Bus-taxi crash kills 10", "Monitor", "CONFIRMED"),
    (16, "MYANMAR", "Monks rally against ICJ ruling", "AP", "CONFIRMED"),
    (17, "US", "Thousands march for slain chef", "AP", "CONFIRMED"),
    (18, "US", "Mangione: 'certainly not a hero'", "NPR", "CONFIRMED"),
    (19, "NAURU", "HIV tests for travellers from Fiji", "ABC", "CONFIRMED"),
    (20, "UAE · F1", "Hadjar on first pole, Abu Dhabi", "F1", "CONFIRMED"),
    (21, "INDIA", "SpiceJet grounds flights to 10 Dec", "PTI", "CONFIRMED"),
    (22, "FR. GUIANA", "Human-zoo victims buried", "AP", "CONFIRMED"),
    (23, "PAKISTAN", "Barrick halts Reko Diq work", "Barrick", "OFFICIAL"),
    (24, "QATAR", "Guterres decries Gaza 'punishment'", "AP", "CONFIRMED"),
    (25, "ISRAEL", "Israel ties Gaza exit to disarming", "AP", "REPORTED"),
    (26, "LEBANON", "Hezbollah campaign vs gov't", "Reuters", "REPORTED"),
    (27, "BELGIUM", "De Wever calls rescue talks", "Reuters", "REPORTED"),
    (28, "RUSSIA", "Claims 92 drones downed", "MoD", "CLAIM"),
    (29, "SAUDI", "Houthi missile hits Farasan pier", "Coalition", "OFFICIAL"),
    (30, "HORMUZ", "Tanker hit, 3 hurt", "Times of Israel", "REPORTED"),
    (31, "IRAN", "Says US jet downed own F-16", "Army", "CLAIM"),
    (32, "SUDAN", "Drones kill 35 in W. Kordofan", "Tamazuj", "CONFIRMED"),
    (33, "VATICAN", "Pope hosts concert for the poor", "CWR", "OFFICIAL"),
    (34, "AFGHANISTAN", "Kunar landslide kills 3", "Xinhua", "REPORTED"),
]

DATE_CHECK = [
    "Fujian tunnel fire (late 4 Dec)",
    "the F-16 crash itself (4 Dec)",
    "Plateau attacks (3-4 Dec)",
    "Sydney heat (4 Dec)",
]
