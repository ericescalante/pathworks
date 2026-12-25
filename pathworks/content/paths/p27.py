"""Path Twenty-seven -- the Mouth; pe; the seventeenth path, "The House of God".

The Golden Dawn assigns Path 27 to the letter Pe (פה, the mouth) and to the
planet Mars -- under the tarot key The House of God ("Exciting I.",
intelligence "Exciting I.", mystic number 378, colour "Scarlet"). Its
connections, per Table XII, join the spheres of Netzach (7) and Hod (8): the "
seventeenth path, the path of the word spoken.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 27


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 27: the Mouth."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows scarlet and speaking as you climb the "
                "seventeenth path. There is a taste of words here, and a sense "
                "of opening, and the stair is made of the breath that has not "
                "yet been spoken.",
                "\n\nYou are climbing the seventeenth path, the path of the "
                "Mouth. The Mouth stands before you, and it is not a barrier "
                "but a speaking, and the speaking is made of the way through. "
                "The Mouth has no wall to argue with; the Mouth is what a wall "
                "promises, and the wall is what the Mouth has waited for.",
                "\n\nThe air of the seventeenth path is the air of the "
                "gateway. Here, where the stair narrows and the scarlet "
                "deepens, the speaking has been waiting since before the first "
                "word was spoken. The Mouth walks before you, and the walking "
                "is the teaching, and the teaching is the mouth that has no "
                "tongue until it learns to speak.",
            ],
            choices=[
                choose("Walk forward, and meet the Mouth", "the_mouth"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_mouth": scene(
            "the_mouth",
            title="The Mouth, who is also the speaking",
            text=[
                "The Mouth stands before you, and the Mouth is the speaking. It "
                "is born of the space between, and it knows no silence. It has "
                "only one purpose, and its name is Opening.",
                "\n\nThe Mouth speaks with a voice that is the sound of breath "
                "leaving a vessel that has never been closed. Its eyes are two "
                "scarlets, and in them you see the seventeenth secret: that "
                "every mouth is a promise that there is a thing spoken, and "
                "that the promise is kept by the speaking.",
                "\n\nThe Mouth says: I am the letter that is also the way in. I "
                "am the speaking that is also the path. I am the opening that "
                "has no silence without me. What would you have me teach you?",
                "\n\nAnd you understand, standing in the scarlet speaking air, "
                "that the Mouth does not teach. The Mouth remembers. The "
                "seventeenth secret was always yours, and it has been waiting "
                "since before the first word was spoken, and it is waiting for "
                "you now, at the end of the path, the way a mouth waits for "
                "the breath.",
            ],
            choices=[
                choose("\u201cTeach me the seventeenth secret, O Mouth.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the seventeenth "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["pe", "mouth", "speaking", "way"],
            on_success="riddle",
            on_failure="the_mouth",
            hint="The mouth is the seventeenth letter of the Hebrew alphabet. "
                 "What is it that speaks, and that a tongue only exists to "
                 "promise?",
            attempts=3,
            give_up="the_mouth",
            scene_id="gate",
            title="The Gate of the Mouth",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no tongue, yet I speak. I have no voice, yet I "
                   "open. I am the thing that lets the word out, and keeps "
                   "the word in. What am I?",
            accepts=["the mouth", "mouth", "the speaking", "speaking",
                     "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you open to speak. A tongue is only my promise. "
                 "What am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Mouth",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Mouth asks: what is the seventeenth secret, the one "
                   "you must carry with you up the Tree?",
            accepts=["the way", "the speaking", "the mouth", "the path",
                     "the opening"],
            on_success="peak",
            on_failure="riddle",
            hint="The Mouth said it has only one purpose, and its name is "
                 "Opening. What is the seventeenth secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Mouth",
        ),

        "peak": scene(
            "peak",
            title="The Seventeenth Secret, spoken",
            text=[
                "The Mouth speaks again, and its voice is the sound of breath "
                "leaving a vessel that has never been closed:",
                "\n\n\u201cYou have learned the seventeenth secret, and you "
                "have passed through the seventeenth gate. The seventeenth path "
                "is behind you, and the rest of the Tree of Life lies before "
                "you.\u201d",
                "\n\nAnd you understand, standing in the scarlet speaking air, "
                "that the seventeenth secret is this: every mouth is a promise "
                "that there is a thing spoken, and the promise is kept by the "
                "speaking. The opening is the seventeenth secret, and the "
                "secret is yours, and the secret is the way in, and the way in "
                "is the way out, and the way out is the way in, and the mouth "
                "has no silence without the promise of the silence.",
                "\n\nThe air grows scarlet and speaking, and the speaking air "
                "becomes the air of the next path, the path of the Fish-hook, "
                "the path of the eighteenth secret, the path of the Tree of "
                "Life.",
                "\n\nThe Mouth bows its head, and steps aside, and the stair "
                "to the next path rises before you, into the scarlet speaking "
                "air, into the silence that is not silence but the breath "
                "that has been waiting for the word.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_27"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_27": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 27: the Mouth."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Mouth",
        subtitle="The seventeenth path, the path of the word spoken",
        scenes=_scenes(),
        entry="approach",
    )
