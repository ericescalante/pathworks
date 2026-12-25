"""Path Fourteen -- the Door; daleth; the fourth path, "The Empress".

The Golden Dawn assigns Path 14 to the letter Daleth (דלת, the door) and to the
planet Venus -- under the tarot key The Empress ("Illuminating I.",
intelligence "Illuminating I.", mystic number 105, colour "Emerald green"). Its
connections, per Table XII, join the spheres of Chokmah (2) and Binah (3): the
fourth path, the path of the threshold between the father and the mother.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 14


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 14: the Door."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows green and generous as you climb the fourth "
                "path. There is a scent of open fields here, and a sense of "
                "thresholds, and the stair is made of the space between one "
                "room and the next.",
                "\n\nYou are climbing the fourth path, the path of the Door. "
                "The Door stands before you, and it is not a barrier but a "
                "promise, and the promise is made of the way through. The "
                "Door has no wall to argue with; the Door is what a wall "
                "promises, and the wall is what the Door has waited for.",
                "\n\nThe air of the fourth path is the air of the gateway. "
                "Here, where the stair widens and the green deepens, the "
                "threshold has been waiting since before the first room was "
                "built. The Door walks before you, and the walking is the "
                "teaching, and the teaching is the door that has no hinges "
                "until it learns to open.",
            ],
            choices=[
                choose("Walk forward, and meet the Door", "the_door"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_door": scene(
            "the_door",
            title="The Door, who is also the threshold",
            text=[
                "The Door stands before you, and the Door is the threshold. It "
                "is born of the space between, and it knows no inside. It has "
                "only one purpose, and its name is Opening.",
                "\n\nThe Door speaks with a voice that is the sound of a hinge "
                "turning in a door that has never been closed. Its eyes are two "
                "emerald greens, and in them you see the fourth secret: that "
                "every door is a promise that there is a next room, and that "
                "the promise is kept by the walking.",
                "\n\nThe Door says: I am the letter that is also the way in. I "
                "am the threshold that is also the path. I am the opening that "
                "has no wall without me. What would you have me teach you?",
                "\n\nAnd you understand, standing in the green generous air, "
                "that the Door does not teach. The Door remembers. The fourth "
                "secret was always yours, and it has been waiting since before "
                "the first room was built, and it is waiting for you now, at "
                "the end of the path, the way a threshold waits for the foot.",
            ],
            choices=[
                choose("\u201cTeach me the fourth secret, O Door.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the fourth "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["daleth", "door", "threshold", "way"],
            on_success="riddle",
            on_failure="the_door",
            hint="The door is the fourth letter of the Hebrew alphabet. What "
                 "is it that you pass through to enter a room, and that a wall "
                 "only exists to promise?",
            attempts=3,
            give_up="the_door",
            scene_id="gate",
            title="The Gate of the Door",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no hinges, yet I open. I have no keyhole, yet I am "
                   "locked. I am the space between the rooms, and I am the "
                   "promise that there is a next room. What am I?",
            accepts=["the door", "door", "the threshold", "threshold",
                     "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you pass through to enter. A wall is only my "
                 "promise. What am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Door",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Door asks: what is the fourth secret, the one you must "
                   "carry with you up the Tree?",
            accepts=["the way", "the threshold", "the door", "the path",
                     "the walking"],
            on_success="peak",
            on_failure="riddle",
            hint="The Door said it has only one purpose, and its name is "
                 "Opening. What is the fourth secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Door",
        ),

        "peak": scene(
            "peak",
            title="The Fourth Secret, spoken",
            text=[
                "The Door speaks again, and its voice is the sound of a hinge "
                "turning on a door that has never been closed:",
                "\n\n\u201cYou have learned the fourth secret, and you have "
                "passed through the fourth gate. The fourth path is behind you, "
                "and the rest of the Tree of Life lies before you.\u201d",
                "\n\nAnd you understand, standing in the green generous air, "
                "that the fourth secret is this: every door is a promise that "
                "there is a next room, and the promise is kept by the walking. "
                "The threshold is the fourth secret, and the secret is yours, "
                "and the secret is the way in, and the way in is the way out, "
                "and the way out is the way in, and the door has no wall without "
                "the promise of the wall.",
                "\n\nThe air grows green and generous, and the green air "
                "becomes the air of the next path, the path of the Window, the "
                "path of the fifth secret, the path of the Tree of Life.",
                "\n\nThe Door bows its head, and steps aside, and the stair to "
                "the next path rises before you, into the green generous air, "
                "into the silence that is not silence but the threshold that "
                "has been waiting for the foot.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_14"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_14": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 14: the Door."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Door",
        subtitle="The fourth path, the path of the threshold",
        scenes=_scenes(),
        entry="approach",
    )
