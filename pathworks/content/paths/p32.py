"""Path Thirty-two -- the Tau; the twenty-second path, "The Universe".

The Golden Dawn assigns Path 32 to the letter Tau (תו, the cross) and to the
planet Saturn -- under the tarot key The Universe ("Administrative I.",
intelligence "Administrative I.", mystic number 528, colour "Indigo"). Its
connections, per Table XII, join the spheres of Yesod (9) and Malkuth (10):
the twenty-second path, the path of the word that is the last and the first.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 32


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 32: the Tau."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows indigo and deep as you climb the twenty-second "
                "path. There is a sense of completion here, and a sense of "
                "the last, and the stair is made of the sign that has been "
                "waiting to be made whole.",
                "\n\nYou are climbing the twenty-second path, the path of the "
                "Tau. The Tau stands before you, and it is not a barrier but "
                "a crossing, and the crossing is made of the way through. The "
                "Tau has no wall to argue with; the Tau is what a wall "
                "promises, and the wall is what the Tau has waited to "
                "complete.",
                "\n\nThe air of the twenty-second path is the air of the "
                "gateway. Here, where the stair darkens and the indigo "
                "deepens, the crossing has been waiting since before the first "
                "letter was written. The Tau walks before you, and the "
                "walking is the teaching, and the teaching is the cross that "
                "has no center until it learns to hold.",
            ],
            choices=[
                choose("Walk forward, and meet the Tau", "the_tau"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_tau": scene(
            "the_tau",
            title="The Tau, who is also the crossing",
            text=[
                "The Tau stands before you, and the Tau is the crossing. It "
                "is born of the space between, and it knows no half. It has "
                "only one purpose, and its name is Completing.",
                "\n\nThe Tau speaks with a voice that is the sound of stone "
                "rolling into place. Its eyes are two indigos, and in them "
                "you see the twenty-second secret: that every cross is a "
                "promise that there is a thing to be made whole, and that "
                "the promise is kept by the completing.",
                "\n\nThe Tau says: I am the letter that is also the way in. "
                "I am the crossing that is also the path. I am the completing "
                "that has no half without me. What would you have me teach "
                "you?",
                "\n\nAnd you understand, standing in the indigo deep air, "
                "that the Tau does not teach. The Tau remembers. The "
                "twenty-second secret was always yours, and it has been "
                "waiting since before the first letter was written, and it is "
                "waiting for you now, at the end of the path, the way a "
                "cross waits for the line it completes.",
            ],
            choices=[
                choose("\u201cTeach me the twenty-second secret, O "
                       "Tau.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the "
                   "twenty-second letter of the alphabet, and what does it "
                   "stand for?",
            accepts=["tau", "cross", "crossing", "way"],
            on_success="riddle",
            on_failure="the_tau",
            hint="The tau is the twenty-second letter of the Hebrew alphabet. "
                 "What is it that makes whole, and that a line only exists "
                 "to promise?",
            attempts=3,
            give_up="the_tau",
            scene_id="gate",
            title="The Gate of the Tau",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no center, yet I hold. I have no end, yet I "
                   "complete. I am the sign that is both the last and the "
                   "first. What am I?",
            accepts=["the tau", "tau", "the cross", "cross",
                     "the crossing", "crossing"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you make. A line is only my promise. What am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Tau",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Tau asks: what is the twenty-second secret, the one "
                   "you must carry with you up the Tree?",
            accepts=["the way", "the crossing", "the tau", "the path",
                     "the completing"],
            on_success="peak",
            on_failure="riddle",
            hint="The Tau said it has only one purpose, and its name is "
                 "Completing. What is the twenty-second secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Tau",
        ),

        "peak": scene(
            "peak",
            title="The Twenty-second Secret, spoken",
            text=[
                "The Tau speaks again, and its voice is the sound of stone "
                "rolling into place:",
                "\n\n\u201cYou have learned the twenty-second secret, and you "
                "have passed through the twenty-second gate. The twenty-second "
                "path is behind you, and the rest of the Tree of Life lies "
                "before you.\u201d",
                "\n\nAnd you understand, standing in the indigo deep air, "
                "that the twenty-second secret is this: every cross is a "
                "promise that there is a thing to be made whole, and the "
                "promise is kept by the completing. The crossing is the "
                "twenty-second secret, and the secret is yours, and the "
                "secret is the way in, and the way in is the way out, and "
                "the way out is the way in, and the cross has no center "
                "without the promise of the line.",
                "\n\nThe air grows indigo and deep, and the deep air becomes "
                "the air of the Tree, the air of the ten spheres and the "
                "twenty-two paths, the air of the Tree of Life, which is "
                "whole.",
                "\n\nThe Tau bows its head, and steps aside, and the stair "
                "to the rest of the Tree rises before you, into the indigo "
                "deep air, into the silence that is not silence but the "
                "crossing that has been waiting for the line.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_32"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_32": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 32: the Tau."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Tau",
        subtitle="The twenty-second path, the path of the word that is the last and the first",
        scenes=_scenes(),
        entry="approach",
    )