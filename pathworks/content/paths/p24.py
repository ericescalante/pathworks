"""Path Twenty-four -- the Fish; nun; the fourteenth path, "Death".

The Golden Dawn assigns Path 24 to the letter Nun (נון, the fish) and to the
planet Scorpio -- under the tarot key Death ("Imaginative I.", intelligence
"Imaginative I.", mystic number 300, colour "Green blue"). Its connections,
per Table XII, join the spheres of Tiphereth (6) and Netzach (7): the "
fourteenth path, the path of the word sunk.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 24


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 24: the Fish."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows blue and deep as you climb the fourteenth path. "
                "There is a sound of waves here, and a sense of sinking, and "
                "the stair is made of the descent that has been taken.",
                "\n\nYou are climbing the fourteenth path, the path of the "
                "Fish. The Fish stands before you, and it is not a barrier but "
                "a descent, and the descent is made of the way through. The "
                "Fish has no wall to argue with; the Fish is what a wall "
                "promises, and the wall is what the Fish has waited for.",
                "\n\nThe air of the fourteenth path is the air of the gateway. "
                "Here, where the stair sinks and the blue green deepens, the "
                "sinking has been waiting since before the first river fell. "
                "The Fish walks before you, and the walking is the teaching, "
                "and the teaching is the fish that has no depth until it "
                "learns to sink.",
            ],
            choices=[
                choose("Walk forward, and meet the Fish", "the_fish"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_fish": scene(
            "the_fish",
            title="The Fish, who is also the descent",
            text=[
                "The Fish stands before you, and the Fish is the descent. It is "
                "born of the deep, and it knows no surface. It has only one "
                "strength, and its name is Sinking.",
                "\n\nThe Fish speaks with a voice that is the sound of water "
                "closing over stone. Its eyes are two green blues, and in them "
                "you see the fourteenth secret: that every fish is a promise "
                "that there is a deeper place, and that the promise is kept by "
                "the sinking.",
                "\n\nThe Fish says: I am the letter that is also the way in. I "
                "am the descent that is also the path. I am the depth that has "
                "no surface without me. What would you have me teach you?",
                "\n\nAnd you understand, standing in the blue green air, that "
                "the Fish does not teach. The Fish remembers. The fourteenth "
                "secret was always yours, and it has been waiting since before "
                "the first river fell, and it is waiting for you now, at the "
                "end of the path, the way a fish waits for the deep.",
            ],
            choices=[
                choose("\u201cTeach me the fourteenth secret, O Fish.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the fourteenth "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["nun", "fish", "descent", "way"],
            on_success="riddle",
            on_failure="the_fish",
            hint="The fish is the fourteenth letter of the Hebrew alphabet. "
                 "What is it that sinks, and that a river only exists to "
                 "promise?",
            attempts=3,
            give_up="the_fish",
            scene_id="gate",
            title="The Gate of the Fish",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no fins, yet I swim. I have no voice, yet I "
                   "descend. I am the thing that sinks and keeps sinking. "
                   "What am I?",
            accepts=["the fish", "fish", "the descent", "descent",
                     "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you lower. A net is only my promise. What am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Fish",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Fish asks: what is the fourteenth secret, the one you "
                   "must carry with you up the Tree?",
            accepts=["the way", "the descent", "the fish", "the path",
                     "the sinking"],
            on_success="peak",
            on_failure="riddle",
            hint="The Fish said it has only one strength, and its name is "
                 "Sinking. What is the fourteenth secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Fish",
        ),

        "peak": scene(
            "peak",
            title="The Fourteenth Secret, spoken",
            text=[
                "The Fish speaks again, and its voice is the sound of water "
                "closing over stone:",
                "\n\n\u201cYou have learned the fourteenth secret, and you have "
                "passed through the fourteenth gate. The fourteenth path is "
                "behind you, and the rest of the Tree of Life lies before "
                "you.\u201d",
                "\n\nAnd you understand, standing in the blue green air, that "
                "the fourteenth secret is this: every fish is a promise that "
                "there is a deeper place, and the promise is kept by the "
                "sinking. The descent is the fourteenth secret, and the secret "
                "is yours, and the secret is the way in, and the way in is the "
                "way out, and the way out is the way in, and the fish has no "
                "surface without the promise of the surface.",
                "\n\nThe air grows blue and deep, and the deep air becomes the "
                "air of the next path, the path of the Prop, the path of the "
                "fifteenth secret, the path of the Tree of Life.",
                "\n\nThe Fish bows its head, and steps aside, and the stair "
                "to the next path rises before you, into the blue green air, "
                "into the silence that is not silence but the depth that has "
                "been waiting for the stone.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_24"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_24": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 24: the Fish."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Fish",
        subtitle="The fourteenth path, the path of the word sunk",
        scenes=_scenes(),
        entry="approach",
    )
