"""The mutable state of a single playthrough.

The :class:`GameState` is a flat, serialisable record of everything the
player has done so far. It is intentionally simple: a small set of explicit
fields plus an open ``flags`` mapping for story-specific progress. Keeping the
state flat makes saving and resuming trivial -- the whole object is one JSON
document.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field, asdict, fields
from typing import Any, Dict, List, Set


@dataclass
class GameState:
    """Everything the engine needs to resume a game exactly where it left off.

    Field notes:

    ``location``        Where the player "stands" in the abstract: either the
                        sentinel strings ``"prologue"`` / ``"hub"``, or a
                        ``"path:<number>"`` key identifying the path journey
                        they are currently inside.
    ``scene``           The id of the current scene within the current
                        location. Empty when the player is at the hub.
    ``sephira``         The number (1-10) of the Sephira the player currently
                        occupies on the Tree. Advances as paths are completed.
    ``visited``         Sephira numbers (1-10) the player has set foot in.
    ``completed``       Path numbers (11-32) whose journey has been finished.
    ``solved``          Identifiers of challenges the player has answered
                        correctly, so they are never asked twice.
    ``knows``           Symbolic knowledge the player has gained -- letters,
                        numbers, names, colours. Free-form strings; the
                        content decides what matters.
    ``inventory``       Physical or symbolic things the player carries.
    ``flags``           Open bag of story-specific booleans/strings.
    ``turns``           Count of player inputs, for pacing and flavour.
    ``started_at``      Unix timestamp of first launch, for the save file.
    """

    location: str = "prologue"
    scene: str = ""
    sephira: int = 10
    visited: Set[int] = field(default_factory=lambda: {10})
    completed: Set[int] = field(default_factory=set)
    solved: Set[str] = field(default_factory=set)
    knows: Set[str] = field(default_factory=set)
    inventory: Set[str] = field(default_factory=set)
    flags: Dict[str, Any] = field(default_factory=dict)
    turns: int = 0
    started_at: float = field(default_factory=time.time)

    # -- serialisation ----------------------------------------------------

    def to_dict(self) -> Dict[str, Any]:
        """Return a plain-dict view suitable for JSON serialisation.

        Sets become sorted lists so the JSON is deterministic and diffable.
        """
        data = asdict(self)
        # ``asdict`` leaves ``set`` fields as sets, which json cannot
        # serialise; convert them to sorted lists explicitly.
        for key in ("visited", "completed", "solved", "knows", "inventory"):
            value = data.get(key)
            if isinstance(value, (set, frozenset)):
                try:
                    data[key] = sorted(value)
                except TypeError:  # mixed-type set; fall back to string form
                    data[key] = sorted(str(v) for v in value)
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "GameState":
        """Rebuild a :class:`GameState` from its saved dict form.

        Unknown keys are ignored so that older saves stay loadable after the
        state model gains fields.
        """
        known = {f.name for f in fields(cls)}
        kwargs: Dict[str, Any] = {}
        for key, value in data.items():
            if key not in known:
                continue
            if key in ("visited", "completed", "solved", "knows", "inventory"):
                kwargs[key] = {int(v) if key in ("visited", "completed") else v
                               for v in value}
            else:
                kwargs[key] = value
        return cls(**kwargs)

    # -- convenience ------------------------------------------------------

    def has_solved(self, challenge_id: str) -> bool:
        return challenge_id in self.solved

    def mark_solved(self, challenge_id: str) -> None:
        self.solved.add(challenge_id)

    def knows_word(self, word: str) -> bool:
        return word in self.knows

    def learn(self, word: str) -> bool:
        """Record a newly-learned word; True if it was new."""
        if word in self.knows:
            return False
        self.knows.add(word)
        return True

    def visit(self, sephira_number: int) -> None:
        self.visited.add(sephira_number)
        self.sephira = sephira_number

    def complete_path(self, path_number: int) -> None:
        self.completed.add(path_number)

    def path_complete(self, path_number: int) -> bool:
        return path_number in self.completed

    def to_json(self) -> str:
        import json
        return json.dumps(self.to_dict(), indent=2, sort_keys=True)

    @classmethod
    def from_json(cls, text: str) -> "GameState":
        import json
        return cls.from_dict(json.loads(text))

    def describe(self) -> str:
        """A one-line human-readable summary of the state, for debug/UI."""
        bits: List[str] = [f"loc={self.location}", f"scene={self.scene or '-'}"]
        if self.visited:
            bits.append("seen=" + ",".join(str(n) for n in sorted(self.visited)))
        if self.completed:
            bits.append("paths=" + ",".join(str(n) for n in sorted(self.completed)))
        return " ".join(bits)