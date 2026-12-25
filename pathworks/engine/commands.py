"""Meta-commands the engine answers on the player's behalf.

These are the verbs that belong to the *engine* rather than to any particular
path -- ``look``, ``inventory``, ``wait``, ``again``, and the save/load
verbs the parser already folds into canonical forms. Each handler returns a
short string the game loop prints, or ``None`` when it produced no output.

The handlers are deliberately stateless: they read the :class:`GameState` and
return words. The :class:`~pathworks.engine.game.Game` object owns the loop
that decides when to call them.
"""

from __future__ import annotations

from typing import Optional

__all__ = ["dispatch_meta", "how_to_play"]

# A compact, human-readable label for each Sephira, used by "look"/"map".
_SEPHIROTH_LABELS = {
    1: "Kether (Crown)",
    2: "Chokmah (Wisdom)",
    3: "Binah (Understanding)",
    4: "Chesed (Mercy)",
    5: "Geburah (Severity)",
    6: "Tiphereth (Beauty)",
    7: "Netzach (Victory)",
    8: "Hod (Splendour)",
    9: "Yesod (Foundation)",
    10: "Malkuth (Kingdom)",
}


def dispatch_meta(verb: str, noun: str, state, renderer) -> Optional[str]:
    """Answer a meta-verb, or return ``None`` if the engine has no answer.

    ``state`` is a :class:`~pathworks.engine.state.GameState`; ``renderer`` is
    only used here to ask for a fresh blank line between turns, and is passed
    through so handlers may print directly if a future command needs it.
    """
    handler = _HANDLERS.get(verb)
    if handler is None:
        return None
    return handler(noun, state, renderer)


# -- individual handlers ---------------------------------------------------

def _cmd_look(noun: str, state, renderer) -> str:
    if not noun:
        return "You are somewhere in the Tree of Life. Try 'look around'."
    return "You see nothing new of interest."


def _cmd_inventory(noun: str, state, renderer) -> str:
    if not state.inventory:
        return "You carry nothing but your own name."
    items = sorted(state.inventory)
    return "You carry: " + ", ".join(items) + "."


def _cmd_wait(noun: str, state, renderer) -> str:
    return "Time passes. The Tree waits, as it has always waited."


def _cmd_again(noun: str, state, renderer) -> str:
    return "There is nothing left to do but repeat yourself."


# The verbs the player can actually type, grouped the way the help screen lists
# them. Kept next to the handler so the list of words a help reader sees can
# never drift from the verbs the engine really answers.
_VERB_LIST = (
    ("look", "examine your surroundings"),
    ("inventory", "what you are carrying"),
    ("wait", "let a moment pass"),
    ("again", "repeat your last command"),
    ("map", "see the Tree of Life and your open paths"),
    ("travel", "move between spheres"),
    ("save", "keep your progress"),
    ("load", "return to a saved moment"),
    ("help", "these words, and what the Tree will accept"),
    ("quit", "end your journey"),
)


def _cmd_help(noun: str, state, renderer) -> str:
    """List the verbs the engine answers, so the player is never lost."""
    lines = ["What you can say to the Tree:"]
    for verb, meaning in _VERB_LIST:
        lines.append(f"  {verb:<9} {meaning}")
    lines.append("")
    lines.append("Type a verb alone, or with a name as its object "
                 "(for example, 'look' or 'take the key').")
    lines.append("You are never lost: 'help' is always here, and 'map' "
                 "shows the roads that stand open.")
    return "\n".join(lines)


def how_to_play() -> str:
    """The note shown the moment a journey begins or a save loads."""
    lines = ["How to play:"]
    lines.append("  look      examine your surroundings")
    lines.append("  talk      speak with what you meet")
    lines.append("  travel    move between spheres")
    lines.append("  map       see the Tree and the paths that stand open")
    lines.append("  save      keep your progress")
    lines.append("")
    lines.append("Type a number to choose a listed option, and 'help' or")
    lines.append("'?' at any time for the full list of verbs.")
    return "\n".join(lines)


# Meta-verbs the parser folds into canonical forms; map them to handlers.
_HANDLERS = {
    "look": _cmd_look,
    "inventory": _cmd_inventory,
    "wait": _cmd_wait,
    "again": _cmd_again,
    "help": _cmd_help,
}
