"""Path Twenty-one -- the Palm; kaph; the eleventh path, "Wheel of Fortune".

The Golden Dawn assigns Path 21 to the letter Kaph (כף, the palm) and to the
planet Jupiter -- under the tarot key Wheel of Fortune ("I. of Conciliation",
intelligence "I. of Conciliation", mystic number 231, colour "Violet"). Its
connections, per Table XII, join the spheres of Chesed (4) and Netzach (7):
the eleventh path, the path of the word received.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 21


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 21: the Palm."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows violet and round as you climb the eleventh path. "
                "There is a scent of turning wheels here, and a sense of "
                "receiving, and the stair is made of the circle that has been "
                "opened.",
                "\n\nYou are climbing the eleventh path, the path of the Palm. "
                "The Palm stands before you, and it is not a barrier but a "
                "receiving, and the receiving is made of the way through. The "
                "Palm has no wall to argue with; the Palm is what a wall "
                "promises, and the wall is what the Palm has waited for.",
                "\n\nThe air of the eleventh path is the air of the gateway. "
                "Here, where the stair narrows and the violet deepens, the "
                "receiving has been waiting since before the first wheel was "
                "spun. The Palm walks before you, and the walking is the "
                "teaching, and the teaching is the palm that has no gift until "
                "it learns to take.",
            ],
            choices=[
                choose("Walk forward, and meet the Palm", "the_palm"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_palm": scene(
            "the_palm",
            title="The Palm, who is also the receiving",
            text=[
                "The Palm stands before you, and the Palm is the receiving. It "
                "is born of the space between, and it knows no giving. It has "
                "only one purpose, and its name is Opening.",
                "\n\nThe Palm speaks with a voice that is the sound of a hand "
                "unclasping after a long fall. Its eyes are two violets, and "
                "in them you see the eleventh secret: that every palm is a "
                "promise that there is a thing to take, and that the promise is "
                "kept by the receiving.",
                "\n\nThe Palm says: I am the letter that is also the way in. I "
                "am the receiving that is also the path. I am the opening that "
                "has no gift without me. What would you have me teach you?",
                "\n\nAnd you understand, standing in the violet round air, "
                "that the Palm does not teach. The Palm remembers. The "
                "eleventh secret was always yours, and it has been waiting "
                "since before the first wheel was spun, and it is waiting for "
                "you now, at the end of the path, the way a palm waits for "
                "the gift.",
            ],
            choices=[
                choose("\u201cTeach me the eleventh secret, O Palm.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the eleventh "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["kaph", "palm", "receiving", "way"],
            on_success="riddle",
            on_failure="the_palm",
            hint="The palm is the eleventh letter of the Hebrew alphabet. What "
                 "is it that takes, and that a hand only exists to promise?",
            attempts=3,
            give_up="the_palm",
            scene_id="gate",
            title="The Gate of the Palm",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no fingers, yet I hold. I have no arm, yet I "
                   "reach. I am the thing that takes the gift and keeps the "
                   "gift. What am I?",
            accepts=["the palm", "palm", "the receiving", "receiving",
                     "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you open to take. A hand is only my promise. What "
                 "am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Palm",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Palm asks: what is the eleventh secret, the one you "
                   "must carry with you up the Tree?",
            accepts=["the way", "the receiving", "the palm", "the path",
                     "the opening"],
            on_success="peak",
            on_failure="riddle",
            hint="The Palm said it has only one purpose, and its name is "
                 "Opening. What is the eleventh secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Palm",
        ),

        "peak": scene(
            "peak",
            title="The Eleventh Secret, spoken",
            text=[
                "The Palm speaks again, and its voice is the sound of a hand "
                "unclasping after a long fall:",
                "\n\n\u201cYou have learned the eleventh secret, and you have "
                "passed through the eleventh gate. The eleventh path is behind "
                "you, and the rest of the Tree of Life lies before you.\u201d",
                "\n\nAnd you understand, standing in the violet round air, "
                "that the eleventh secret is this: every palm is a promise "
                "that there is a thing to take, and the promise is kept by the "
                "receiving. The opening is the eleventh secret, and the secret "
                "is yours, and the secret is the way in, and the way in is the "
                "way out, and the way out is the way in, and the palm has no "
                "gift without the promise of the gift.",
                "\n\nThe air grows violet and round, and the round air becomes "
                "the air of the next path, the path of the Ox Goad, the path "
                "of the twelfth secret, the path of the Tree of Life.",
                "\n\nThe Palm bows its head, and steps aside, and the stair "
                "to the next path rises before you, into the violet round air, "
                "into the silence that is not silence but the receiving that "
                "has been waiting for the gift.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_21"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_21": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 21: the Palm."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Palm",
        subtitle="The eleventh path, the path of the word received",
        scenes=_scenes(),
        entry="approach",
    )
