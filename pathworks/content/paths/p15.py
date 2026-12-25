"""Path Fifteen -- the Window; he; the fifth path, "The Emperor".

The Golden Dawn assigns Path 15 to the letter He (ה, the window) and to the
planet Aries -- under the tarot key The Emperor ("Constituting I.",
intelligence "Constituting I.", mystic number 120, colour "Scarlet"). Its
connections, per Table XII, join the spheres of Chokmah (2) and Tiphereth (6):
the fifth path, the path of the word made light.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 15


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 15: the Window."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows red and bright as you climb the fifth path. "
                "There is a taste of iron here, and a sense of openness, and "
                "the stair is made of the light that has been let in.",
                "\n\nYou are climbing the fifth path, the path of the Window. "
                "The Window stands before you, and it is not a barrier but a "
                "look, and the look is made of the way through. The Window has "
                "no wall to argue with; the Window is what a wall promises, and "
                "the wall is what the Window has waited for.",
                "\n\nThe air of the fifth path is the air of the gateway. Here, "
                "where the stair widens and the red deepens, the threshold has "
                "been waiting since before the first room was built. The Window "
                "walks before you, and the walking is the teaching, and the "
                "teaching is the window that has no glass until it learns to "
                "see.",
            ],
            choices=[
                choose("Walk forward, and meet the Window", "the_window"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_window": scene(
            "the_window",
            title="The Window, who is also the look",
            text=[
                "The Window stands before you, and the Window is the look. It "
                "is born of the space between, and it knows no inside. It has "
                "only one purpose, and its name is Opening.",
                "\n\nThe Window speaks with a voice that is the sound of light "
                "falling through a gap that has never been closed. Its eyes are "
                "two scarlet reds, and in them you see the fifth secret: that "
                "every window is a promise that there is a next room, and that "
                "the promise is kept by the looking.",
                "\n\nThe Window says: I am the letter that is also the way in. I "
                "am the threshold that is also the path. I am the opening that "
                "has no wall without me. What would you have me teach you?",
                "\n\nAnd you understand, standing in the red bright air, that "
                "the Window does not teach. The Window remembers. The fifth "
                "secret was always yours, and it has been waiting since before "
                "the first room was built, and it is waiting for you now, at "
                "the end of the path, the way a threshold waits for the eye.",
            ],
            choices=[
                choose("\u201cTeach me the fifth secret, O Window.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the fifth "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["he", "window", "light", "way"],
            on_success="riddle",
            on_failure="the_window",
            hint="The window is the fifth letter of the Hebrew alphabet. What "
                 "is it that lets the light in, and that a wall only exists to "
                 "promise?",
            attempts=3,
            give_up="the_window",
            scene_id="gate",
            title="The Gate of the Window",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no glass, yet I show. I have no frame, yet I am "
                   "framed. I am the space between the rooms, and I am the "
                   "promise that there is a next room. What am I?",
            accepts=["the window", "window", "the light", "light",
                     "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you look through to see. A wall is only my "
                 "promise. What am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Window",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Window asks: what is the fifth secret, the one you must "
                   "carry with you up the Tree?",
            accepts=["the way", "the light", "the window", "the path",
                     "the look"],
            on_success="peak",
            on_failure="riddle",
            hint="The Window said it has only one purpose, and its name is "
                 "Opening. What is the fifth secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Window",
        ),

        "peak": scene(
            "peak",
            title="The Fifth Secret, spoken",
            text=[
                "The Window speaks again, and its voice is the sound of light "
                "falling through a gap that has never been closed:",
                "\n\n\u201cYou have learned the fifth secret, and you have "
                "passed through the fifth gate. The fifth path is behind you, "
                "and the rest of the Tree of Life lies before you.\u201d",
                "\n\nAnd you understand, standing in the red bright air, that "
                "the fifth secret is this: every window is a promise that there "
                "is a next room, and the promise is kept by the looking. The "
                "threshold is the fifth secret, and the secret is yours, and "
                "the secret is the way in, and the way in is the way out, and "
                "the way out is the way in, and the window has no wall without "
                "the promise of the wall.",
                "\n\nThe air grows red and bright, and the red air becomes the "
                "air of the next path, the path of the Nail, the path of the "
                "sixth secret, the path of the Tree of Life.",
                "\n\nThe Window bows its head, and steps aside, and the stair "
                "to the next path rises before you, into the red bright air, "
                "into the silence that is not silence but the threshold that "
                "has been waiting for the eye.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_15"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_15": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 15: the Window."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Window",
        subtitle="The fifth path, the path of the word made light",
        scenes=_scenes(),
        entry="approach",
    )
