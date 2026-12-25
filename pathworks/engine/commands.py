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

__all__ = ["dispatch_meta"]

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


# Meta-verbs the parser folds into canonical forms; map them to handlers.
_HANDLERS = {
    "look": _cmd_look,
    "inventory": _cmd_inventory,
    "wait": _cmd_wait,
    "again": _cmd_again,
}
