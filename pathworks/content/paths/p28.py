"""Path Twenty-eight -- the Fish-hook; tzaddi; the eighteenth path, "The Star".

The Golden Dawn assigns Path 28 to the letter Tzaddi (צדי, the fish-hook) and
to the planet Aquarius -- under the tarot key The Star ("Natural I.",
intelligence "Natural I.", mystic number 406, colour "Violet"). Its
connections, per Table XII, join the spheres of Netzach (7) and Yesod (9):
the eighteenth path, the path of the word caught.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 28


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 28: the Fish-hook."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows violet and deep as you climb the eighteenth "
                "path. There is a sense of reaching here, and a sense of "
                "catching, and the stair is made of the line that has been "
                "lowered.",
                "\n\nYou are climbing the eighteenth path, the path of the "
                "Fish-hook. The Hook stands before you, and it is not a barrier "
                "but a catching, and the catching is made of the way through. "
                "The Hook has no wall to argue with; the Hook is what a wall "
                "promises, and the wall is what the Hook has waited for.",
                "\n\nThe air of the eighteenth path is the air of the "
                "gateway. Here, where the stair darkens and the violet deepens, "
                "the catching has been waiting since before the first water "
                "poured. The Hook walks before you, and the walking is the "
                "teaching, and the teaching is the hook that has no line until "
                "it learns to hold.",
            ],
            choices=[
                choose("Walk forward, and meet the Fish-hook", "the_hook"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_hook": scene(
            "the_hook",
            title="The Fish-hook, who is also the catching",
            text=[
                "The Fish-hook stands before you, and the Fish-hook is the "
                "catching. It is born of the space between, and it knows no "
                "empty water. It has only one purpose, and its name is "
                "Holding.",
                "\n\nThe Fish-hook speaks with a voice that is the sound of "
                "iron bending toward stone that has never been caught. Its eyes "
                "are two violets, and in them you see the eighteenth secret: "
                "that every hook is a promise that there is a thing caught, and "
                "that the promise is kept by the holding.",
                "\n\nThe Fish-hook says: I am the letter that is also the way "
                "in. I am the catching that is also the path. I am the holding "
                "that has no line without me. What would you have me teach you?",
                "\n\nAnd you understand, standing in the violet deep air, that "
                "the Fish-hook does not teach. The Fish-hook remembers. The "
                "eighteenth secret was always yours, and it has been waiting "
                "since before the first water poured, and it is waiting for "
                "you now, at the end of the path, the way a hook waits for "
                "the deep.",
            ],
            choices=[
                choose("\u201cTeach me the eighteenth secret, O Fish-hook.\u201d",
                      "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the eighteenth "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["tzaddi", "fish-hook", "hook", "catching"],
            on_success="riddle",
            on_failure="the_hook",
            hint="The fish-hook is the eighteenth letter of the Hebrew "
                 "alphabet. What is it that catches, and that a line only "
                 "exists to promise?",
            attempts=3,
            give_up="the_hook",
            scene_id="gate",
            title="The Gate of the Fish-hook",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no barb, yet I hold. I have no voice, yet I catch. "
                   "I am the thing that lowers into the deep and keeps what "
                   "it has caught. What am I?",
            accepts=["the fish-hook", "fish-hook", "hook", "the catching",
                     "catching", "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you lower to catch. A line is only my promise. "
                 "What am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Fish-hook",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Fish-hook asks: what is the eighteenth secret, the one "
                   "you must carry with you up the Tree?",
            accepts=["the way", "the catching", "the hook", "the path",
                     "the holding"],
            on_success="peak",
            on_failure="riddle",
            hint="The Fish-hook said it has only one purpose, and its name is "
                 "Holding. What is the eighteenth secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Fish-hook",
        ),

        "peak": scene(
            "peak",
            title="The Eighteenth Secret, spoken",
            text=[
                "The Fish-hook speaks again, and its voice is the sound of "
                "iron bending toward stone that has never been caught:",
                "\n\n\u201cYou have learned the eighteenth secret, and you have "
                "passed through the eighteenth gate. The eighteenth path is "
                "behind you, and the rest of the Tree of Life lies before "
                "you.\u201d",
                "\n\nAnd you understand, standing in the violet deep air, that "
                "the eighteenth secret is this: every hook is a promise that "
                "there is a thing caught, and the promise is kept by the "
                "holding. The catching is the eighteenth secret, and the "
                "secret is yours, and the secret is the way in, and the way in "
                "is the way out, and the way out is the way in, and the hook "
                "has no line without the promise of the line.",
                "\n\nThe air grows violet and deep, and the deep air becomes "
                "the air of the next path, the path of the Back of Head, the "
                "path of the nineteenth secret, the path of the Tree of Life.",
                "\n\nThe Fish-hook bows its head, and steps aside, and the "
                "stair to the next path rises before you, into the violet deep "
                "air, into the silence that is not silence but the holding "
                "that has been waiting for the deep.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_28"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_28": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 28: the Fish-hook."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Fish-hook",
        subtitle="The eighteenth path, the path of the word caught",
        scenes=_scenes(),
        entry="approach",
    )
