"""
Correspondences of the Qabalistic Tree of Life.

Every value in this module is drawn from the *777* as transcribed in
``777_tables.txt``, which is the single source of truth for this game.

Attribution order note: the *777* -> Thoth order is kept throughout. Thus
Path 15 (He) is attributed to The Emperor and Path 28 (Tzaddi) to The Star.
The later A..A..=.. -> Thoth system swaps these; we do not follow it.

Source-of-truth note: where the *777* is silent -- it assigns no individual
zodiac sign to any Sephira, for instance -- the field is simply absent rather
than invented.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

__all__ = [
    "Sephira",
    "Path",
    "World",
    "SEPHIROTH",
    "PATHS",
    "WORLDS",
    "sephira",
    "path",
    "paths_of",
    "world_of",
    "all_paths",
    "all_sephiroth",
    "all_worlds",
    "colour_scales",
]


# ---------------------------------------------------------------------------
# The four elemental glyphs used by the *777* (Tables VI, VII, XI, LXIX).
# ---------------------------------------------------------------------------

AIR = "🜁"
EARTH = "🜃"
FIRE = "🜂"
WATER = "🜄"

ELEMENTS: Dict[str, str] = {
    "Air": AIR,
    "Earth": EARTH,
    "Fire": FIRE,
    "Water": WATER,
}

ELEMENT_NAMES: Tuple[str, ...] = ("Air", "Water", "Fire", "Earth")


# ---------------------------------------------------------------------------
# The five colour scales of Tables XV-XVIII, plus the Jellinek sephirothic
# colours of Table CXI.
#
# Tables XV-XVIII key their colours by number, and include two extra keys,
# "32 bis" and "31 bis", which are string keys. We therefore store the scales
# as ``Dict[str, str]`` keyed by the raw left-column string, not by int.
# ---------------------------------------------------------------------------

# Table XV. The King Scale of Colour [י].
_KING_SCALE: Dict[str, str] = {
    "1": "Brilliance",
    "2": "Pure soft blue",
    "3": "Crimson",
    "4": "Deep violet",
    "5": "Orange",
    "6": "Clear pink rose",
    "7": "Amber",
    "8": "Violet purple",
    "9": "Indigo",
    "10": "Yellow",
    "11": "Bright pale yellow",
    "12": "Yellow",
    "13": "Blue",
    "14": "Emerald green",
    "15": "Scarlet",
    "16": "Red orange",
    "17": "Orange",
    "18": "Amber",
    "19": "Yellow, greenish",
    "20": "Green, yellowish",
    "21": "Violet",
    "22": "Emerald green",
    "23": "Deep blue",
    "24": "Green blue",
    "25": "Blue",
    "26": "Indigo",
    "27": "Scarlet",
    "28": "Violet",
    "29": "Crimson (ultra violet)",
    "30": "Orange",
    "31": "Glowing orange scarlet",
    "32": "Indigo",
    "32 bis": "Citrine, olive, russet, and black",
    "31 bis": "White merging into grey",
}

# Table XVI. The Queen Scale of Colour [ה].
_QUEEN_SCALE: Dict[str, str] = {
    "1": "White brilliance",
    "2": "Grey",
    "3": "Black",
    "4": "Blue",
    "5": "Scarlet red",
    "6": "Yellow (gold)",
    "7": "Emerald",
    "8": "Orange",
    "9": "Violet",
    "10": "Citrine, olive, russet, and black∗",
    "11": "Sky blue",
    "12": "Purple",
    "13": "Silver",
    "14": "Sky blue",
    "15": "Red",
    "16": "Deep indigo",
    "17": "Pale mauve",
    "18": "Maroon",
    "19": "Deep purple",
    "20": "Slate grey",
    "21": "Blue",
    "22": "Blue",
    "23": "Sea green",
    "24": "Dull brown",
    "25": "Yellow",
    "26": "Black",
    "27": "Red",
    "28": "Sky blue",
    "29": "Buff, flecked silver-white",
    "30": "Gold yellow",
    "31": "Vermilion",
    "32": "Black",
    "32 bis": "Amber",
    "31 bis": "Deep purple, nearly black",
}

# Table XVII. The Emperor Scale of Colour [ו].
_EMPEROR_SCALE: Dict[str, str] = {
    "1": "White brilliance",
    "2": "Blue pearl grey, like mother-of-pearl",
    "3": "Dark brown",
    "4": "Deep purple",
    "5": "Bright scarlet",
    "6": "Rich salmon",
    "7": "Bright yellow green",
    "8": "Red-russet",
    "9": "Very dark purple",
    "10": "As Queen Scale, but flecked with gold",
    "11": "Blue emerald green",
    "12": "Grey",
    "13": "Cold pale blue",
    "14": "Early spring green",
    "15": "Brilliant flame",
    "16": "Deep warm olive",
    "17": "New yellow leather",
    "18": "Rich bright russet",
    "19": "Grey",
    "20": "Green grey",
    "21": "Rich purple",
    "22": "Deep blue-green",
    "23": "Deep olive-green",
    "24": "Very dark brown",
    "25": "Green",
    "26": "Blue black",
    "27": "Venetian red",
    "28": "Bluish mauve",
    "29": "Light translucent pinkish brown",
    "30": "Rich amber",
    "31": "Scarlet, flecked gold",
    "32": "Blue black",
    "32 bis": "Dark brown",
    "31 bis": "The 7 prismatic colours, the violet being outside",
}

# Table XVIII. The Empress Scale of Colour [ה].
_EMPRESS_SCALE: Dict[str, str] = {
    "1": "White, flecked gold",
    "2": "White, flecked red, blue, and yellow",
    "3": "Grey, flecked pink",
    "4": "Deep azure, flecked yellow",
    "5": "Red, flecked black",
    "6": "Gold amber",
    "7": "Olive, flecked gold",
    "8": "Yellowish brown, flecked white",
    "9": "Citrine, flecked azure",
    "10": "Black rayed with yellow",
    "11": "Emerald, flecked gold",
    "12": "Indigo, rayed violet",
    "13": "Silver, rayed sky blue",
    "14": "Bright rose or cerise, rayed pale green",
    "15": "Glowing red",
    "16": "Rich brown",
    "17": "Reddish grey inclined to mauve",
    "18": "Dark greenish brown",
    "19": "Reddish amber",
    "20": "Plum colour",
    "21": "Bright blue, rayed yellow",
    "22": "Pale green",
    "23": "White, flecked purple, like mother-of-pearl",
    "24": "Livid indigo brown (like a black beetle)",
    "25": "Dark vivid blue",
    "26": "Cold dark grey, approaching black",
    "27": "Bright red, rayed azure or emerald",
    "28": "White, tinged purple",
    "29": "Stone colour",
    "30": "Amber, rayed red",
    "31": "Vermilion, flecked crimson and emerald",
    "32": "Black, rayed blue",
    "32 bis": "Black, flecked yellow",
    "31 bis": "White, red, yellow, blue, black (the latter outside)",
}

# Table CXI. Sephirotic Colours [Dr. Jellinek].
_JELLINEK_SCALE: Dict[str, str] = {
    "1": "Concealed Light",
    "2": "Sky Blue",
    "3": "Yellow",
    "4": "White",
    "5": "Red",
    "6": "White-red",
    "7": "Whitish-red",
    "8": "Reddish-white",
    "9": "White-red-whitish-red-reddish-white",
    "10": "The Light reflecting all colours",
}


def colour_scales(number: int) -> Dict[str, str]:
    """Return the five colour scales for a given Sephira or Path number.

    The *777* assigns colours by number across five scales: the King, Queen,
    Emperor, Empress, and Jellinek scales. Numbers 1-32 and the two "bis"
    variants (31 bis, 32 bis) are all keyed by their raw left-column string.
    """
    key = str(number)
    return {
        "King": _KING_SCALE.get(key, ""),
        "Queen": _QUEEN_SCALE.get(key, ""),
        "Emperor": _EMPEROR_SCALE.get(key, ""),
        "Empress": _EMPRESS_SCALE.get(key, ""),
        "Jellinek": _JELLINEK_SCALE.get(key, ""),
    }


# ---------------------------------------------------------------------------
# The Ten Sefirot
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Sephira:
    """A single Sephira (plural *Sephirot*), numbers 1-10 of the Tree.

    Field notes, all traceable to ``777_tables.txt``:

    ``sphere``      Table VII, "English of Col. VI" -- e.g. "Sphere of
                    the Primum Mobile".
    ``element``     Table XI. Numbers 1-3 are given as "Root of" an element;
                    4-10 are given as the element itself.
    ``godname``     Table V, "God-Names in Assiah".
    ``archangel``   Table XCIX, "Archangels of Assiah".
    ``angel``       Table CI, "English of Col. C" -- "Angels of Assiah".
    ``colours``     the five scales of Tables XV-XVIII, plus the Jellinek
                    sephirothic colours of Table CXI.
    ``stone``       Table XL.
    ``perfume``     Table XLII.
    ``plant``       Table XXXIX.
    ``animal``      Table XXXVIII.
    ``tarot``       Table XIV.
    ``intelligence`` Table XIII, "The Paths of the Sepher Yetzirah".
    ``mystery``     Table X, the mystic number of the Sephira.
    ``connections`` Table XII, "The Tree of Life" -- the plane and pillar.
    """

    number: int
    name: str
    hebrew: str
    title: str
    sphere: str
    element: str
    godname: str
    archangel: str
    angel: str
    stone: str
    perfume: str
    plant: str
    animal: str
    tarot: str
    intelligence: str
    mystery: int
    colours: Dict[str, str] = field(default_factory=dict)

    def __str__(self) -> str:  # pragma: no cover - display helper
        return f"{self.number}: {self.name} ({self.hebrew})"


def _build_sephiroth() -> Tuple[Sephira, ...]:
    """Assemble the ten Sephirot from the *777* tables, keyed 1-10."""
    raw: List[Tuple] = [
        # (number, name, hebrew, title, sphere, element, godname,
        #  archangel, angel, stone, perfume, plant, animal, tarot,
        #  intelligence, mystery, colours)
        (1, "Kether", "כתר", "Crown",
         "Sphere of the Primum Mobile", "Air", "Eheieh",
         "Metatron", "Holy Living Creatures",
         "Diamond", "Ambergris", "Almond in Flower", "God",
         "The 4 Aces",
         "Admirable or Hidden Intelligence", 1, {}),
        (2, "Chokmah", "חכמה", "Wisdom",
         "Sphere of the Zodiac or Fixed Stars", "Fire", "Yah",
         "Raziel", "Wheels",
         "Star Ruby, Turquoise", "Musk", "Amaranth", "Man",
         "The 4 Twos—Kings or Knights",
         "Illuminating Intelligence", 3, {}),
        (3, "Binah", "בינה", "Understanding",
         "Sphere of Saturn", "Water", "Elohim",
         "Tzaphkiel", "Active ones, thrones",
         "Star Sapphire, Pearl", "Myrrh, Civet", "Cypress, Opium Poppy", "Woman",
         "The 4 Threes—Queens",
         "Sanctifying Intelligence", 6, {}),
        (4, "Chesed", "חסד", "Mercy",
         "Sphere of Jupiter", "Earth", "Eloah",
         "Tzadkiel", "Brilliant ones",
         "Amethyst and Sapphire", "Cedar", "Olive, Shamrock", "Unicorn",
         "The 4 Fours",
         "Measuring Cohesive or Receptacular Intelligence", 10, {}),
        (5, "Geburah", "גבורה", "Strength",
         "Sphere of Mars", "Fire", "Elohim Gibor",
         "Camael", "Fiery serpents",
         "Ruby", "Tobacco", "Oak, Nux Vomica, Nettle", "Basilisk",
         "The 4 Fives",
         "Radical Intelligence", 15, {}),
        (6, "Tiphereth", "תפארת", "Beauty",
         "Sphere of Sol", "Air", "Yehowah Eloah va-Daath",
         "Michael", "Kings",
         "Topaz, Yellow Diamond", "Olibanum", "Acacia, Bay, Laurel, Vine",
         "Lion",
         "The 4 Sixes—Emperors or Princes",
         "Intelligence of the Mediating Influence", 21, {}),
        (7, "Netzach", "נצח", "Victory",
         "Sphere of Venus", "Fire", "Yehowah Sabaoth",
         "Haniel", "Gods",
         "Emerald", "Benzoin, Rose, Red Sandal", "Rose",
         "Iynx",
         "The 4 Sevens",
         "Occult Intelligence", 28, {}),
        (8, "Hod", "הוד", "Splendour",
         "Sphere of Mercury", "Water", "Elohim Sabaoth",
         "Raphael", "Sons of God",
         "Opal, especially Fire Opal", "Storax",
         "Moly, Anhalonium Lewinii", "Hermaphrodite, Jackal",
         "The 4 Eights",
         "Absolute or Perfect Intelligence", 36, {}),
        (9, "Yesod", "יסוד", "Foundation",
         "Sphere of Luna", "Air", "Shaddai El Chai",
         "Gabriel", "Angels of elements",
         "Quartz", "Jasmine, Jinseng, all Odoriferous Roots",
         "[Banyan], Mandrake, Damiana", "Elephant",
         "The 4 Nines",
         "Pure or Clear Intelligence", 45, {}),
        (10, "Malkuth", "מלכות", "Kingdom",
         "Sphere of the Elements", "Earth", "Adonai Melek",
         "Sandalphon", "Flames",
         "Rock Crystal", "Dittany of Crete",
         "Willow, Lily, Ivy", "Sphinx",
         "The 4 Tens—Empresses or Princesses",
         "Resplendent Intelligence", 55, {}),
    ]

    result: List[Sephira] = []
    for row in raw:
        colours = colour_scales(row[0])
        result.append(Sephira(
            number=row[0],
            name=row[1],
            hebrew=row[2],
            title=row[3],
            sphere=row[4],
            element=row[5],
            godname=row[6],
            archangel=row[7],
            angel=row[8],
            stone=row[9],
            perfume=row[10],
            plant=row[11],
            animal=row[12],
            tarot=row[13],
            intelligence=row[14],
            mystery=row[15],
            colours=colours,
        ))
    return tuple(result)


SEPHIROTH: Tuple[Sephira, ...] = _build_sephiroth()

_BY_NUMBER: Dict[int, Sephira] = {s.number: s for s in SEPHIROTH}


def sephira(number: int) -> Sephira:
    """Return the Sephira of the given number (1-10)."""
    try:
        return _BY_NUMBER[number]
    except KeyError:
        raise ValueError(f"No Sephira of number {number!r}; expected 1-10."
                         ) from None


def all_sephiroth() -> Tuple[Sephira, ...]:
    """Return all ten Sephirot."""
    return SEPHIROTH


# ---------------------------------------------------------------------------
# The Twenty-two Paths
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Path:
    """A single Path (numbered 11-32) crossing the Tree of Life.

    Field notes, all traceable to ``777_tables.txt``:

    ``attribution``   Table VII, "English of Col. VI" -- the exact attribution
                      name for the path (e.g. "Aries 🜂", "Water", "Fire").
    ``element``       Table XI, "Elements (with their Planetary Rulers)".
    ``tarot``         Table XIV, "General Attribution of Tarot".
    ``intelligence``  Table XIII, "The Paths of the Sepher Yetzirah".
    ``connections``   Table XII, "The Tree of Life" -- which Sephiroth the
                      path joins.
    ``colour``        Table XV (King Scale), the "working" colour of the path.
    ``mystic_number`` Table X, the mystic number of the path's number.
    """

    number: int
    hebrew: str
    name: str
    attribution: str
    element: str
    tarot: str
    intelligence: str
    connections: str
    colour: str
    mystic_number: int

    def __str__(self) -> str:  # pragma: no cover - display helper
        return f"Path {self.number} ({self.hebrew}) -- {self.name}"


def _build_paths() -> Tuple[Path, ...]:
    """Assemble the twenty-two paths from the *777* tables."""
    # (number, hebrew, name, attribution, element, tarot, intelligence,
    #  connections, colour, mystic_number)
    #
    # Colour is drawn from the King Scale (Table XV), the "working" scale.
    raw: List[Tuple] = [
        (11, "אלף", "Ox", "Air",
         "Hot and moist 🜁",
         "The Fool—[Swords] Emperors or Princes",
         "Scintillating I.",
         "Path joins 1-2",
         "Bright pale yellow", 66),
        (12, "בית", "House", "Mercury",
         "",
         "The Juggler",
         "I. of Transparency",
         "Path joins 1-3",
         "Yellow", 78),
        (13, "גמל", "Camel", "Luna",
         "",
         "The High Priestess",
         "Uniting I.",
         "Path joins 1-6",
         "Blue", 91),
        (14, "דלת", "Door", "Venus",
         "",
         "The Empress",
         "Illuminating I.",
         "Path joins 2-3",
         "Emerald green", 105),
        (15, "הה", "Window", "Aries 🜂",
         "☉ 🜂 ♃",
         "The Emperor",
         "Constituting I.",
         "Path joins 2-6",
         "Scarlet", 120),
        (16, "וו", "Nail", "Taurus 🜃",
         "♀ 🜃 ☽",
         "The Hierophant",
         "Triumphal or Eternal One",
         "Path joins 2-4",
         "Red orange", 136),
        (17, "זין", "Sword", "Gemini 🜁",
         "♄ 🜁 ☿",
         "The Lovers",
         "Disposing One",
         "Path joins 3-6",
         "Orange", 153),
        (18, "חית", "Fence", "Cancer 🜄",
         "♂ 🜄",
         "The Chariot",
         "I. of the House of Influence",
         "Path joins 3-5",
         "Amber", 171),
        (19, "טית", "Serpent", "Leo 🜂",
         "☉ 🜂 ♃",
         "Strength",
         "I. of all the Activities of the Spiritual Being",
         "Path joins 4-5",
         "Yellow, greenish", 190),
        (20, "יוד", "Hand", "Virgo 🜃",
         "♀ 🜃 ☽",
         "Hermit",
         "I. of Will",
         "Path joins 4-6",
         "Green, yellowish", 210),
        (21, "כף", "Palm", "Jupiter",
         "",
         "Wheel of Fortune",
         "I. of Conciliation",
         "Path joins 4-7",
         "Violet", 231),
        (22, "למד", "Ox Goad", "Libra 🜁",
         "♄ 🜁 ☿",
         "Justice",
         "Faithful I.",
         "Path joins 5-6",
         "Emerald green", 253),
        (23, "מים", "Water", "Water",
         "Cold and moist 🜄",
         "The Hanged Man — [Cups] Queens",
         "Stable I.",
         "Path joins 5-8",
         "Deep blue", 276),
        (24, "נון", "Fish", "Scorpio 🜄",
         "♂ 🜄",
         "Death",
         "Imaginative I.",
         "Path joins 6-7",
         "Green blue", 300),
        (25, "סמך", "Prop", "Sagittarius 🜂",
         "☉ 🜂 ♃",
         "Temperance",
         "I. of Probation or Tentative One",
         "Path joins 6-9",
         "Blue", 325),
        (26, "עין", "Eye", "Capricornus 🜃",
         "♀ 🜃 ☽",
         "The Devil",
         "Renovating I.",
         "Path joins 6-8",
         "Indigo", 351),
        (27, "פה", "Mouth", "Mars",
         "",
         "The House of God",
         "Exciting I.",
         "Path joins 7-8",
         "Scarlet", 378),
        (28, "צדי", "Fish-hook", "Aquarius 🜁",
         "♄ 🜁 ☿",
         "The Star",
         "Natural I.",
         "Path joins 7-9",
         "Violet", 406),
        (29, "קוף", "Back of Head", "Pisces 🜄",
         "♂ 🜄",
         "The Moon",
         "Corporeal I.",
         "Path joins 7-10",
         "Crimson (ultra violet)", 435),
        (30, "ריש", "Head", "Sol",
         "",
         "The Sun",
         "Collecting I.",
         "Path joins 8-9",
         "Orange", 465),
        (31, "שין", "Tooth", "Fire",
         "Hot and dry 🜂",
         "The Angel or Last Judgment—[Wands] Kings or Knights",
         "Perpetual I.",
         "Path joins 8-10",
         "Glowing orange scarlet", 496),
        (32, "תו", "Tau", "Saturn",
         "",
         "The Universe",
         "Administrative I.",
         "Path joins 9-10",
         "Indigo", 528),
    ]

    result: List[Path] = []
    for row in raw:
        result.append(Path(
            number=row[0],
            hebrew=row[1],
            name=row[2],
            attribution=row[3],
            element=row[4],
            tarot=row[5],
            intelligence=row[6],
            connections=row[7],
            colour=row[8],
            mystic_number=row[9],
        ))
    return tuple(result)


PATHS: Tuple[Path, ...] = _build_paths()

_PATH_BY_NUMBER: Dict[int, Path] = {p.number: p for p in PATHS}


def path(number: int) -> Path:
    """Return the Path of the given number (11-32)."""
    try:
        return _PATH_BY_NUMBER[number]
    except KeyError:
        raise ValueError(f"No Path of number {number!r}; expected 11-32."
                         ) from None


def all_paths() -> Tuple[Path, ...]:
    """Return all twenty-two paths, keyed by number."""
    return PATHS


def _connection_pair(connections: str) -> Tuple[int, int]:
    """Parse a Table XII connection string into the pair of Sephiroth.

    A connection is stored as ``"Path joins 1-2"``. The two Sephiroth a path
    joins are the trailing ``X-Y`` pair; we extract the last two integers so
    that stray words such as "joins" cannot poison the parse.
    """
    nums = re.findall(r"\d+", connections)
    if len(nums) < 2:
        raise ValueError(f"Cannot parse connection string: {connections!r}")
    return int(nums[-2]), int(nums[-1])


def paths_of(sephira_number: int) -> Tuple[Path, ...]:
    """Return the paths adjacent to a given Sephira, keyed by number.

    Table XII gives the Tree of Life connections: each path joins two Sephiroth.
    This returns the paths adjacent to the given Sephira.
    """
    result: List[Path] = []
    for p in PATHS:
        x, y = _connection_pair(p.connections)
        if sephira_number in (x, y):
            result.append(p)

    return tuple(result)


# ---------------------------------------------------------------------------
# The Four Worlds
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class World:
    """A single World (the four worlds of the *777*).

    Field notes, all traceable to ``777_tables.txt``:

    ``number``   Table LXIII, "The Four Worlds" -- the number of the world.
    ``name``     Table LXIII, the name of the world.
    ``title``    Table LXIII, the title of the world.
    """

    number: int
    name: str
    title: str

    def __str__(self) -> str:  # pragma: no cover - display helper
        return f"World {self.number} ({self.name}) -- {self.title}"


def _build_worlds() -> Tuple[World, ...]:
    """Assemble the four worlds from the *777* tables.

    Table LXIII keys the four worlds to the four elemental numbers: 11 (Air),
    23 (Water), 31 (Fire), 32 bis (Earth). Each world is only referenced by
    these numbers; the world does not "contain" the other numbers.
    """
    # (number, name, title)
    raw: List[Tuple] = [
        (11, "Yetzirah", "Formative World"),
        (23, "Briah", "Creative World"),
        (31, "Atziluth", "Archetypal World"),
        (32, "Assiah", "Material World"),
    ]

    result: List[World] = []
    for row in raw:
        result.append(World(
            number=row[0],
            name=row[1],
            title=row[2],
        ))
    return tuple(result)


WORLDS: Tuple[World, ...] = _build_worlds()

_WORLD_BY_NUMBER: Dict[int, World] = {w.number: w for w in WORLDS}


def world_of(number: int) -> World:
    """Return the World of the given number (11, 23, 31, or 32)."""
    try:
        return _WORLD_BY_NUMBER[number]
    except KeyError:
        raise ValueError(f"No World of number {number!r}; expected 11, 23, 31, or 32."
                         ) from None


def all_worlds() -> Tuple[World, ...]:
    """Return all four worlds."""
    return WORLDS
