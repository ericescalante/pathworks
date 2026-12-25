"""Path Thirty-one -- the Tooth; shin; the twenty-first path, "The Angel".

The Golden Dawn assigns Path 31 to the letter Shin (שין, the tooth) and to
the element Fire -- under the tarot key The Angel or Last Judgment
("[Wands] Kings or Knights", intelligence "Perpetual I.", mystic number
496, colour "Glowing orange scarlet"). Its connections, per Table XII, join
the spheres of Hod (8) and Malkuth (10): the twenty-first path, the path of
the word that ends all words.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 31


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 31: the Tooth."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows hot and dry as you climb the twenty-first "
                "path. There is a scent of burning here, and a sense of "
                "ending, and the stair is made of the fire that has waited "
                "to consume what was never consumed.",
                "\n\nYou are climbing the twenty-first path, the path of the "
                "Tooth. The Tooth stands before you, and it is not a barrier "
                "but a biting, and the biting is made of the way through. The "
                "Tooth has no wall to argue with; the Tooth is what a wall "
                "promises, and the wall is what the Tooth has waited to "
                "devour.",
                "\n\nThe air of the twenty-first path is the air of the "
                "gateway. Here, where the stair darkens and the orange "
                "scarlet glows, the burning has been waiting since before the "
                "first fire was kindled. The Tooth walks before you, and the "
                "walking is the teaching, and the teaching is the tooth that "
                "has no jaw until it learns to close.",
            ],
            choices=[
                choose("Walk forward, and meet the Tooth", "the_tooth"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_tooth": scene(
            "the_tooth",
            title="The Tooth, who is also the burning",
            text=[
                "The Tooth stands before you, and the Tooth is the burning. It "
                "is born of the space between, and it knows no softness. It "
                "has only one purpose, and its name is Devouring.",
                "\n\nThe Tooth speaks with a voice that is the sound of stone "
                "splitting in the fire. Its eyes are two scarlets, and in "
                "them you see the twenty-first secret: that every tooth is a "
                "promise that there is a thing to be broken, and that the "
                "promise is kept by the burning.",
                "\n\nThe Tooth says: I am the letter that is also the way in. "
                "I am the burning that is also the path. I am the devouring "
                "that has no softness without me. What would you have me "
                "teach you?",
                "\n\nAnd you understand, standing in the orange scarlet air, "
                "that the Tooth does not teach. The Tooth remembers. The "
                "twenty-first secret was always yours, and it has been waiting "
                "since before the first fire was kindled, and it is waiting "
                "for you now, at the end of the path, the way a tooth waits "
                "for the flesh.",
            ],
            choices=[
                choose("\u201cTeach me the twenty-first secret, O "
                       "Tooth.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the "
                   "twenty-first letter of the alphabet, and what does it "
                   "stand for?",
            accepts=["shin", "tooth", "burning", "fire"],
            on_success="riddle",
            on_failure="the_tooth",
            hint="The tooth is the twenty-first letter of the Hebrew "
                 "alphabet. What is it that burns without ceasing, and that "
                 "a jaw only exists to promise?",
            attempts=3,
            give_up="the_tooth",
            scene_id="gate",
            title="The Gate of the Tooth",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no jaw, yet I bite. I have no tongue, yet I "
                   "devour. I am the thing that breaks what was whole and "
                   "keeps what was broken. What am I?",
            accepts=["the tooth", "tooth", "the burning", "burning",
                     "the fire", "fire"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you bite with. A jaw is only my promise. What "
                 "am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Tooth",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Tooth asks: what is the twenty-first secret, the one "
                   "you must carry with you up the Tree?",
            accepts=["the way", "the burning", "the tooth", "the path",
                     "the devouring"],
            on_success="peak",
            on_failure="riddle",
            hint="The Tooth said it has only one purpose, and its name is "
                 "Devouring. What is the twenty-first secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Tooth",
        ),

        "peak": scene(
            "peak",
            title="The Twenty-first Secret, spoken",
            text=[
                "The Tooth speaks again, and its voice is the sound of stone "
                "splitting in the fire:",
                "\n\n\u201cYou have learned the twenty-first secret, and you "
                "have passed through the twenty-first gate. The twenty-first "
                "path is behind you, and the rest of the Tree of Life lies "
                "before you.\u201d",
                "\n\nAnd you understand, standing in the orange scarlet air, "
                "that the twenty-first secret is this: every tooth is a "
                "promise that there is a thing to be broken, and the promise "
                "is kept by the burning. The devouring is the twenty-first "
                "secret, and the secret is yours, and the secret is the way "
                "in, and the way in is the way out, and the way out is the "
                "way in, and the tooth has no softness without the promise of "
                "the flesh.",
                "\n\nThe air grows orange and scarlet, and the scarlet air "
                "becomes the air of the next path, the path of the Tau, the "
                "path of the twenty-second secret, the path of the Tree of "
                "Life.",
                "\n\nThe Tooth bows its head, and steps aside, and the stair "
                "to the next path rises before you, into the orange scarlet "
                "air, into the silence that is not silence but the burning "
                "that has been waiting for the flesh.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_31"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_31": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 31: the Tooth."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Tooth",
        subtitle="The twenty-first path, the path of the word that ends all words",
        scenes=_scenes(),
        entry="approach",
    )