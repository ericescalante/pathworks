"""Path Eighteen -- the Fence; cheth; the eighth path, "The Chariot".

The Golden Dawn assigns Path 18 to the letter Cheth (חית, the fence) and to
the planet Cancer -- under the tarot key The Chariot ("I. of the House of
Influence", intelligence "I. of the House of Influence", mystic number 171,
colour "Amber"). Its connections, per Table XII, join the spheres of Binah (3)
and Geburah (5): the eighth path, the path of the word surrounded.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 18


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 18: the Fence."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows amber and warm as you climb the eighth path. "
                "There is a scent of enclosing fields here, and a sense of "
                "keeping, and the stair is made of the hedge that has been "
                "planted.",
                "\n\nYou are climbing the eighth path, the path of the Fence. "
                "The Fence stands before you, and it is not a barrier but a "
                "keeping, and the keeping is made of the way through. The Fence "
                "has no wall to argue with; the Fence is what a wall promises, "
                "and the wall is what the Fence has waited for.",
                "\n\nThe air of the eighth path is the air of the gateway. "
                "Here, where the stair narrows and the amber deepens, the "
                "keeping has been waiting since before the first field was "
                "fenced. The Fence walks before you, and the walking is the "
                "teaching, and the teaching is the hedge that has no gate until "
                "it learns to open.",
            ],
            choices=[
                choose("Walk forward, and meet the Fence", "the_fence"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_fence": scene(
            "the_fence",
            title="The Fence, who is also the keeping",
            text=[
                "The Fence stands before you, and the Fence is the keeping. It "
                "is born of the space between, and it knows no loose ground. It "
                "has only one purpose, and its name is Enclosing.",
                "\n\nThe Fence speaks with a voice that is the sound of thorns "
                "growing into a hedge that has never been broken. Its eyes are "
                "two amber yellows, and in them you see the eighth secret: "
                "that every fence is a promise that there is a next field, and "
                "that the promise is kept by the enclosing.",
                "\n\nThe Fence says: I am the letter that is also the way in. I "
                "am the keeping that is also the path. I am the hedge that has "
                "no gate without me. What would you have me teach you?",
                "\n\nAnd you understand, standing in the amber warm air, that "
                "the Fence does not teach. The Fence remembers. The eighth "
                "secret was always yours, and it has been waiting since before "
                "the first field was planted, and it is waiting for you now, at "
                "the end of the path, the way a hedge waits for the gardener.",
            ],
            choices=[
                choose("\u201cTeach me the eighth secret, O Fence.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the eighth "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["cheth", "fence", "keeping", "way"],
            on_success="riddle",
            on_failure="the_fence",
            hint="The fence is the eighth letter of the Hebrew alphabet. What "
                 "is it that encloses, and that a field only exists to promise?",
            attempts=3,
            give_up="the_fence",
            scene_id="gate",
            title="The Gate of the Fence",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no thorns, yet I keep. I have no voice, yet I "
                   "guard. I am the line between the field and the road, and "
                   "I am the promise that the field will stay. What am I?",
            accepts=["the fence", "fence", "the keeping", "keeping",
                     "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you plant to enclose. A gate is only my promise. "
                 "What am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Fence",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Fence asks: what is the eighth secret, the one you must "
                   "carry with you up the Tree?",
            accepts=["the way", "the keeping", "the fence", "the path",
                     "the enclosing"],
            on_success="peak",
            on_failure="riddle",
            hint="The Fence said it has only one purpose, and its name is "
                 "Enclosing. What is the eighth secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Fence",
        ),

        "peak": scene(
            "peak",
            title="The Eighth Secret, spoken",
            text=[
                "The Fence speaks again, and its voice is the sound of thorns "
                "growing into a hedge that has never been broken:",
                "\n\n\u201cYou have learned the eighth secret, and you have "
                "passed through the eighth gate. The eighth path is behind you, "
                "and the rest of the Tree of Life lies before you.\u201d",
                "\n\nAnd you understand, standing in the amber warm air, that "
                "the eighth secret is this: every fence is a promise that there "
                "is a next field, and the promise is kept by the enclosing. The "
                "keeping is the eighth secret, and the secret is yours, and "
                "the secret is the way in, and the way in is the way out, and "
                "the way out is the way in, and the hedge has no gate without "
                "the promise of the gate.",
                "\n\nThe air grows amber and warm, and the warm air becomes "
                "the air of the next path, the path of the Serpent, the path "
                "of the ninth secret, the path of the Tree of Life.",
                "\n\nThe Fence bows its head, and steps aside, and the stair "
                "to the next path rises before you, into the amber warm air, "
                "into the silence that is not silence but the keeping that has "
                "been waiting for the gardener.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_18"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_18": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 18: the Fence."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Fence",
        subtitle="The eighth path, the path of the word surrounded",
        scenes=_scenes(),
        entry="approach",
    )
