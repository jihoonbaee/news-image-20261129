"""Editorial data: exclusively the fact packet supplied in the opening prompt.

No independent source URLs or source counts were supplied. Accordingly, an
unattributed item is conservatively REPORTED, never upgraded to CONFIRMED.
CLAIM is reserved for the explicitly attributed Russian military total.
"""

DATE = "2026-11-29"
MASTHEAD = "THE WORLD"
DATE_LABEL = "SUNDAY 29 NOVEMBER 2026"
COMPETITION = "news-image-20261129"
ENTRY = 1

LEAD = {
    "id": "spain",
    "date": DATE,
    "fact_id": 1,
    "location": "Spain",
    "badge": "REPORTED",
    "kicker": "SPAIN / SNAP ELECTION",
    "headline": ["SPAIN TURNS", "TO THE RIGHT"],
    "summary": [
        "People's Party + Vox win a majority.",
        "Sánchez concedes after 8 years as PM.",
        "Right-wing bloc projected at 178 seats.",
    ],
    "figure": "178",
    "figure_label": "PROJECTED SEATS",
    "figure_party": "PP + VOX",
}

STORIES = [
    {
        "id": "pakistan-saudi", "date": DATE, "fact_id": 2,
        "location": "Pakistan / Saudi Arabia", "section": "GULF",
        "badge": "REPORTED", "icon": "shield",
        "headline": "Pakistan to defend Saudi Arabia",
        "summary": "Troops to help counter Houthi attacks.",
    },
    {
        "id": "ukraine", "date": DATE, "fact_id": 3,
        "location": "Ukraine / Russia", "section": "UKRAINE WAR",
        "badge": "REPORTED", "icon": "drone",
        "headline": "Strikes kill 10+ in Ukraine",
        "summary": "Ukraine also struck a Russian oil refinery.",
    },
    {
        "id": "gaza", "date": DATE, "fact_id": 4,
        "location": "Gaza City", "section": "GAZA",
        "badge": "REPORTED", "icon": "clinic",
        "headline": "Gaza clinic strike kills two",
        "summary": "Israeli strike kills MSF security workers.",
    },
    {
        "id": "myanmar", "date": DATE, "fact_id": 12,
        "location": "Rakhine / Kayah, Myanmar", "section": "MYANMAR",
        "badge": "REPORTED", "icon": "plane",
        "headline": "Myanmar airstrikes kill 60+",
        "summary": "Military strikes hit Rakhine and Kayah.",
    },
    {
        "id": "congo", "date": DATE, "fact_id": 19,
        "location": "DR Congo", "section": "HEALTH",
        "badge": "REPORTED", "icon": "health",
        "headline": "Ebola deaths exceed 6,000",
        "summary": "DR Congo faces its worst outbreak.",
    },
    {
        "id": "taiwan", "date": DATE, "fact_id": 7,
        "location": "Taiwan", "section": "TAIWAN",
        "badge": "REPORTED", "icon": "ballot",
        "headline": "DPP wins 10 of 22 local races",
        "summary": "Local gains; KMT holds Taipei.",
    },
    {
        "id": "quakes", "date": DATE, "fact_ids": [5, 6],
        "location": "Kamchatka / off Los Angeles", "section": "EARTHQUAKES",
        "badge": "REPORTED", "icon": "quake",
        "headline": "Quakes shake two Pacific coasts",
        "summary": "M6.7 Kamchatka; M5.0 off Los Angeles.",
    },
    {
        "id": "spacex-tesla", "date": DATE, "fact_id": 8,
        "location": "SpaceX / Tesla", "section": "BUSINESS",
        "badge": "REPORTED", "icon": "rocket",
        "headline": "SpaceX + Tesla merger nears",
        "summary": "Combined value could reach about $3.4tn.",
    },
    {
        "id": "wlfi", "date": DATE, "fact_id": 9,
        "location": "World Liberty Financial", "section": "CRYPTO",
        "badge": "REPORTED", "icon": "down",
        "headline": "WLFI loses over half its value",
        "summary": "USD1 briefly trades at $0.94.",
    },
    {
        "id": "openai-apple", "date": DATE, "fact_id": 10,
        "location": "OpenAI / Apple", "section": "TECHNOLOGY",
        "badge": "REPORTED", "icon": "justice",
        "headline": "OpenAI countersues Apple",
        "summary": "The suit alleges theft of trade secrets.",
    },
]

NUMBERS = [
    {"value": "1,246", "label": "RUSSIA: DRONES DOWN", "badge": "CLAIM", "fact_id": 3},
    {"value": "6.7", "label": "KAMCHATKA / MAG.", "badge": "REPORTED", "fact_id": 5},
    {"value": "5.0", "label": "OFF L.A. / MAG.", "badge": "REPORTED", "fact_id": 6},
    {"value": "$13.1bn", "label": "U.S. BLACK FRIDAY", "badge": "REPORTED", "fact_id": 14},
    {"value": "178", "label": "SPAIN / PROJECTED", "badge": "REPORTED", "fact_id": 1},
    {"value": "60+", "label": "MYANMAR / KILLED", "badge": "REPORTED", "fact_id": 12},
]

# The map is an original schematic, not a geographic boundary dataset.
# x/y are drawing positions on that schematic, not asserted coordinates.
LOCATIONS = [
    {"label": "L.A.", "x": 0.130, "y": 0.360, "label_dx": -32, "label_dy": 9},
    {"label": "SPAIN", "x": 0.462, "y": 0.337, "label_dx": -57, "label_dy": -17},
    {"label": "UKRAINE", "x": 0.553, "y": 0.244, "label_dx": -24, "label_dy": -22},
    {"label": "SAUDI", "x": 0.580, "y": 0.448, "label_dx": -1, "label_dy": -1},
    {"label": "DR CONGO", "x": 0.520, "y": 0.690, "label_dx": -15, "label_dy": 9},
    {"label": "MYANMAR", "x": 0.717, "y": 0.474, "label_dx": -28, "label_dy": 12},
    {"label": "TAIWAN", "x": 0.792, "y": 0.434, "label_dx": 10, "label_dy": -3},
    {"label": "KAMCHATKA", "x": 0.913, "y": 0.200, "label_dx": -49, "label_dy": -24},
]

TIMELINE = [
    {
        "date": DATE, "time_utc": None, "period": "OVERNIGHT",
        "text": "WLFI loses over half its value.",
        "badge": "REPORTED", "fact_id": 9,
    },
    {
        "date": DATE, "time_utc": None, "period": "SUNDAY",
        "text": "Sánchez concedes defeat.",
        "badge": "REPORTED", "fact_id": 1,
    },
]

BADGE_LEGEND = [
    ("OFFICIAL", ["Confirmed by", "officials"]),
    ("CONFIRMED", ["Multiple sources"]),
    ("REPORTED", ["Single / press", "report"]),
    ("CLAIM", ["One side's claim;", "attributed"]),
]

EDITORIAL_NOTES = [
    "All news is selected from the user-supplied 29 November fact packet.",
    "Badges are conservative; the packet supplies no source links or source counts.",
    "No item is upgraded to OFFICIAL or CONFIRMED without provenance.",
    "Russia's drone tally is a claim, not an independently established count.",
    "The Black Friday figure is a Sunday-reported economic recap, not a Sunday sale.",
    "No exact UTC event times were supplied; none are invented.",
    "The merger remains prospective; the Spanish seat count is a projection.",
]
