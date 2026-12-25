"""Path Twenty-two -- the Ox Goad; lamed; the twelfth path, "Justice".

The Golden Dawn assigns Path 22 to the letter Lamed (למד, the ox goad) and to
the planet Libra -- under the tarot key Justice ("Faithful I.", intelligence
"Faithful I.", mystic number 253, colour "Emerald green"). Its connections,
per Table XII, join the spheres of Geburah (5) and Tiphereth (6): the twelfth
path, the path of the word driven.

The module exposes ``build()`` and returns a fully formed
:class:`~pathworks.content.base.Journey`.
"""

from __future__ import annotations

from typing import Dict

from ..base import Journey, Scene, choose, scene
from ._helpers import riddle, gate, trial, parting, build_journey


_PATH_NUMBER = 22


def _scenes() -> Dict[str, Scene]:
    """The scene graph for Path 22: the Ox Goad."""
    return {
        "approach": scene(
            "approach",
            title="The Approach",
            text=[
                "The air grows green and balanced as you climb the twelfth "
                "path. There is a scent of turned earth here, and a sense of "
                "driving, and the stair is made of the point that has been "
                "raised.",
                "\n\nYou are climbing the twelfth path, the path of the Ox "
                "Goad. The Goad stands before you, and it is not a barrier but "
                "a driving, and the driving is made of the way through. The "
                "Goad has no wall to argue with; the Goad is what a wall "
                "promises, and the wall is what the Goad has waited for.",
                "\n\nThe air of the twelfth path is the air of the gateway. "
                "Here, where the stair narrows and the green deepens, the "
                "driving has been waiting since before the first field was "
                "planted. The Goad walks before you, and the walking is the "
                "teaching, and the teaching is the goad that has no ox until it "
                "learns to move.",
            ],
            choices=[
                choose("Walk forward, and meet the Ox Goad", "the_goad"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "the_goad": scene(
            "the_goad",
            title="The Ox Goad, who is also the driving",
            text=[
                "The Goad stands before you, and the Goad is the driving. It is "
                "born of the space between, and it knows no standing still. It "
                "has only one purpose, and its name is Moving.",
                "\n\nThe Goad speaks with a voice that is the sound of iron "
                "raised over a field that has never been turned. Its eyes are "
                "two emerald greens, and in them you see the twelfth secret: "
                "that every goad is a promise that there is a field to turn, "
                "and that the promise is kept by the driving.",
                "\n\nThe Goad says: I am the letter that is also the way in. I "
                "am the driving that is also the path. I am the moving that "
                "has no ox without me. What would you have me teach you?",
                "\n\nAnd you understand, standing in the green balanced air, "
                "that the Goad does not teach. The Goad remembers. The "
                "twelfth secret was always yours, and it has been waiting since "
                "before the first field was planted, and it is waiting for you "
                "now, at the end of the path, the way a goad waits for the "
                "ox.",
            ],
            choices=[
                choose("\u201cTeach me the twelfth secret, O Goad.\u201d", "gate"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "gate": gate(
            number=_PATH_NUMBER,
            prompt="Speak the word that opens the gate. What is the twelfth "
                   "letter of the alphabet, and what does it stand for?",
            accepts=["lamed", "goad", "driving", "way"],
            on_success="riddle",
            on_failure="the_goad",
            hint="The goad is the twelfth letter of the Hebrew alphabet. What "
                 "is it that drives, and that an ox only exists to promise?",
            attempts=3,
            give_up="the_goad",
            scene_id="gate",
            title="The Gate of the Ox Goad",
        ),

        "riddle": riddle(
            number=_PATH_NUMBER,
            prompt="I have no point, yet I drive. I have no voice, yet I "
                   "urge. I am the thing that turns the field and keeps the "
                   "field. What am I?",
            accepts=["the goad", "goad", "the driving", "driving",
                     "the way", "way"],
            on_success="trial",
            on_failure="gate",
            hint="I am what you raise to turn. An ox is only my promise. What "
                 "am I?",
            attempts=3,
            give_up="gate",
            scene_id="riddle",
            title="The Riddle of the Ox Goad",
        ),

        "trial": trial(
            number=_PATH_NUMBER,
            prompt="The Goad asks: what is the twelfth secret, the one you "
                   "must carry with you up the Tree?",
            accepts=["the way", "the driving", "the goad", "the path",
                     "the moving"],
            on_success="peak",
            on_failure="riddle",
            hint="The Goad said it has only one purpose, and its name is "
                 "Moving. What is the twelfth secret?",
            attempts=3,
            give_up="riddle",
            scene_id="trial",
            title="The Trial of the Ox Goad",
        ),

        "peak": scene(
            "peak",
            title="The Twelfth Secret, spoken",
            text=[
                "The Goad speaks again, and its voice is the sound of iron "
                "raised over a field that has never been turned:",
                "\n\n\u201cYou have learned the twelfth secret, and you have "
                "passed through the twelfth gate. The twelfth path is behind "
                "you, and the rest of the Tree of Life lies before you.\u201d",
                "\n\nAnd you understand, standing in the green balanced air, "
                "that the twelfth secret is this: every goad is a promise that "
                "there is a field to turn, and the promise is kept by the "
                "driving. The moving is the twelfth secret, and the secret is "
                "yours, and the secret is the way in, and the way in is the "
                "way out, and the way out is the way in, and the goad has no "
                "ox without the promise of the ox.",
                "\n\nThe air grows green and balanced, and the balanced air "
                "becomes the air of the next path, the path of the Water, the "
                "path of the thirteenth secret, the path of the Tree of Life.",
                "\n\nThe Goad bows its head, and steps aside, and the stair "
                "to the next path rises before you, into the green balanced "
                "air, into the silence that is not silence but the driving "
                "that has been waiting for the ox.",
            ],
            choices=[
                choose("Walk forward, to the parting of the ways", "parting_22"),
                choose("Return to the Middle of the Tree", "hub"),
            ],
        ),

        "parting_22": parting(_PATH_NUMBER),
    }


def build() -> Journey:
    """Return the journey for Path 22: the Ox Goad."""
    return build_journey(
        number=_PATH_NUMBER,
        title="The Path of the Ox Goad",
        subtitle="The twelfth path, the path of the word driven",
        scenes=_scenes(),
        entry="approach",
    )
