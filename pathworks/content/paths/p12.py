"""Path Twelve -- the House; beth; element of Mercury, "The Juggler".

The Golden Dawn assigns Path 12 to the letter Beth (בית, the house) and to the
planet Mercury -- under the tarot key The Juggler ("I. of Transparency",
intelligence "I. of Transparency", mystic number 78, colour "Yellow"). Its
connections, per Table XII, join the spheres of Kether (1) and Binah (3):
the path of the second leap, the path of the word made flesh.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 12


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 12: the House."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows cold and sharp as you climb the second path. "
                "There is a taste of metal here, and a smell of ozone, and "
                "the stair is made of silence that has been spoken.",
                "\n\nYou are climbing the second path, the path of the House. "
                "The House stands before you, and it is not a building but a "
                "threshold, and the threshold is made of the word that "
                "transforms.",
                "\n\nThe air of the second path is the air of the word. Here, "
                "where the stair narrows and the cold sharpens, the word has "
                "already been spoken: the word that made the house, the word "
                "that made the temple, the word that made the door. The House "
                "waits behind its threshold, and the threshold is made of the "
                "word, and the word is made of the letter, and the letter is "
                "the second letter of the alphabet, the letter that is also the "
                "door.",
            ],
            choices=[
                choose("Walk forward, and enter the House", "the_house"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_house": scene(
            "the_house",
            title="The House, which is also the Temple",
            text=[
                "The House stands before you, and the House is the Temple. It "
                "is built of the four elements, and its foundation is the "
                "word that was spoken before the universe was. It has no "
                "walls, only the suggestion of walls -- a hint of direction, "
                "a sense of up and down that the floor itself argues with.",
                "\n\nThe House speaks with a voice that is the sound of many "
                "voices speaking at once, each one saying a different word, "
                "and all of them saying the same thing. Its eyes are two "
                "yellows, and in them you see the second secret: that the "
                "word was made flesh, and the flesh was made word.",
                "\n\nThe House says: I am the letter that is also the door. "
                "I am the house that is also the temple. I am the word that "
                "is also the silence. What would you have me teach you?",
                "\n\nAnd you understand, standing before the threshold, that "
                "the House does not teach. The House remembers. The second "
                "secret was always yours, hidden in plain sight, the way a "
                "door is always open to one who knows the word. The word "
                "carries the secret, and the word remembers, and the word is "
                "patient, and the word is waiting for you to speak it aloud.",
            ],
            choices=[
                choose("\u201cTeach me the second secret, O House.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the second "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["beth", "house", "door", "temple"],
            on_success="riddle",
            on_failure="the_house",
            hint="The house is the second letter of the Hebrew alphabet. What "
                 "is a structure that has walls but also suggests their absence?",
            attempts=3,
            give_up="the_house",
            scene_id="gate",
            title="The Gate of the House",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no foundation, yet I stand. I have no form, yet I "
                   "am seen. I am the first and the last. I am the alpha and "
                   "the omega. What am I?",
            accepts=["the word", "the logos", "the promise"],
            on_success="trial",
            on_failure="gate",
            hint="I am what was spoken before the universe was. I am the word "
                 "that made flesh. What is the word?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the House",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The House asks: what is the second secret, the one you "
                   "must carry with you up the Tree?",
            accepts=["the word", "transparency", "the house", "the temple"],
            on_success="peak",
            on_failure="riddle",
            hint="The House said it is the word that was made flesh. What is "
                 "the second secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the House",
        ),

        "peak": scene(
            "peak",
            title="The Second Secret, spoken",
            text=[
                "The House speaks again, and its voice is the sound of many "
                "voices speaking at once:",
                "\n\n\u201cYou have learned the second secret, and you have "
                "passed through the second gate. The second path is behind "
                "you, and the rest of the Tree of Life lies before you.\u201d",
                "\n\nAnd you understand, standing in the cold sharp air, that "
                "the second secret is this: the word that was spoken before "
                "the universe was has not stopped being spoken. Every mouth "
                "that speaks is one of its mouths. Every ear that hears is one "
                "of its ears. The word is the second secret, and the secret is "
                "yours, and you are the house in which the word has learned to "
                "speak.",
                "\n\nThe air grows cold and sharp, and the cold air becomes "
                "the air of the next path, the path of the Camel, the path of "
                "the third secret, the path of the Tree of Life.",
                "\n\nThe House bows its head, and steps aside, and the stair "
                "to the next path rises before you, into the cold sharp air, "
                "into the silence that is not silence but the word before it "
                "was spoken.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_12"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_12": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 12: the House."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the House",
        subtitle="The second path, the path of the word",
        scenes=_scenes(),
        entry="approach",
    )
