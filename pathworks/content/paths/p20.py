"""Path Twenty -- the Hand; yod; the tenth path, "The Hermit".

The Golden Dawn assigns Path 20 to the letter Yod (יוד, the hand) and to the
planet Virgo -- under the tarot key The Hermit ("I. of Will", intelligence
"I. of Will", mystic number 210, colour "Green, yellowish"). Its connections,
per Table XII, join the spheres of Chesed (4) and Tiphereth (6): the tenth
path, the path of the word given.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 20


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 20: the Hand."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows green and still as you climb the tenth path. "
                "There is a scent of open fields here, and a sense of giving, "
                "and the stair is made of the point that has not yet moved.",
                "\n\nYou are climbing the tenth path, the path of the Hand. The "
                "Hand stands before you, and it is not a barrier but a giving, "
                "and the giving is made of the way through. The Hand has no "
                "wall to argue with; the Hand is what a wall promises, and the "
                "wall is what the Hand has waited for.",
                "\n\nThe air of the tenth path is the air of the gateway. "
                "Here, where the stair narrows and the green deepens, the "
                "giving has been waiting since before the first stone was laid. "
                "The Hand walks before you, and the walking is the teaching, "
                "and the teaching is the hand that has no gift until it learns "
                "to open.",
            ],
            choices=[
                choose("Walk forward, and meet the Hand", "the_hand"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_hand": scene(
            "the_hand",
            title="The Hand, who is also the giving",
            text=[
                "The Hand stands before you, and the Hand is the giving. It is "
                "born of the space between, and it knows no holding. It has "
                "only one purpose, and its name is Opening.",
                "\n\nThe Hand speaks with a voice that is the sound of a palm "
                "unclosing after a long sleep. Its eyes are two yellow greens, "
                "and in them you see the tenth secret: that every hand is a "
                "promise that there is a thing to give, and that the promise is "
                "kept by the giving.",
                "\n\nThe Hand says: I am the letter that is also the way in. I "
                "am the giving that is also the path. I am the opening that "
                "has no gift without me. What would you have me teach you?",
                "\n\nAnd you understand, standing in the green still air, that "
                "the Hand does not teach. The Hand remembers. The tenth secret "
                "was always yours, and it has been waiting since before the "
                "first stone was laid, and it is waiting for you now, at the "
                "end of the path, the way a palm waits for the gift.",
            ],
            choices=[
                choose("\u201cTeach me the tenth secret, O Hand.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the tenth "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["yod", "hand", "giving", "way"],
            on_success="riddle",
            on_failure="the_hand",
            hint="The hand is the tenth letter of the Hebrew alphabet. What "
                 "is it that gives, and that a palm only exists to promise?",
            attempts=3,
            give_up="the_hand",
            scene_id="gate",
            title="The Gate of the Hand",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no voice, yet I give. I have no wings, yet I "
                   "climb. I am the thing that holds the gift and the gift "
                   "itself. What am I?",
            accepts=["the hand", "hand", "the giving", "giving",
                     "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you open to give. A palm is only my promise. What "
                 "am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Hand",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Hand asks: what is the tenth secret, the one you must "
                   "carry with you up the Tree?",
            accepts=["the way", "the giving", "the hand", "the path",
                     "the opening"],
            on_success="peak",
            on_failure="riddle",
            hint="The Hand said it has only one purpose, and its name is "
                 "Opening. What is the tenth secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Hand",
        ),

        "peak": scene(
            "peak",
            title="The Tenth Secret, spoken",
            text=[
                "The Hand speaks again, and its voice is the sound of a palm "
                "unclosing after a long sleep:",
                "\n\n\u201cYou have learned the tenth secret, and you have "
                "passed through the tenth gate. The tenth path is behind you, "
                "and the rest of the Tree of Life lies before you.\u201d",
                "\n\nAnd you understand, standing in the green still air, that "
                "the tenth secret is this: every hand is a promise that there "
                "is a thing to give, and the promise is kept by the giving. The "
                "opening is the tenth secret, and the secret is yours, and the "
                "secret is the way in, and the way in is the way out, and the "
                "way out is the way in, and the hand has no gift without the "
                "promise of the gift.",
                "\n\nThe air grows green and still, and the still air becomes "
                "the air of the next path, the path of the Palm, the path of "
                "the eleventh secret, the path of the Tree of Life.",
                "\n\nThe Hand bows its head, and steps aside, and the stair "
                "to the next path rises before you, into the green still air, "
                "into the silence that is not silence but the giving that has "
                "been waiting for the gift.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_20"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_20": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 20: the Hand."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Hand",
        subtitle="The tenth path, the path of the word given",
        scenes=_scenes(),
        entry="approach",
    )
