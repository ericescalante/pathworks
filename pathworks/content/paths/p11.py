"""Path Eleven -- the Ox; aleph; element of air, "hot and moist".

The Golden Dawn assigns Path 11 to the letter Aleph (אלף, the ox) and to the
element of air -- "hot and moist" -- under the tarot key The Fool
("Scintillating I.", intelligence "Scintillating I.", mystic number 66,
colour "Bright pale yellow"). Its connections, per Table XII, join the
spheres of Kether (1) and Chokmah (2): the first path of the ladder, the
path of the initial leap, the breath before the first word.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 11


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 11: the Ox."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows thin and bright as you climb the first path. "
                "There is no dust here. There is no weight. The stair is made "
                "of breath, and the breath is made of light.",
                "\n\nYou are climbing the first path, the path of the Ox. The "
                "Ox walks before you, and you follow it up the stair, through "
                "the bright pale yellow, through the thinning air, through the "
                "silence that is not silence but the held breath of the "
                "universe before it spoke.",
                "\n\nThe air is the first element, and the first element is "
                "the rarest: it is the element that carries the voice. Here, "
                "where the air is thin and bright, the voice has not yet learned "
                "to speak. The Ox walks before you into the silence, and the "
                "silence is not empty. It is full of the first word, the word "
                "that was spoken before the universe was, the word that is "
                "still being spoken, the word that will never stop being spoken.",
            ],
            choices=[
                choose("Walk forward, and follow the Ox up the stair", "the_ox"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_ox": scene(
            "the_ox",
            title="The Ox, who is also the child",
            text=[
                "The Ox stands before you, and the Ox is the child. It is born "
                "of the dark, and it knows no light. It has only one strength, "
                "and its name is Need.",
                "\n\nThe Ox speaks with a voice that is the sound of stone "
                "turning in a mountain. Its eyes are two bright pale yellows, "
                "and in them you see the first secret: that the universe was "
                "spoken into being, and that the first word was not a word but "
                "a breath.",
                "\n\nThe Ox says: I am the first letter of the alphabet. I am "
                "the breath before the word. I am the air that carries the "
                "voice. What would you have me teach you?",
                "\n\nAnd you understand, standing in the thin bright air, that "
                "the Ox is not teaching you. The Ox is reminding you. The first "
                "secret was always yours. It was spoken before you were born, "
                "and it will be spoken again after you are gone. The air carries "
                "it, and the air remembers, and the air is patient, and the air "
                "is waiting for you to remember it too.",
            ],
            choices=[
                choose("\u201cTeach me the first secret, O Ox.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the first "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["aleph", "ox", "bull", "calf"],
            on_success="riddle",
            on_failure="the_ox",
            hint="The ox is the first letter of the Hebrew alphabet. What "
                 "animal is often associated with strength and stubbornness?",
            attempts=3,
            give_up="the_ox",
            scene_id="gate",
            title="The Gate of the Ox",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no tongue, yet I speak. I have no breath, yet I "
                   "live. I am the first, and the last. I am the beginning "
                   "and the end. What am I?",
            accepts=["air", "breath", "wind", "spirit"],
            on_success="trial",
            on_failure="gate",
            hint="I am the element that carries voice. I am what you breathe "
                 "when you speak. What is the first element?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Ox",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Ox asks: what is the first secret, the one you must "
                   "carry with you up the Tree?",
            accepts=["need", "strength", "the ox", "silence"],
            on_success="peak",
            on_failure="riddle",
            hint="The Ox said it has only one strength, and its name is Need. "
                 "What did the Ox say it has?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Ox",
        ),

        "peak": scene(
            "peak",
            title="The First Secret, spoken",
            text=[
                "The Ox speaks again, and its voice is the sound of the "
                "mountain turning:",
                "\n\n\u201cYou have learned the first secret, and you have "
                "passed through the first gate. The first path is behind you, "
                "and the rest of the Tree of Life lies before you.\u201d",
                "\n\nAnd you understand, standing in the thin bright air, that "
                "the first secret is this: the universe was spoken into being, "
                "and the first word was not a word but a breath. The breath is "
                "the first secret, and the breath is yours, and the breath is "
                "the air that carries the voice, and the voice is the voice that "
                "speaks the word, and the word is the word that was spoken before "
                "the universe was.",
                "\n\nThe air grows thin and bright, and the thinning air "
                "becomes the air of the next path, the path of the Camel, the "
                "path of the second secret, the path of the Tree of Life.",
                "\n\nThe Ox bows its head, and steps aside, and the stair to "
                "the next path rises before you, into the bright pale yellow, "
                "into the thinning air, into the silence that is not silence "
                "but the held breath of the universe before it spoke.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_11"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_11": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 11: the Ox."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Ox",
        subtitle="The first path, the path of the breath",
        scenes=_scenes(),
        entry="approach",
    )
