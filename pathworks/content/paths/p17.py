"""Path Seventeen -- the Sword; zain; the seventh path, "The Lovers".

The Golden Dawn assigns Path 17 to the letter Zain (זין, the sword) and to the
planet Gemini -- under the tarot key The Lovers ("Disposing One", intelligence
"Disposing One", mystic number 153, colour "Orange"). Its connections, per
Table XII, join the spheres of Binah (3) and Tiphereth (6): the seventh path,
the path of the word divided.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 17


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 17: the Sword."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows orange and sharp as you climb the seventh path. "
                "There is a scent of cut stone here, and a sense of division, "
                "and the stair is made of the edge that has been drawn.",
                "\n\nYou are climbing the seventh path, the path of the Sword. "
                "The Sword stands before you, and it is not a barrier but a "
                "dividing, and the dividing is made of the way through. The "
                "Sword has no wall to argue with; the Sword is what a wall "
                "promises, and the wall is what the Sword has waited for.",
                "\n\nThe air of the seventh path is the air of the gateway. "
                "Here, where the stair narrows and the orange deepens, the "
                "dividing has been waiting since before the first word was "
                "spoken. The Sword walks before you, and the walking is the "
                "teaching, and the teaching is the blade that has no sheath "
                "until it learns to cut.",
            ],
            choices=[
                choose("Walk forward, and meet the Sword", "the_sword"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_sword": scene(
            "the_sword",
            title="The Sword, who is also the dividing",
            text=[
                "The Sword stands before you, and the Sword is the dividing. It "
                "is born of the space between, and it knows no union. It has "
                "only one purpose, and its name is Cutting.",
                "\n\nThe Sword speaks with a voice that is the sound of two "
                "halves becoming two wholes. Its eyes are two oranges, and in "
                "them you see the seventh secret: that every sword is a promise "
                "that there is a next thing, and that the promise is kept by "
                "the dividing.",
                "\n\nThe Sword says: I am the letter that is also the way in. I "
                "am the dividing that is also the path. I am the cutting that "
                "has no sheath without me. What would you have me teach you?",
                "\n\nAnd you understand, standing in the orange sharp air, that "
                "the Sword does not teach. The Sword remembers. The seventh "
                "secret was always yours, and it has been waiting since before "
                "the first word was spoken, and it is waiting for you now, at "
                "the end of the path, the way a blade waits for the hand.",
            ],
            choices=[
                choose("\u201cTeach me the seventh secret, O Sword.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the seventh "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["zain", "sword", "dividing", "way"],
            on_success="riddle",
            on_failure="the_sword",
            hint="The sword is the seventh letter of the Hebrew alphabet. What "
                 "is it that divides, and that a wall only exists to promise?",
            attempts=3,
            give_up="the_sword",
            scene_id="gate",
            title="The Gate of the Sword",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no edge, yet I cut. I have no point, yet I pierce. "
                   "I am the thing that divides the word from the silence, "
                   "and the silence from the word. What am I?",
            accepts=["the sword", "sword", "the word", "word",
                     "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you draw to divide. A sheath is only my promise. "
                 "What am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Sword",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Sword asks: what is the seventh secret, the one you "
                   "must carry with you up the Tree?",
            accepts=["the way", "the dividing", "the sword", "the path",
                     "the cutting"],
            on_success="peak",
            on_failure="riddle",
            hint="The Sword said it has only one purpose, and its name is "
                 "Cutting. What is the seventh secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Sword",
        ),

        "peak": scene(
            "peak",
            title="The Seventh Secret, spoken",
            text=[
                "The Sword speaks again, and its voice is the sound of two "
                "halves becoming two wholes:",
                "\n\n\u201cYou have learned the seventh secret, and you have "
                "passed through the seventh gate. The seventh path is behind "
                "you, and the rest of the Tree of Life lies before you.\u201d",
                "\n\nAnd you understand, standing in the orange sharp air, that "
                "the seventh secret is this: every sword is a promise that "
                "there is a next thing, and the promise is kept by the "
                "dividing. The cutting is the seventh secret, and the secret "
                "is yours, and the secret is the way in, and the way in is the "
                "way out, and the way out is the way in, and the blade has no "
                "sheath without the promise of the sheath.",
                "\n\nThe air grows orange and sharp, and the sharp air becomes "
                "the air of the next path, the path of the Fence, the path of "
                "the eighth secret, the path of the Tree of Life.",
                "\n\nThe Sword bows its head, and steps aside, and the stair "
                "to the next path rises before you, into the orange sharp air, "
                "into the silence that is not silence but the dividing that "
                "has been waiting for the hand.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_17"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_17": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 17: the Sword."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Sword",
        subtitle="The seventh path, the path of the word divided",
        scenes=_scenes(),
        entry="approach",
    )
