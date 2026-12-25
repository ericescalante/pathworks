"""Path Thirteen -- the Camel; gimel; element of Luna, "The High Priestess".

The Golden Dawn assigns Path 13 to the letter Gimel (גמל, the camel) and to the
planet Luna -- under the tarot key The High Priestess ("Uniting I.",
intelligence "Uniting I.", mystic number 91, colour "Blue"). Its connections,
per Table XII, join the spheres of Kether (1) and Chesed (6): the path of the
third leap, the path of the word made silence.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 13


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 13: the Camel."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows deep and heavy as you climb the third path. "
                "There is a sound of water here, and a sense of depth, and "
                "the stair is made of silence that has been listened to.",
                "\n\nYou are climbing the third path, the path of the Camel. "
                "The Camel stands before you, and it is not a beast of burden "
                "but a beast of patience, and the patience is made of the "
                "water that has remembered every shape it has taken.",
                "\n\nThe water of the third path is the first memory. Here, "
                "where the stair sinks and the depth deepens, the water has "
                "remembered every shape: the shape of the cloud, the shape of "
                "the river, the shape of the tear. The Camel walks before you, "
                "and the walking is the teaching, and the teaching is the water "
                "that has learned every shape, including the shape of the path "
                "you are about to walk.",
            ],
            choices=[
                choose("Walk forward, and meet the Camel", "the_camel"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_camel": scene(
            "the_camel",
            title="The Camel, who is also the walker",
            text=[
                "The Camel stands before you, and the Camel is the walker. It "
                "is born of the dark, and it knows the way. It has only one "
                "strength, and its name is Persistence. Persistence has no "
                "tongue until it learns to walk.",
                "\n\nThe Camel speaks with a voice that is the sound of water "
                "moving under stone. Its eyes are two blues, and in them you "
                "see the third secret: that the walk itself is the destination, "
                "and the destination is also a walk.",
                "\n\nThe Camel says: I am the letter that is also the way. I "
                "am the walker that is also the road. I am the water that "
                "remembers every shape. What would you have me teach you?",
                "\n\nAnd you understand, standing in the deep heavy air, that "
                "the Camel does not teach. The Camel remembers. The third "
                "secret was always yours, and it has been walking ahead of you "
                "since before you were born, and it is waiting for you now, at "
                "the end of the path, the way water waits at the lowest place. "
                "Patience is the strength that comes from never stopping.",
            ],
            choices=[
                choose("\u201cTeach me the third secret, O Camel.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the third "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["gimel", "camel", "way", "path"],
            on_success="riddle",
            on_failure="the_camel",
            hint="The camel is the third letter of the Hebrew alphabet. What "
                 "animal is known for walking long distances, and for the "
                 "way it remembers the path?",
            attempts=3,
            give_up="the_camel",
            scene_id="gate",
            title="The Gate of the Camel",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no legs, yet I walk. I have no voice, yet I speak. "
                   "I have no form, yet I am seen. I am the way and the "
                   "truth. What am I?",
            accepts=["the way", "the path", "the truth", "the life"],
            on_success="trial",
            on_failure="gate",
            hint="I am what moves forward, even when there is no road. I am "
                 "the walk that has no end. What am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Camel",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Camel asks: what is the third secret, the one you "
                   "must carry with you up the Tree?",
            accepts=["persistence", "the way", "the walk", "the road"],
            on_success="peak",
            on_failure="riddle",
            hint="The Camel said it has only one strength, and its name is "
                 "Persistence. What is the third secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Camel",
        ),

        "peak": scene(
            "peak",
            title="The Third Secret, spoken",
            text=[
                "The Camel speaks again, and its voice is the sound of water "
                "moving under stone:",
                "\n\n\u201cYou have learned the third secret, and you have "
                "passed through the third gate. The third path is behind you, "
                "and the rest of the Tree of Life lies before you.\u201d",
                "\n\nAnd you understand, standing in the deep heavy air, that "
                "the third secret is this: the walk itself is the destination, "
                "and the destination is also a walk. The way is the third "
                "secret, and the way is yours, and the way is the water that "
                "has taken every shape, and the shapes are the shapes of the "
                "path, and the path is the path that has never ended, because "
                "the path is the walking.",
                "\n\nThe air grows deep and heavy, and the deep air becomes "
                "the air of the next path, the path of the Man, the path of "
                "the fourth secret, the path of the Tree of Life.",
                "\n\nThe Camel bows its head, and steps aside, and the stair "
                "to the next path rises before you, into the deep heavy air, "
                "into the silence that is not silence but the water that has "
                "remembered every shape it has taken.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_13"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_13": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 13: the Camel."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Camel",
        subtitle="The third path, the path of the water",
        scenes=_scenes(),
        entry="approach",
    )
