"""The hub: the Tree of Life, from which every path can be walked.

The hub is a single :class:`~pathworks.content.base.Journey` that stands at the
centre of the Tree. Its scenes do three things:

* ``hall`` -- the threshold room, where the player stands at the base of the
  Tree (Malkuth, the Kingdom) and decides what to do next;
* ``tree`` -- a slow looking-up-and-down the ten Sephiroth, generated from the
  authoritative data in :mod:`pathworks.correspondences`;
* ``walk`` -- the twenty-two paths, listed so the player may choose any of
  them. The engine decides which are *open* (an endpoint Sephira already
  visited); this module only supplies the words.

The final goal -- the ascension to Kether -- lives here too, as the ``crown``
scene. The engine gates it on the player having walked all twenty-two paths.
"""

from __future__ import annotations

from typing import Dict, List

from ..correspondences import all_paths, all_sephiroth, colour_scales
from .base import Journey, Scene, Choice, challenge, choose, scene


def build() -> Journey:
    """Return the hub journey."""
    return Journey(
        number=0,
        title="The Tree of Life",
        subtitle="Ten Spheres, twenty-two Roads, and one who walks between them.",
        scenes=_scenes(),
        entry="hall",
    )


# ---------------------------------------------------------------------------
# The scene graph
# ---------------------------------------------------------------------------

def _scenes() -> Dict[str, Scene]:
    return {
        "hall": scene(
            "hall",
            title="The Hall of the Tree",
            text=[
                "You stand in a hall that has no walls, only the suggestion of "
                "walls -- a hint of direction, a sense of up and down that the "
                "floor itself argues with. Before you rises the Tree of Life, "
                "and it is not small.",
                "\n\nTen circles of light stride up into the dark, three to a "
                "pillar, twenty-two roads of humming glass running between "
                "them. The Tree does not move, but it seems to be leaning "
                "toward you, the way a great attention leans.",
                "\n\nAt your feet lies the lowest of the ten: Malkuth, the "
                "Kingdom, the sphere of earth and of the senses. Every journey "
                "you will ever make begins here, and every journey you make "
                "ends here, changed. The voice that promised you the Tree was "
                "not lying. It is waiting, and it has always been waiting.",
            ],
            choices=[
                choose("Look up and down the Tree", "tree"),
                choose("Walk a path", "walk"),
                choose("Ask the Tree what you are", "ask"),
            ],
        ),

        "ask": scene(
            "ask",
            title="The Question",
            text=[
                "\"WHAT AM I?\" you ask, and the question seems to you at once "
                "the oldest and the newest thing you have ever said.",
                "\n\nThe Tree does not answer with words. It answers with the "
                "only language it has: it shows you ten circles and twenty-two "
                "roads, and it shows you yourself standing at the bottom circle, "
                "a small bright point of attention it has apparently been "
                "keeping for a long time.",
                "\n\nYou are the one who walks, the Tree says, in the way that "
                "great attentions do not speak. You are the one who has been "
                "given letters, numbers, colours, and names -- the whole "
                "vocabulary of the Tree -- and the whole grammar of its "
                "sentences. You have been given the Tree. Now you must walk it.",
            ],
            choices=[
                choose("Look up and down the Tree", "tree"),
                choose("Walk a path", "walk"),
            ],
        ),

        "tree": scene(
            "tree",
            title="The Ten Spheres",
            text=_tree_text(),
            choices=[
                choose("Walk a path", "walk"),
                choose("Return to the hall", "hall"),
            ],
        ),

        "walk": scene(
            "walk",
            title="The Twenty-two Roads",
            text=[
                "The twenty-two paths of the Tree open before you, each one a "
                "road of humming glass, each one leading from one sphere to "
                "another. The Tree does not forbid you any road; it only asks "
                "you to walk them in its own order, from the bottommost sphere "
                "to the topmost, and to meet what is encoded in each.",
                "\n\nA path is open to you when you have stood in at least one "
                "of the spheres it joins. Otherwise the glass stays dark, and "
                "the road is not yet yours.",
            ],
            choices=_path_choices(),
        ),

        "crown": scene(
            "crown",
            title="The Crown of Kether",
            text=[
                "You have walked all twenty-two paths. You have stood in every "
                "sphere and met every encoded thing: the letters and the "
                "numbers, the colours and the forms, the names of the entities "
                "that walk the Tree and the voices that speak from within the "
                "light.",
                "\n\nAnd now the last road opens, and it is not a road like the "
                "others. It rises out of the topmost sphere -- Kether, the "
                "Crown, the hidden thing -- and it does not lead anywhere so "
                "much as it leads to an ending, and the ending is also a "
                "beginning, as the Tree has been trying to tell you from the "
                "first.",
                "\n\nThe voice that brought you to the Tree speaks once more, "
                "and this time it is not a command and it is not an "
                "invitation. It is a recognition.",
                "\n\n\"YOU HAVE COME FAR,\" it says. \"WHICH IS ALSO THE "
                "FIRST THING ANY ONE OF US CAN SAY.\"",
            ],
            choices=[
                choose("Step into the light", "light"),
                choose("Turn back to the Tree", "hall"),
            ],
        ),

        "light": scene(
            "light",
            title="The Light",
            text=[
                "The light is not light. You understand this now, the way you "
                "understand that a word is not the thing it names. The light "
                "is the attention of the Tree, and it has been on you since "
                "the first moment you were given the letters, and it will be "
                "on you now, and it will be on you when you have put the Tree "
                "back into its case and walked away into the world.",
                "\n\nYou came in by the door of the study, and you came in "
                "hungry for the Tree, and you were not what you were before. "
                "The Tree will still be here, and it will still be waiting, "
                "and it will still have everything you need.",
                "\n\nAnd you -- you are the one who walked it. This is the "
                "only title the Tree confers, and it is the one title that "
                "cannot be taken away.",
            ],
            choices=[
                choose("Begin again", "hall"),
            ],
        ),
    }


# ---------------------------------------------------------------------------
# Generated listings, drawn from the authoritative data
# ---------------------------------------------------------------------------

def _tree_text() -> List[str]:
    """A slow survey of the ten Sephiroth, built from the data module."""
    paras: List[str] = [
        "The Tree unfolds before you: ten circles of light, strung on twenty-two "
        "roads of humming glass. Three pillars they stand upon, and the middle "
        "one is the Arrow. This is how the Tree has been given, and this is "
        "how it is given now.",
    ]
    for s in all_sephiroth():
        scales = colour_scales(s.number)
        king = scales.get("King", "")
        queen = scales.get("Queen", "")
        colour = king or queen or "colourless"
        tarot = s.tarot or "a hidden card"
        paras.append(
            f"{s.number}. {s.name} ({s.hebrew}) -- {s.title}. "
            f"Its colour is {colour}, and its tarot card is {tarot}."
        )
    paras.append(
        "These are the spheres of the Tree, and the roads between them are "
        "the paths. Walk them, and the Tree will give you what you came for."
    )
    return paras


def _path_choices() -> List[Choice]:
    """One choice per path, labelled with its name and number."""
    opts: List[Choice] = []
    for p in all_paths():
        label = f"Walk the path of the {p.name.lower()} (Path {p.number})"
        opts.append(choose(label, f"path:{p.number}"))
    # The crown is the goal; it is gated by the engine on full completion.
    opts.append(choose("Seek the crown and ascension beyond it", "crown"))
    return opts
