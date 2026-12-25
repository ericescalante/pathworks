"""Path Nineteen -- the Serpent; teth; the ninth path, "Strength".

The Golden Dawn assigns Path 19 to the letter Teth (טית, the serpent) and to
the planet Leo -- under the tarot key Strength ("I. of all the Activities of
the Spiritual Being", intelligence "I. of all the Activities of the Spiritual
Being", mystic number 190, colour "Yellow, greenish"). Its connections, per
Table XII, join the spheres of Chesed (4) and Geburah (5): the ninth path,
the path of the word coiled.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 19


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 19: the Serpent."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows greenish yellow as you climb the ninth path. "
                "There is a scent of warm stone here, and a sense of coils, and "
                "the stair is made of the circle that has been unbroken.",
                "\n\nYou are climbing the ninth path, the path of the Serpent. "
                "The Serpent stands before you, and it is not a barrier but a "
                "coiling, and the coiling is made of the way through. The "
                "Serpent has no wall to argue with; the Serpent is what a wall "
                "promises, and the wall is what the Serpent has waited for.",
                "\n\nThe air of the ninth path is the air of the gateway. "
                "Here, where the stair darkens and the yellow green deepens, "
                "the coiling has been waiting since before the first stone was "
                "laid. The Serpent walks before you, and the walking is the "
                "teaching, and the teaching is the serpent that has no staff "
                "until it learns to rise.",
            ],
            choices=[
                choose("Walk forward, and meet the Serpent", "the_serpent"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_serpent": scene(
            "the_serpent",
            title="The Serpent, who is also the rising",
            text=[
                "The Serpent stands before you, and the Serpent is the rising. "
                "It is born of the warm stone, and it knows no falling. It has "
                "only one purpose, and its name is Coiling.",
                "\n\nThe Serpent speaks with a voice that is the sound of "
                "scales on stone that has never been broken. Its eyes are two "
                "yellow greens, and in them you see the ninth secret: that "
                "every serpent is a promise that there is a next skin, and "
                "that the promise is kept by the coiling.",
                "\n\nThe Serpent says: I am the letter that is also the way in. "
                "I am the rising that is also the path. I am the coiling that "
                "has no staff without me. What would you have me teach you?",
                "\n\nAnd you understand, standing in the greenish warm air, "
                "that the Serpent does not teach. The Serpent remembers. The "
                "ninth secret was always yours, and it has been waiting since "
                "before the first stone was laid, and it is waiting for you "
                "now, at the end of the path, the way a serpent waits for the "
                "sun.",
            ],
            choices=[
                choose("\u201cTeach me the ninth secret, O Serpent.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the ninth "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["teth", "serpent", "rising", "way"],
            on_success="riddle",
            on_failure="the_serpent",
            hint="The serpent is the ninth letter of the Hebrew alphabet. What "
                 "is it that coils, and that a stone only exists to promise?",
            attempts=3,
            give_up="the_serpent",
            scene_id="gate",
            title="The Gate of the Serpent",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no legs, yet I rise. I have no wings, yet I "
                   "climb. I am the thing that sheds its skin and keeps the "
                   "same name. What am I?",
            accepts=["the serpent", "serpent", "the rising", "rising",
                     "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you shed to rise. A skin is only my promise. What "
                 "am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Serpent",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Serpent asks: what is the ninth secret, the one you "
                   "must carry with you up the Tree?",
            accepts=["the way", "the rising", "the serpent", "the path",
                     "the coiling"],
            on_success="peak",
            on_failure="riddle",
            hint="The Serpent said it has only one purpose, and its name is "
                 "Coiling. What is the ninth secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Serpent",
        ),

        "peak": scene(
            "peak",
            title="The Ninth Secret, spoken",
            text=[
                "The Serpent speaks again, and its voice is the sound of "
                "scales on stone that has never been broken:",
                "\n\n\u201cYou have learned the ninth secret, and you have "
                "passed through the ninth gate. The ninth path is behind you, "
                "and the rest of the Tree of Life lies before you.\u201d",
                "\n\nAnd you understand, standing in the greenish warm air, "
                "that the ninth secret is this: every serpent is a promise "
                "that there is a next skin, and the promise is kept by the "
                "coiling. The rising is the ninth secret, and the secret is "
                "yours, and the secret is the way in, and the way in is the "
                "way out, and the way out is the way in, and the serpent has "
                "no staff without the promise of the staff.",
                "\n\nThe air grows greenish and warm, and the warm air "
                "becomes the air of the next path, the path of the Hand, the "
                "path of the tenth secret, the path of the Tree of Life.",
                "\n\nThe Serpent bows its head, and steps aside, and the "
                "stair to the next path rises before you, into the greenish "
                "warm air, into the silence that is not silence but the "
                "coiling that has been waiting for the sun.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_19"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_19": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 19: the Serpent."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Serpent",
        subtitle="The ninth path, the path of the word coiled",
        scenes=_scenes(),
        entry="approach",
    )
