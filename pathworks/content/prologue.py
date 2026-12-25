"""The prologue: the mundane world before the supernatural begins.

The requirements are explicit -- the game "should start with a mundane narrative
from the physical world, then because of an event, the supernatural journeys
begin." So this module is the ordinary world: a late shift, a locked study, a
letter that shouldn't exist. The event that follows is quiet, not violent; the
Tree does not announce itself. It simply begins.

The prologue is a single :class:`~pathworks.content.base.Journey` whose scene
graph ends by handing the player to the hub. It is deliberately short -- the
long journeys lie ahead -- but it must feel real, because the supernatural is
only frightening when the mundane has been established first.
"""

from __future__ import annotations

from .base import Journey, scene, choose, challenge


def build() -> Journey:
    """Return the prologue journey."""
    return Journey(
        number=0,
        title="The Letter",
        subtitle="All journeys begin in the world of things.",
        scenes=_scenes(),
        entry="desk",
    )


def _scenes():
    """The prologue's scene graph."""
    return {
        "desk": scene(
            "desk",
            title="The Desk",
            text=[
                "The lamp has been on for eleven hours. You know, because you "
                "counted the hours the way you count everything when you are "
                "alone in the study: the small, useless arithmetic of a person "
                "trying to remain calm.",
                "\n\nOutside, the city is doing what it does at this hour -- "
                "the low electrical hum of ten million people pretending to "
                "sleep. Your own hum is the refrigerator, the traffic on the "
                "river, the building settling into its own foundations.",
                "\n\nYou are a translator. It is not a glamorous trade, but it "
                "has been good to you: a room of your own, a lamp that does not "
                "flicker, a locked door, and the silence to think in. On the "
                "desk in front of you lies the reason you are still awake.",
            ],
            choices=[
                choose("Read the letter again", "letter"),
                choose("Look out at the city", "city"),
                choose("Try the lock on the door", "lock"),
            ],
        ),

        "letter": scene(
            "letter",
            title="The Letter",
            text=[
                "The paper is old. Not old the way pulp is old, turning yellow "
                "and brittle, but old the way a river is old -- it has been "
                "somewhere else and carried something with it. The envelope is "
                "postmarked with a town you have never heard of, and the "
                "return address is a room you have never seen.",
                "\n\nThe letter itself is written in a hand you almost "
                "recognise. Not the letters themselves -- you have seen these "
                "a thousand times in the languages you translate -- but the "
                "way the hand moves, the way it decides where the word ends "
                "and the silence begins.",
                "\n\nIt reads, in its entirety:",
                "\n\n    YOU HAVE BEEN SELECTED. THE WORK IS NOT YOURS. "
                "THE WORK IS OLD, AND IT IS WAITING. COME AND SEE WHAT "
                "HAS BEEN KEPT.",
                "\n\nThere is no signature. There is a seal, pressed in red "
                "wax at the bottom, and the seal shows a tree -- not a "
                "picture of a tree, but a tree the way a diagram shows a "
                "machine: ten circles, twenty-two lines, and nothing in "
                "between.",
            ],
            choices=[
                choose("Take the letter", "pocket"),
                choose("Set the letter down", "desk"),
                choose("Read it aloud", "aloud"),
            ],
        ),

        "city": scene(
            "city",
            title="The City",
            text=[
                "You do not really look; you simply register. The city at "
                "this hour is a machine for hiding people. The lights are on "
                "in windows where someone is weeping, and off in windows "
                "where someone is finally, finally sleeping.",
                "\n\nA siren lifts its single note and drops it. The river "
                "below does not reflect the light; it simply carries it "
                "past, the way it carries everything -- the boats, the "
                "bottles, the silt of the upstream world.",
                "\n\nYou notice, distantly, that the siren has not changed "
                "its note. It has been holding the same note for some time, "
                "the way a held breath is held.",
            ],
            choices=[
                choose("Return to the desk", "desk"),
                choose("Listen to the siren", "siren"),
            ],
        ),

        "siren": scene(
            "siren",
            title="The Siren",
            text=[
                "You listen. The note does not waver. It is not a sound so "
                "much as a fact -- the way gravity is a fact, the way the "
                "number seven is a fact -- and it goes on being true whether "
                "or not anyone is there to hear it.",
                "\n\nAnd yet someone is there to hear it, and you wonder, "
                "for the first time, whether the sound is coming from the "
                "city at all -- or from somewhere the city is merely "
                "pointing at, the way a finger points at a door.",
            ],
            choices=[
                choose("Return to the desk", "desk"),
            ],
        ),

        "lock": scene(
            "lock",
            title="The Lock",
            text=[
                "The lock is an old thing. Brass, the way brass is old when "
                "it has been polished by a nervous hand. It does not need "
                "a key; it needs a word.",
                "\n\nYou try the word you always try, the word you invented "
                "as a child and have never told anyone. The lock does not "
                "answer. The lock has never once answered. You are not sure "
                "it has ever been asked.",
            ],
            choices=[
                choose("Return to the desk", "desk"),
                choose("Try the word again", "lock"),
            ],
        ),

        "pocket": scene(
            "pocket",
            title="The Pocket",
            text=[
                "You fold the letter and put it in your pocket. The paper is "
                "warm, which it should not be. Paper does not become warm "
                "from being read; paper becomes warm from being held by "
                "someone who is afraid.",
                "\n\nYou tell yourself you are afraid because the letter is "
                "strange. But the letter is only a letter. The fear is "
                "yours, and it has been there for some time, the way "
                "water is there before you notice it is wet.",
            ],
            choices=[
                choose("Return to the desk", "desk"),
            ],
        ),

        "aloud": scene(
            "aloud",
            title="The Reading",
            text=[
                "You read the letter aloud. Your own voice sounds wrong to "
                "you, as if someone else has been reading the words a "
                "fraction of a second before you, and you are only catching "
                "up.",
                "\n\n    YOU HAVE BEEN SELECTED. THE WORK IS NOT YOURS. "
                "THE WORK IS OLD, AND IT IS WAITING. COME AND SEE WHAT "
                "HAS BEEN KEPT.",
                "\n\nAs the last word leaves your mouth, the lamp above you "
                "does not flicker. It has not flickered in eleven hours. But "
                "for a moment -- perhaps a second, perhaps longer -- the "
                "flame bends toward you, the way a head bends toward a "
                "speaker, and the shadow it casts on the wall is not the "
                "shadow of a person at all.",
                "\n\nThe shadow is a tree. Ten circles. Twenty-two lines. "
                "And nothing in between.",
            ],
            choices=[
                choose("Close your eyes", "event"),
                choose("Open your hand", "event"),
            ],
        ),

        "event": scene(
            "event",
            title="The Event",
            text=[
                "The room does not change. That is the part you will remember "
                "afterwards, when you are trying to explain: the room does "
                "not change. The air does not thicken. The light does not "
                "bend. The letter simply stops being a letter and becomes a "
                "door, and you have been holding the door all along, and "
                "you have not noticed, because you have been reading.",
                "\n\nThe tree is in the room. Not a picture, not a shadow, "
                "not a memory. A tree the size of a cathedral, invisible "
                "at its top and invisible at its root, and you cannot see "
                "where it begins because it does not begin where you would "
                "say a tree begins.",
                "\n\nTwenty-two lines of light run through it, each one "
                "humming a different note, and the notes are not sounds. "
                "The notes are the way the tree looks at you.",
            ],
            choices=[
                choose("Step through", "threshold"),
            ],
        ),

        "threshold": scene(
            "threshold",
            title="The Threshold",
            text=[
                "You step through the letter. Or the letter steps through "
                "you. At this speed the difference is not something you "
                "will be able to name later, and later you will want very "
                "much to name it.",
                "\n\nThe study is gone. The city is gone. The river, the "
                "siren, the eleven hours, the lamp -- all of it is gone, "
                "and you are standing on a path of pale yellow light that "
                "runs through emptiness like a thread pulled from a "
                "needle, and the emptiness is not empty, because it is "
                "watching.",
                "\n\nA voice -- you will insist later that it was not a "
                "voice, that it came from the tree and not from anywhere "
                "else, but you will be wrong, because a voice is a way to "
                "say a thing -- a voice speaks:",
            ],
            choices=[
                choose("Answer", "voice"),
            ],
        ),

        "voice": scene(
            "voice",
            title="The Voice",
            text=[
                "\"YOU HAVE COME FAR,\" it says, "
                "and you notice -- even now, even here, even as the "
                "path below you hums with its ten circles and its "
                "twenty-two roads -- that it does not ask you a question. "
                "It tells you what you are, the way the river tells the "
                "boat what it is, and the boat, for its part, has never "
                "argued.",
                "\n\n\"WALK THE TREE,\" it says. \"TEN SPHERES. "
                "TWENTY-TWO ROADS. THE TREE IS OLD, AND IT IS WAITING. "
                "AND YOU, BEING YOUNG AND BEING FOOLISH, HAVE COME TO "
                "ASK IT WHAT HAS BEEN KEPT.\"",
                "\n\nThe tree pulses. The light runs through it, and the "
                "light is not light, it is the number of the things you "
                "have come to see, and you have not yet begun to see "
                "them, and you will not stop seeing them, and this is the "
                "first thing you will learn about the Tree, later, when "
                "you are trying to remember: that it does not ask you to "
                "come, and it does not ask you to stay, and it does not "
                "care.",
            ],
            choices=[
                choose("Take the first path", "hub"),
            ],
        ),

        "hub": scene(
            "hub",
            title="The Turning",
            text=[
                "The emptiness becomes a path. The path becomes a door. The "
                "door becomes a room you have never seen, and the room is "
                "waiting for you, and you will spend the rest of your life "
                "learning whether it has been waiting for you, or whether "
                "you have simply been waiting for it, and the waiting is "
                "the thing you will carry with you, and the carrying is "
                "the thing you will not be able to put down.",
                "\n\nYou are at the beginning. The Tree is ahead. The "
                "Tree is behind. The Tree is all around, and it is waiting, "
                "and it has always been waiting, and you have only just "
                "begun.",
            ],
            choices=[
                choose("Enter the Tree of Life", "begin"),
            ],
        ),

        "begin": scene(
            "begin",
            title="The First Step",
            text=[
                "The Tree of Life unfolds before you. Ten circles of light, "
                "twenty-two roads of humming glass, and the whole of it "
                "waiting for your first step.",
                "\n\nThe voice -- the tree, the voice, whatever it was -- "
                "speaks once more, and this time it is not a command. It "
                "is an invitation.",
                "\n\n\"WHICH PATH DO YOU WALK?\"",
            ],
            choices=[
                choose("Walk the path", "start"),
            ],
        ),

        "start": scene(
            "start",
            title="The Beginning",
            text=[
                "You step onto the first path. The Tree of Life accepts you, "
                "and the long work of the ascent begins.",
            ],
            choices=[],
        ),
    }
