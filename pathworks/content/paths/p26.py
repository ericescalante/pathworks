"""Path Twenty-six -- the Eye; ayin; the sixteenth path, "The Devil".

The Golden Dawn assigns Path 26 to the letter Ayin (עין, the eye) and to the
planet Capricornus -- under the tarot key The Devil ("Renovating I.",
intelligence "Renovating I.", mystic number 351, colour "Indigo"). Its
connections, per Table XII, join the spheres of Tiphereth (6) and Hod (8):
the sixteenth path, the path of the word seen.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 26


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 26: the Eye."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows indigo and watching as you climb the sixteenth "
                "path. There is a sense of being seen here, and a sense of "
                "seeing, and the stair is made of the gaze that has not yet "
                "blinking.",
                "\n\nYou are climbing the sixteenth path, the path of the "
                "Eye. The Eye stands before you, and it is not a barrier but a "
                "seeing, and the seeing is made of the way through. The Eye "
                "has no wall to argue with; the Eye is what a wall promises, "
                "and the wall is what the Eye has waited for.",
                "\n\nThe air of the sixteenth path is the air of the gateway. "
                "Here, where the stair darkens and the indigo deepens, the "
                "seeing has been waiting since before the first light was "
                "poured. The Eye walks before you, and the walking is the "
                "teaching, and the teaching is the eye that has no lid until "
                "it learns to open.",
            ],
            choices=[
                choose("Walk forward, and meet the Eye", "the_eye"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_eye": scene(
            "the_eye",
            title="The Eye, who is also the seeing",
            text=[
                "The Eye stands before you, and the Eye is the seeing. It is "
                "born of the space between, and it knows no blind spot. It has "
                "only one purpose, and its name is Opening.",
                "\n\nThe Eye speaks with a voice that is the sound of light "
                "falling on stone that has never been seen. Its eyes are two "
                "indigos, and in them you see the sixteenth secret: that every "
                "eye is a promise that there is a thing seen, and that the "
                "promise is kept by the seeing.",
                "\n\nThe Eye says: I am the letter that is also the way in. I "
                "am the seeing that is also the path. I am the opening that "
                "has no blind spot without me. What would you have me teach "
                "you?",
                "\n\nAnd you understand, standing in the indigo watching air, "
                "that the Eye does not teach. The Eye remembers. The sixteenth "
                "secret was always yours, and it has been waiting since before "
                "the first light was poured, and it is waiting for you now, at "
                "the end of the path, the way an eye waits for the light.",
            ],
            choices=[
                choose("\u201cTeach me the sixteenth secret, O Eye.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the sixteenth "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["ayin", "eye", "seeing", "way"],
            on_success="riddle",
            on_failure="the_eye",
            hint="The eye is the sixteenth letter of the Hebrew alphabet. What "
                 "is it that sees, and that a light only exists to promise?",
            attempts=3,
            give_up="the_eye",
            scene_id="gate",
            title="The Gate of the Eye",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no lid, yet I blink. I have no body, yet I see. I "
                   "am the thing that watches and keeps watching. What am I?",
            accepts=["the eye", "eye", "the seeing", "seeing",
                     "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you open to see. A lid is only my promise. What "
                 "am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Eye",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Eye asks: what is the sixteenth secret, the one you "
                   "must carry with you up the Tree?",
            accepts=["the way", "the seeing", "the eye", "the path",
                     "the opening"],
            on_success="peak",
            on_failure="riddle",
            hint="The Eye said it has only one purpose, and its name is "
                 "Opening. What is the sixteenth secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Eye",
        ),

        "peak": scene(
            "peak",
            title="The Sixteenth Secret, spoken",
            text=[
                "The Eye speaks again, and its voice is the sound of light "
                "falling on stone that has never been seen:",
                "\n\n\u201cYou have learned the sixteenth secret, and you have "
                "passed through the sixteenth gate. The sixteenth path is "
                "behind you, and the rest of the Tree of Life lies before "
                "you.\u201d",
                "\n\nAnd you understand, standing in the indigo watching air, "
                "that the sixteenth secret is this: every eye is a promise that "
                "there is a thing seen, and the promise is kept by the "
                "seeing. The opening is the sixteenth secret, and the secret "
                "is yours, and the secret is the way in, and the way in is the "
                "way out, and the way out is the way in, and the eye has no "
                "lid without the promise of the lid.",
                "\n\nThe air grows indigo and watching, and the watching air "
                "becomes the air of the next path, the path of the Mouth, the "
                "path of the seventeenth secret, the path of the Tree of Life.",
                "\n\nThe Eye bows its head, and steps aside, and the stair "
                "to the next path rises before you, into the indigo watching "
                "air, into the silence that is not silence but the seeing "
                "that has been waiting for the light.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_26"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_26": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 26: the Eye."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Eye",
        subtitle="The sixteenth path, the path of the word seen",
        scenes=_scenes(),
        entry="approach",
    )
