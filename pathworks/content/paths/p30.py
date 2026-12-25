"""Path Thirty -- the Head; resh; the twentieth path, "The Sun".

The Golden Dawn assigns Path 30 to the letter Resh (ריש, the head) and to the
planet Sol -- under the tarot key The Sun ("Collecting I.", intelligence
"Collecting I.", mystic number 465, colour "Orange"). Its connections, per
Table XII, join the spheres of Hod (8) and Yesod (9): the twentieth path,
the path of the word crowned.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 30


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 30: the Head."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows orange and golden as you climb the twentieth "
                "path. There is a sense of light here, and a sense of order, "
                "and the stair is made of the crown that has been recognized.",
                "\n\nYou are climbing the twentieth path, the path of the "
                "Head. The Head stands before you, and it is not a barrier but "
                "a crowning, and the crowning is made of the way through. The "
                "Head has no wall to argue with; the Head is what a wall "
                "promises, and the wall is what the Head has waited for.",
                "\n\nThe air of the twentieth path is the air of the gateway. "
                "Here, where the stair ascends and the orange deepens, the "
                "crowning has been waiting since before the first light was "
                "poured. The Head walks before you, and the walking is the "
                "teaching, and the teaching is the head that has no light until "
                "it learns to receive.",
            ],
            choices=[
                choose("Walk forward, and meet the Head", "the_head"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_head": scene(
            "the_head",
            title="The Head, who is also the crowning",
            text=[
                "The Head stands before you, and the Head is the crowning. It "
                "is born of the space between, and it knows no servitude. It "
                "has only one purpose, and its name is Receiving.",
                "\n\nThe Head speaks with a voice that is the sound of light "
                "falling on stone that has never been crowned. Its eyes are two "
                "oranges, and in them you see the twentieth secret: that every "
                "head is a promise that there is a thing received, and that "
                "the promise is kept by the receiving.",
                "\n\nThe Head says: I am the letter that is also the way in. "
                "I am the crowning that is also the path. I am the receiving "
                "that has no light without me. What would you have me teach "
                "you?",
                "\n\nAnd you understand, standing in the orange golden air, "
                "that the Head does not teach. The Head remembers. The "
                "twentieth secret was always yours, and it has been waiting "
                "since before the first light was poured, and it is waiting "
                "for you now, at the end of the path, the way a head waits for "
                "the crown.",
            ],
            choices=[
                choose("\u201cTeach me the twentieth secret, O Head.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the "
                   "twentieth letter of the alphabet, and what does it stand "
                   "for?",
            accepts=["resh", "head", "crowning", "way"],
            on_success="riddle",
            on_failure="the_head",
            hint="The head is the twentieth letter of the Hebrew alphabet. "
                 "What is it that receives, and that a crown only exists to "
                 "promise?",
            attempts=3,
            give_up="the_head",
            scene_id="gate",
            title="The Gate of the Head",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no light, yet I crown. I have no form, yet I "
                   "receive. I am the thing that lifts the light and keeps "
                   "the light lifted. What am I?",
            accepts=["the head", "head", "the crowning", "crowning",
                     "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you raise. A crown is only my promise. What am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Head",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Head asks: what is the twentieth secret, the one you "
                   "must carry with you up the Tree?",
            accepts=["the way", "the crowning", "the head", "the path",
                     "the receiving"],
            on_success="peak",
            on_failure="riddle",
            hint="The Head said it has only one purpose, and its name is "
                 "Receiving. What is the twentieth secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Head",
        ),

        "peak": scene(
            "peak",
            title="The Twentieth Secret, spoken",
            text=[
                "The Head speaks again, and its voice is the sound of light "
                "falling on stone that has never been crowned:",
                "\n\n\u201cYou have learned the twentieth secret, and you have "
                "passed through the twentieth gate. The twentieth path is "
                "behind you, and the rest of the Tree of Life lies before "
                "you.\u201d",
                "\n\nAnd you understand, standing in the orange golden air, "
                "that the twentieth secret is this: every head is a promise "
                "that there is a thing received, and the promise is kept by "
                "the receiving. The crowning is the twentieth secret, and the "
                "secret is yours, and the secret is the way in, and the way in "
                "is the way out, and the way out is the way in, and the head "
                "has no light without the promise of the light.",
                "\n\nThe air grows orange and golden, and the golden air "
                "becomes the air of the next path, the path of the Tooth, "
                "the path of the twenty-first secret, the path of the Tree of "
                "Life.",
                "\n\nThe Head bows its head, and steps aside, and the stair "
                "to the next path rises before you, into the orange golden "
                "air, into the silence that is not silence but the crowning "
                "that has been waiting for the light.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_30"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_30": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 30: the Head."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Head",
        subtitle="The twentieth path, the path of the word crowned",
        scenes=_scenes(),
        entry="approach",
    )
