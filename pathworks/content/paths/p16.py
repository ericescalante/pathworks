"""Path Sixteen -- the Nail; vav; the sixth path, "The Hierophant".

The Golden Dawn assigns Path 16 to the letter Vav (וו, the nail) and to the
planet Taurus -- under the tarot key The Hierophant ("Triumphal or Eternal
One", intelligence "Triumphal or Eternal One", mystic number 136, colour
"Red orange"). Its connections, per Table XII, join the spheres of Chokmah (2)
and Chesed (4): the sixth path, the path of the word made flesh.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 16


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 16: the Nail."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows orange and heavy as you climb the sixth path. "
                "There is a scent of hot stone here, and a sense of fixing, and "
                "the stair is made of the thing that has been driven home.",
                "\n\nYou are climbing the sixth path, the path of the Nail. The "
                "Nail stands before you, and it is not a barrier but a holding, "
                "and the holding is made of the way through. The Nail has no "
                "wall to argue with; the Nail is what a wall promises, and the "
                "wall is what the Nail has waited for.",
                "\n\nThe air of the sixth path is the air of the gateway. Here, "
                "where the stair widens and the orange deepens, the fixing has "
                "been waiting since before the first stone was laid. The Nail "
                "walks before you, and the walking is the teaching, and the "
                "teaching is the nail that has no hammer until it learns to "
                "hold.",
            ],
            choices=[
                choose("Walk forward, and meet the Nail", "the_nail"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_nail": scene(
            "the_nail",
            title="The Nail, who is also the holding",
            text=[
                "The Nail stands before you, and the Nail is the holding. It is "
                "born of the space between, and it knows no looseness. It has "
                "only one purpose, and its name is Fixing.",
                "\n\nThe Nail speaks with a voice that is the sound of iron "
                "driven into stone that has never been moved. Its eyes are two "
                "orange reds, and in them you see the sixth secret: that every "
                "nail is a promise that there is a thing held, and that the "
                "promise is kept by the driving.",
                "\n\nThe Nail says: I am the letter that is also the way in. I "
                "am the fixing that is also the path. I am the holding that "
                "has no hammer without me. What would you have me teach you?",
                "\n\nAnd you understand, standing in the orange heavy air, that "
                "the Nail does not teach. The Nail remembers. The sixth secret "
                "was always yours, and it has been waiting since before the "
                "first stone was laid, and it is waiting for you now, at the "
                "end of the path, the way a nail waits for the hammer.",
            ],
            choices=[
                choose("\u201cTeach me the sixth secret, O Nail.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the sixth "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["vav", "nail", "holding", "way"],
            on_success="riddle",
            on_failure="the_nail",
            hint="The nail is the sixth letter of the Hebrew alphabet. What "
                 "is it that holds, and that a wall only exists to promise?",
            attempts=3,
            give_up="the_nail",
            scene_id="gate",
            title="The Gate of the Nail",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no head, yet I am driven. I have no voice, yet I "
                   "hold. I am the thing that makes the stone stay, and I am "
                   "the promise that the stone will stay. What am I?",
            accepts=["the nail", "nail", "the holding", "holding",
                     "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you drive to hold. A hammer is only my promise. "
                 "What am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Nail",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Nail asks: what is the sixth secret, the one you must "
                   "carry with you up the Tree?",
            accepts=["the way", "the holding", "the nail", "the path",
                     "the fixing"],
            on_success="peak",
            on_failure="riddle",
            hint="The Nail said it has only one purpose, and its name is "
                 "Fixing. What is the sixth secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Nail",
        ),

        "peak": scene(
            "peak",
            title="The Sixth Secret, spoken",
            text=[
                "The Nail speaks again, and its voice is the sound of iron "
                "driven into stone that has never been moved:",
                "\n\n\u201cYou have learned the sixth secret, and you have "
                "passed through the sixth gate. The sixth path is behind you, "
                "and the rest of the Tree of Life lies before you.\u201d",
                "\n\nAnd you understand, standing in the orange heavy air, that "
                "the sixth secret is this: every nail is a promise that there "
                "is a thing held, and the promise is kept by the driving. The "
                "fixing is the sixth secret, and the secret is yours, and the "
                "secret is the way in, and the way in is the way out, and the "
                "way out is the way in, and the nail has no hammer without the "
                "promise of the hammer.",
                "\n\nThe air grows orange and heavy, and the heavy air becomes "
                "the air of the next path, the path of the Sword, the path of "
                "the seventh secret, the path of the Tree of Life.",
                "\n\nThe Nail bows its head, and steps aside, and the stair to "
                "the next path rises before you, into the orange heavy air, "
                "into the silence that is not silence but the holding that has "
                "been waiting for the hammer.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_16"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_16": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 16: the Nail."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Nail",
        subtitle="The sixth path, the path of the word made flesh",
        scenes=_scenes(),
        entry="approach",
    )
