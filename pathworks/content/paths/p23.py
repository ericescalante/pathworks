"""Path Twenty-three -- the Water; mem; the thirteenth path, "The Hanged Man".

The Golden Dawn assigns Path 23 to the letter Mem (מים, the water) and to the
element Water -- under the tarot key The Hanged Man, "[Cups] Queens"
("Stable I.", intelligence "Stable I.", mystic number 276, colour "Deep
blue"). Its connections, per Table XII, join the spheres of Geburah (5) and
Hod (8): the thirteenth path, the path of the word dissolved.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 23


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 23: the Water."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows deep and cold as you climb the thirteenth path. "
                "There is a sound of waves here, and a sense of depth, and the "
                "stair is made of the tide that has been listened to.",
                "\n\nYou are climbing the thirteenth path, the path of the "
                "Water. The Water stands before you, and it is not a barrier "
                "but a depth, and the depth is made of the way through. The "
                "Water has no form to argue with; the Water is what a vessel "
                "promises, and the vessel is what the Water has waited for.",
                "\n\nThe air of the thirteenth path is the air of the gateway. "
                "Here, where the stair sinks and the blue deepens, the "
                "dissolving has been waiting since before the first rain fell. "
                "The Water walks before you, and the walking is the teaching, "
                "and the teaching is the water that has taken every shape, "
                "including the shape of the path you are about to walk.",
            ],
            choices=[
                choose("Walk forward, and meet the Water", "the_water"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_water": scene(
            "the_water",
            title="The Water, who is also the depth",
            text=[
                "The Water stands before you, and the Water is the depth. It is "
                "born of the dark, and it knows no bottom. It has only one "
                "strength, and its name is Stability.",
                "\n\nThe Water speaks with a voice that is the sound of waves "
                "moving under stone. Its eyes are two deep blues, and in them "
                "you see the thirteenth secret: that the form itself is the "
                "dissolving, and the dissolving is also the form.",
                "\n\nThe Water says: I am the letter that is also the way in. I "
                "am the depth that is also the path. I am the vessel that has "
                "no shape without me. What would you have me teach you?",
                "\n\nAnd you understand, standing in the deep cold air, that "
                "the Water does not teach. The Water remembers. The thirteenth "
                "secret was always yours, and it has been waiting since before "
                "the first rain fell, and it is waiting for you now, at the "
                "end of the path, the way water waits at the lowest place.",
            ],
            choices=[
                choose("\u201cTeach me the thirteenth secret, O Water.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the thirteenth "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["mem", "water", "depth", "way"],
            on_success="riddle",
            on_failure="the_water",
            hint="The water is the thirteenth letter of the Hebrew alphabet. "
                 "What is it that takes every shape, and that a vessel only "
                 "exists to promise?",
            attempts=3,
            give_up="the_water",
            scene_id="gate",
            title="The Gate of the Water",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no shape, yet I take every shape. I have no voice, "
                   "yet I speak. I am the thing that dissolves and keeps "
                   "dissolving. What am I?",
            accepts=["the water", "water", "the depth", "depth",
                     "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you pour. A vessel is only my promise. What am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Water",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Water asks: what is the thirteenth secret, the one you "
                   "must carry with you up the Tree?",
            accepts=["the way", "the depth", "the water", "the path",
                     "the stability"],
            on_success="peak",
            on_failure="riddle",
            hint="The Water said it has only one strength, and its name is "
                 "Stability. What is the thirteenth secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Water",
        ),

        "peak": scene(
            "peak",
            title="The Thirteenth Secret, spoken",
            text=[
                "The Water speaks again, and its voice is the sound of waves "
                "moving under stone:",
                "\n\n\u201cYou have learned the thirteenth secret, and you have "
                "passed through the thirteenth gate. The thirteenth path is "
                "behind you, and the rest of the Tree of Life lies before "
                "you.\u201d",
                "\n\nAnd you understand, standing in the deep cold air, that "
                "the thirteenth secret is this: the form itself is the "
                "dissolving, and the dissolving is also the form. The depth is "
                "the thirteenth secret, and the secret is yours, and the "
                "secret is the way in, and the way in is the way out, and the "
                "way out is the way in, and the water has no shape without the "
                "promise of the vessel.",
                "\n\nThe air grows deep and cold, and the cold air becomes the "
                "air of the next path, the path of the Fish, the path of the "
                "fourteenth secret, the path of the Tree of Life.",
                "\n\nThe Water bows its head, and steps aside, and the stair "
                "to the next path rises before you, into the deep cold air, "
                "into the silence that is not silence but the tide that has "
                "been waiting for the moon.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_23"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_23": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 23: the Water."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Water",
        subtitle="The thirteenth path, the path of the word dissolved",
        scenes=_scenes(),
        entry="approach",
    )
