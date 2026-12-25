"""Path Twenty-nine -- the Back of Head; qoph; the nineteenth path, "The Moon".

The Golden Dawn assigns Path 29 to the letter Qoph (קוף, the back of the
head) and to the planet Pisces -- under the tarot key The Moon ("Corporeal
I.", intelligence "Corporeal I.", mystic number 435, colour "Crimson (ultra
violet)"). Its connections, per Table XII, join the spheres of Netzach (7) and
Malkuth (10): the nineteenth path, the path of the word remembered.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 29


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 29: the Back of Head."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows crimson and turning as you climb the "
                "nineteenth path. There is a scent of the field after rain "
                "here, and a sense of looking back, and the stair is made of "
                "the step that has been taken.",
                "\n\nYou are climbing the nineteenth path, the path of the "
                "Back of Head. The Nape stands before you, and it is not a "
                "barrier but a remembering, and the remembering is made of "
                "the way through. The Nape has no wall to argue with; the "
                "Nape is what a wall promises, and the wall is what the Nape "
                "has waited for.",
                "\n\nThe air of the nineteenth path is the air of the "
                "gateway. Here, where the stair darkens and the crimson "
                "ultraviolet deepens, the remembering has been waiting since "
                "before the first step was taken. The Nape walks before you, "
                "and the walking is the teaching, and the teaching is the "
                "nape that has no turn until it learns to look back.",
            ],
            choices=[
                choose("Walk forward, and meet the Nape", "the_nape"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_nape": scene(
            "the_nape",
            title="The Nape, who is also the remembering",
            text=[
                "The Nape stands before you, and the Nape is the remembering. "
                "It is born of the space between, and it knows no forgetting. "
                "It has only one purpose, and its name is Turning.",
                "\n\nThe Nape speaks with a voice that is the sound of stone "
                "turning to face the way it came. Its eyes are two crimsons, "
                "and in them you see the nineteenth secret: that every nape "
                "is a promise that there is a thing remembered, and that the "
                "promise is kept by the turning.",
                "\n\nThe Nape says: I am the letter that is also the way in. "
                "I am the remembering that is also the path. I am the turn "
                "that has no step without me. What would you have me teach "
                "you?",
                "\n\nAnd you understand, standing in the crimson turning air, "
                "that the Nape does not teach. The Nape remembers. The "
                "nineteenth secret was always yours, and it has been waiting "
                "since before the first step was taken, and it is waiting for "
                "you now, at the end of the path, the way a nape waits for "
                "the turn.",
            ],
            choices=[
                choose("\u201cTeach me the nineteenth secret, O Nape.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the "
                   "nineteenth letter of the alphabet, and what does it stand "
                   "for?",
            accepts=["qoph", "nape", "back of head", "remembering"],
            on_success="riddle",
            on_failure="the_nape",
            hint="The nape is the nineteenth letter of the Hebrew alphabet. "
                 "What is it that remembers, and that a step only exists to "
                 "promise?",
            attempts=3,
            give_up="the_nape",
            scene_id="gate",
            title="The Gate of the Back of Head",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no face, yet I look back. I have no voice, yet I "
                   "remember. I am the thing that turns toward what has been, "
                   "and keeps what has been turned. What am I?",
            accepts=["the nape", "nape", "the back of head", "back of head",
                     "the remembering", "remembering", "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you turn to see. A step is only my promise. What "
                 "am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Back of Head",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Nape asks: what is the nineteenth secret, the one you "
                   "must carry with you up the Tree?",
            accepts=["the way", "the remembering", "the nape", "the path",
                     "the turning"],
            on_success="peak",
            on_failure="riddle",
            hint="The Nape said it has only one purpose, and its name is "
                 "Turning. What is the nineteenth secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Back of Head",
        ),

        "peak": scene(
            "peak",
            title="The Nineteenth Secret, spoken",
            text=[
                "The Nape speaks again, and its voice is the sound of stone "
                "turning to face the way it came:",
                "\n\n\u201cYou have learned the nineteenth secret, and you have "
                "passed through the nineteenth gate. The nineteenth path is "
                "behind you, and the rest of the Tree of Life lies before "
                "you.\u201d",
                "\n\nAnd you understand, standing in the crimson turning air, "
                "that the nineteenth secret is this: every nape is a promise "
                "that there is a thing remembered, and the promise is kept by "
                "the turning. The remembering is the nineteenth secret, and "
                "the secret is yours, and the secret is the way in, and the "
                "way in is the way out, and the way out is the way in, and "
                "the nape has no step without the promise of the step.",
                "\n\nThe air grows crimson and turning, and the turning air "
                "becomes the air of the next path, the path of the Head, the "
                "path of the twentieth secret, the path of the Tree of Life.",
                "\n\nThe Nape bows its head, and steps aside, and the stair "
                "to the next path rises before you, into the crimson turning "
                "air, into the silence that is not silence but the remembering "
                "that has been waiting for the turn.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_29"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_29": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 29: the Back of Head."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Back of Head",
        subtitle="The nineteenth path, the path of the word remembered",
        scenes=_scenes(),
        entry="approach",
    )
