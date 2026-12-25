"""Shared builder helpers for the twenty-two path modules.

Every path is written against the same small vocabulary of builders and
tables, and the helpers here keep those conventions in one place so the
individual path modules stay short and consistent:

* :func:`epigraph` / :func:`lore` / :func:`connections_text` -- generated
  paragraphs of authoritative material, drawn from the *777* tables;
* :func:`riddle` / :func:`gate` / :func:`trial` -- the three kinds of
  interactive scene a path may carry;
* :func:`threshold` / :func:`parting` -- the fixed closing furniture every
  path carries (the ending, and the walk back to the Tree);
* :func:`build_journey` -- assemble the scene graph into a :class:`Journey`.

None of this imports the engine: the dependency arrow points one way, from
content toward data. The engine reads the result; it never shapes it.
"""

from __future__ import annotations

import re
from typing import Dict, List, Tuple

from ..base import Challenge, Journey, Scene
from ..base import choose, scene, challenge
from ...correspondences import Path, path, sephira, colour_scales

__all__ = [
    "epigraph", "lore", "connections_text",
    "riddle", "gate", "trial",
    "threshold", "parting", "build_journey", "return_choice",
]


# ---------------------------------------------------------------------------
# Reading the authoritative data, the way the *777* gives it.
# ---------------------------------------------------------------------------

def _connection_numbers(number: int) -> Tuple[int, int]:
    """Return the two Sephiroth numbers a path joins, from Table XII.

    A connection is stored as ``"Path joins 1-2"``. The two Sephiroth are
    the trailing ``X-Y`` pair; we extract the last two integers with a regex
    so that stray words such as "joins" can never poison the parse.
    """
    p = path(number)
    nums = re.findall(r"\d+", p.connections)
    if len(nums) < 2:
        raise ValueError(f"Cannot parse connection string: {p.connections!r}")
    return int(nums[-2]), int(nums[-1])


def _sephira_name(n: int) -> str:
    """Return the plain name of a Sephira, e.g. ``"Chokmah"``."""
    return sephira(n).name


def _connection_words(number: int) -> str:
    """``"Chokmah to Binah"`` -- the endpoints a path joins, in words."""
    x, y = _connection_numbers(number)
    return f"{_sephira_name(x)} to {_sephira_name(y)}"


# ---------------------------------------------------------------------------
# Generated paragraphs: the fixed furniture of identity.
# ---------------------------------------------------------------------------

def epigraph(number: int) -> List[str]:
    """The scene every path opens on: the road itself, named by its letter."""
    p = path(number)
    scale = colour_scales(number)
    king = scale.get("King", "") or "colourless light"
    return [
        f"The {p.number} path of the Tree of Life, called {p.name} "
        f"({p.hebrew}), and its colour is {king}.",
        f"The letter {p.name} stands for the path, and it runs "
        f"{_connection_words(number)} of the Sephiroth.",
        "It is encoded on the Tarot card of the same name and number, "
        f"and it is attributed to {p.attribution} among the Elementals.",
    ]


def lore(number: int) -> List[str]:
    """A paragraph of learned material, drawn from the tables."""
    p = path(number)
    scale = colour_scales(number)
    colours: List[str] = []
    for name in ("King", "Queen", "Emperor", "Empress"):
        value = scale.get(name, "")
        if value:
            colours.append(f"{name}: {value}")
    colour_line = "; ".join(colours) if colours else "colourless"
    return [
        f"The path of {p.name}, letter {p.hebrew}, is attributed to "
        f"{p.attribution} in the scheme of the elementals, and its "
        f"mystic number is {p.mystic_number}.",
        f"Its intelligence is {p.intelligence}, and it is encoded on the "
        f"Tarot card of the {p.tarot}.",
        f"Across the scales of colour it reads {colour_line}.",
    ]


def connections_text(number: int) -> List[str]:
    """One paragraph on what this path joins, and what that means."""
    x, y = _connection_numbers(number)
    return [
        f"The path of {path(number).name} joins {_sephira_name(x)} to "
        f"{_sephira_name(y)}, and runs between them as a road of humming "
        f"glass.",
    ]


# ---------------------------------------------------------------------------
# Interactive scenes: riddle, gate, trial.
#
# Each returns a Scene whose ``challenge`` the engine reads. The path module
# supplies the prompt, the accepted answers, and the two targets.
# ---------------------------------------------------------------------------

def _interactive(scene_id: str, title: str, text: List[str],
                 prompt: str, accepts: List[str],
                 on_success: str, on_failure: str,
                 hint: str = "", attempts: int = 0,
                 give_up: str = "") -> Scene:
    """Build an interactive scene: prose plus a Challenge."""
    return scene(
        scene_id,
        title=title,
        text=text,
        choices=[],
        challenge=challenge(
            prompt=prompt,
            accepts=accepts,
            on_success=on_success,
            on_failure=on_failure,
            hint=hint,
            attempts=attempts,
            give_up=give_up,
        ),
    )


def riddle(number: int, prompt: str, accepts: List[str],
           on_success: str, on_failure: str,
           hint: str = "", attempts: int = 0,
           give_up: str = "", scene_id: str = "riddle",
           title: str = "") -> Scene:
    """A riddle scene: the player must answer a question to advance."""
    p = path(number)
    text = [
        f"The road of {p.name} ({p.hebrew}) hums beneath your feet, and a "
        f"voice that is not a voice asks to be answered.",
    ]
    if not title:
        title = f"The Riddle of {p.name}"
    return _interactive(scene_id, title, text, prompt, accepts,
                        on_success, on_failure, hint, attempts, give_up)


def gate(number: int, prompt: str, accepts: List[str],
         on_success: str, on_failure: str,
         hint: str = "", attempts: int = 0,
         give_up: str = "", scene_id: str = "gate",
         title: str = "") -> Scene:
    """A gate scene: the player must speak a word or name to pass."""
    p = path(number)
    text = [
        f"The road of {p.name} ({p.hebrew}) is closed, and a word will open "
        f"it. Speak the word, and the glass will remember you.",
    ]
    if not title:
        title = f"The Gate of {p.name}"
    return _interactive(scene_id, title, text, prompt, accepts,
                        on_success, on_failure, hint, attempts, give_up)


def trial(number: int, prompt: str, accepts: List[str],
          on_success: str, on_failure: str,
          hint: str = "", attempts: int = 0,
          give_up: str = "", scene_id: str = "trial",
          title: str = "") -> Scene:
    """A trial scene: the player must act, not merely answer."""
    p = path(number)
    text = [
        f"The road of {p.name} ({p.hebrew}) sets you a task, and the task is "
        f"the road. Meet it, and the road opens.",
    ]
    if not title:
        title = f"The Trial of {p.name}"
    return _interactive(scene_id, title, text, prompt, accepts,
                        on_success, on_failure, hint, attempts, give_up)


# ---------------------------------------------------------------------------
# The fixed closing furniture: the ending, and the walk back.
# ---------------------------------------------------------------------------

def return_choice(number: int) -> object:
    """A choice that leads back to the Tree of Life (the hub)."""
    return choose("Walk back to the Tree of Life", "hub")


def threshold(number: int) -> Scene:
    """The closing scene of the path: completion, and the walk back."""
    p = path(number)
    return scene(
        f"threshold_{number}",
        title="Thus it ends, and it begins",
        text=[
            f"You have walked the path of {p.name}, {p.hebrew}, "
            f"which joins {_connection_words(number)}. It is finished.",
            "The glass and the light are one, and the light is what you "
            "read in the beginning and what you read in the ending. "
            "The Tree closes its circle around you.",
        ],
        choices=[
            return_choice(number),
        ],
    )


def parting(number: int) -> Scene:
    """The two doors at the heart of every path: return, or begin again."""
    p = path(number)
    return scene(
        f"parting_{number}",
        title="The Parting of the Ways",
        text=[
            f"The path of {p.name} lies before you, and behind you "
            f"lies the Tree, and the Tree is watching.",
            "There is only one road out of here, and it is the road "
            "you came in by.",
        ],
        choices=[
            return_choice(number),
        ],
    )


# ---------------------------------------------------------------------------
# Assembly.
# ---------------------------------------------------------------------------

def build_journey(number: int, title: str, subtitle: str,
                  scenes: Dict[str, Scene], entry: str) -> Journey:
    """Assemble the scene graph for the given path number into a Journey."""
    return Journey(
        number=number,
        title=title,
        subtitle=subtitle,
        scenes=scenes,
        entry=entry,
    )
