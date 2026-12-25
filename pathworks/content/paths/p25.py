"""Path Twenty-five -- the Prop; samekh; the fifteenth path, "Temperance".

The Golden Dawn assigns Path 25 to the letter Samekh (סמך, the prop) and to
the planet Sagittarius -- under the tarot key Temperance ("I. of Probation or
Tentative One", intelligence "I. of Probation or Tentative One", mystic number
325, colour "Blue"). Its connections, per Table XII, join the spheres of
Tiphereth (6) and Yesod (9): the fifteenth path, the path of the word held.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 25


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 25: the Prop."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows blue and steady as you climb the fifteenth "
                "path. There is a scent of leaning timber here, and a sense of "
                "holding, and the stair is made of the support that has not "
                "moved.",
                "\n\nYou are climbing the fifteenth path, the path of the "
                "Prop. The Prop stands before you, and it is not a barrier but "
                "a holding, and the holding is made of the way through. The "
                "Prop has no wall to argue with; the Prop is what a wall "
                "promises, and the wall is what the Prop has waited for.",
                "\n\nThe air of the fifteenth path is the air of the gateway. "
                "Here, where the stair steadies and the blue deepens, the "
                "holding has been waiting since before the first beam was laid. "
                "The Prop walks before you, and the walking is the teaching, "
                "and the teaching is the prop that has no weight until it "
                "learns to stand.",
            ],
            choices=[
                choose("Walk forward, and meet the Prop", "the_prop"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_prop": scene(
            "the_prop",
            title="The Prop, who is also the holding",
            text=[
                "The Prop stands before you, and the Prop is the holding. It is "
                "born of the space between, and it knows no falling. It has "
                "only one purpose, and its name is Standing.",
                "\n\nThe Prop speaks with a voice that is the sound of timber "
                "set against stone that has never been moved. Its eyes are two "
                "blues, and in them you see the fifteenth secret: that every "
                "prop is a promise that there is a thing held, and that the "
                "promise is kept by the standing.",
                "\n\nThe Prop says: I am the letter that is also the way in. I "
                "am the holding that is also the path. I am the standing that "
                "has no wall without me. What would you have me teach you?",
                "\n\nAnd you understand, standing in the blue steady air, that "
                "the Prop does not teach. The Prop remembers. The fifteenth "
                "secret was always yours, and it has been waiting since before "
                "the first beam was laid, and it is waiting for you now, at "
                "the end of the path, the way a prop waits for the weight.",
            ],
            choices=[
                choose("\u201cTeach me the fifteenth secret, O Prop.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the fifteenth "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["samekh", "prop", "holding", "way"],
            on_success="riddle",
            on_failure="the_prop",
            hint="The prop is the fifteenth letter of the Hebrew alphabet. "
                 "What is it that holds, and that a beam only exists to "
                 "promise?",
            attempts=3,
            give_up="the_prop",
            scene_id="gate",
            title="The Gate of the Prop",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no arms, yet I hold. I have no voice, yet I stand. "
                   "I am the thing that lets the weight be carried, and keeps "
                   "the weight carried. What am I?",
            accepts=["the prop", "prop", "the holding", "holding",
                     "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you lean on. A wall is only my promise. What am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Prop",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Prop asks: what is the fifteenth secret, the one you "
                   "must carry with you up the Tree?",
            accepts=["the way", "the holding", "the prop", "the path",
                     "the standing"],
            on_success="peak",
            on_failure="riddle",
            hint="The Prop said it has only one purpose, and its name is "
                 "Standing. What is the fifteenth secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Prop",
        ),

        "peak": scene(
            "peak",
            title="The Fifteenth Secret, spoken",
            text=[
                "The Prop speaks again, and its voice is the sound of timber "
                "set against stone that has never been moved:",
                "\n\n\u201cYou have learned the fifteenth secret, and you have "
                "passed through the fifteenth gate. The fifteenth path is "
                "behind you, and the rest of the Tree of Life lies before "
                "you.\u201d",
                "\n\nAnd you understand, standing in the blue steady air, that "
                "the fifteenth secret is this: every prop is a promise that "
                "there is a thing held, and the promise is kept by the "
                "standing. The holding is the fifteenth secret, and the secret "
                "is yours, and the secret is the way in, and the way in is the "
                "way out, and the way out is the way in, and the prop has no "
                "wall without the promise of the wall.",
                "\n\nThe air grows blue and steady, and the steady air becomes "
                "the air of the next path, the path of the Eye, the path of "
                "the sixteenth secret, the path of the Tree of Life.",
                "\n\nThe Prop bows its head, and steps aside, and the stair "
                "to the next path rises before you, into the blue steady air, "
                "into the silence that is not silence but the holding that has "
                "been waiting for the weight.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_25"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_25": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 25: the Prop."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Prop",
        subtitle="The fifteenth path, the path of the word held",
        scenes=_scenes(),
        entry="approach",
    )
