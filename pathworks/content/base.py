"""The content model: the data structures every path is written against.

This module is deliberately free of any game-engine behaviour. It only defines
the *shape* of the story: :class:`Scene`, :class:`Choice`, :class:`Challenge`
and :class:`Journey`. The engine (``pathworks.engine.game``) knows how to walk
a scene graph; the content only has to say what is in it.

Design notes
------------

A *Journey* is one Path of the Tree (numbered 11-32) -- or, for the prologue
and the hub, a special unnumbered "journey" that opens the game. Each Journey
owns a dict of :class:`Scene` nodes and an entry scene id.

A :class:`Scene` is either *narrative* (a stretch of prose followed by a list
of :class:`Choice` leads) or *interactive* (a :class:`Challenge` the player
must answer). The scene graph is a directed graph: choices point at other scene
ids, and a challenge resolves to a success or failure scene.

The engine never invents content; it only renders scenes, reads input, and
advances the graph.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional

__all__ = ["Choice", "Challenge", "Scene", "Journey"]


# ---------------------------------------------------------------------------
# A single option the player may pick from inside a scene.
# ---------------------------------------------------------------------------

@dataclass
class Choice:
    """One lead out of a scene.

    ``label``    the text shown to the player (also what they may type).
    ``target``   the id of the scene this choice leads to. The empty string
                means "stay here" (used for choices that only change state).
    ``hide_if_taken``  if True and the player has already solved the scene's
                challenge, the choice is no longer offered (so the riddle is
                not repeated).
    """

    label: str
    target: str = ""
    hide_if_taken: bool = False


# ---------------------------------------------------------------------------
# An interactive riddle or puzzle embedded in a scene.
# ---------------------------------------------------------------------------

@dataclass
class Challenge:
    """A question the player must answer to advance.

    ``accepts``      a list of normalised answer strings. Matching is
                    case-insensitive and ignores punctuation, and accepts a
                    candidate if any accepted answer is a substring of the
                    player's input (so "the ox" matches "an ox" and "ox"
                    alone, but "oxen" does not match "ox" unless listed).
    ``on_success``   the scene id to move to on a correct answer.
    ``on_failure``   the scene id to move to on a wrong answer (often a loop
                    back to the choice, so the player can try again).
    ``hint``         a nudge the player may ask for.
    ``attempts``     how many wrong guesses before :attr:`give_up` fires; 0
                    means unlimited.
    ``give_up``      scene id when runs of wrong guesses are exhausted (empty
                    string means "keep trying").
    """

    prompt: str
    accepts: List[str] = field(default_factory=list)
    on_success: str = ""
    on_failure: str = ""
    hint: str = ""
    attempts: int = 0
    give_up: str = ""


# ---------------------------------------------------------------------------
# A node in the scene graph.
# ---------------------------------------------------------------------------

@dataclass
class Scene:
    """A single node: prose plus the leads out of it.

    ``title``   a short display name (defaults to the scene id if empty).
    ``text``    the narrative prose, either a single string or a list of
                paragraphs.
    ``choices`` a list of :class:`Choice` leads. Empty when the scene is a
                pure challenge or an exit.
    ``challenge``  an optional :class:`Challenge`. When present, the scene is
                interactive and the player's input is read as an answer.
    ``once``    if True, the scene may only be entered once per playthrough
                (used for returning to the hub between paths).
    """

    scene_id: str
    title: str = ""
    text: object = ""  # str | List[str]
    choices: List[Choice] = field(default_factory=list)
    challenge: Optional[Challenge] = None
    once: bool = False

    def paragraphs(self) -> List[str]:
        """Return the scene text as a list of paragraphs."""
        if isinstance(self.text, str):
            return [p for p in self.text.split("\n\n") if p.strip()]
        return [p for p in self.text if p and p.strip()]


# ---------------------------------------------------------------------------
# A Journey: the whole scene graph for one path (or the prologue / hub).
# ---------------------------------------------------------------------------

@dataclass
class Journey:
    """A complete, self-contained scene graph.

    ``number``   the Path number (11-32), or 0 for the prologue and hub.
    ``title``    the shown title, e.g. "The Path of the Ox".
    ``subtitle`` a one-line epithet beneath the title.
    ``scenes``   the scene nodes keyed by id.
    ``entry``    the id of the scene the journey begins on.
    """

    number: int
    title: str
    subtitle: str = ""
    scenes: Dict[str, Scene] = field(default_factory=dict)
    entry: str = ""

    def scene(self, scene_id: str) -> Scene:
        """Return the named scene, or raise if it does not exist.

        Raising here is a bug in the content, not a player error, so it is
        worth an exception: a typo'd scene id should crash at author time.
        """
        if scene_id not in self.scenes:
            raise KeyError(f"Journey {self.number!r} has no scene {scene_id!r}")
        return self.scenes[scene_id]

    def all_ids(self) -> List[str]:
        """Return every scene id in the journey, for validation / tooling."""
        return list(self.scenes.keys())


# ---------------------------------------------------------------------------
# A small builder so content authors can declare scenes concisely.
# ---------------------------------------------------------------------------

def scene(scene_id: str,
         title: str = "",
         text: object = "",
         choices: Optional[List[Choice]] = None,
         challenge: Optional[Challenge] = None,
         once: bool = False) -> Scene:
    """Convenience constructor for a :class:`Scene`."""
    return Scene(
        scene_id=scene_id,
        title=title or scene_id,
        text=text,
        choices=choices or [],
        challenge=challenge,
        once=once,
    )


def choose(label: str, target: str, hide_if_taken: bool = False) -> Choice:
    """Convenience constructor for a :class:`Choice`."""
    return Choice(label=label, target=target, hide_if_taken=hide_if_taken)


def challenge(prompt: str,
              accepts: List[str],
              on_success: str,
              on_failure: str = "",
              hint: str = "",
              attempts: int = 0,
              give_up: str = "") -> Challenge:
    """Convenience constructor for a :class:`Challenge`."""
    return Challenge(
        prompt=prompt,
        accepts=accepts,
        on_success=on_success,
        on_failure=on_failure,
        hint=hint,
        attempts=attempts,
        give_up=give_up,
    )