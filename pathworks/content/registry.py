"""The registry: the single source of truth for *what exists* in the game.

The registry resolves a location to its :class:`~pathworks.content.base.Journey`.
There are three namespaces, kept strictly apart so their keys can never collide:

* the **prologue** -- the mundane world before the supernatural begins;
* the **hub**    -- the Tree of Life, from which every path can be walked;
* the **paths**  -- the twenty-two numbered journeys (11-32).

The prologue and the hub are unnumbered: they are singletons reached by their
own accessors (:func:`prologue` and :func:`hub`), never stored under a numeric
key. The numbered paths are keyed by their int (11-32) in the registry returned
by :func:`get_registry`.

Attribution note: the *777* -> Thoth order is preserved throughout. Thus Path 15
(He) is attributed to The Emperor and Path 28 (Tzaddi) to The Star; the later
A..A..=.. system that swaps these is not followed.
"""

from __future__ import annotations

from typing import Dict, List

from .base import Journey

__all__ = [
    "get_registry",
    "journey_for",
    "all_numbers",
    "prologue",
    "hub",
    "resolve",
]


def _build_path_registry() -> Dict[int, Journey]:
    """Import and assemble the twenty-two path journeys, keyed 11-32."""
    from .paths import package as _paths_pkg
    return dict(_paths_pkg.journeys())


# -- lazy singletons --------------------------------------------------------

_REGISTRY: Dict[int, Journey] | None = None
_PROLOGUE: Journey | None = None
_HUB: Journey | None = None


def get_registry() -> Dict[int, Journey]:
    """Return the lazily-built path registry, keyed by path number (11-32)."""
    global _REGISTRY
    if _REGISTRY is None:
        _REGISTRY = _build_path_registry()
    return _REGISTRY


def journey_for(number: int) -> Journey:
    """Return the :class:`Journey` for the given path number (11-32)."""
    reg = get_registry()
    if number not in reg:
        raise KeyError(f"No journey exists for path number {number!r}.")
    return reg[number]


def all_numbers() -> List[int]:
    """Return every registered path number, ascending."""
    return sorted(get_registry().keys())


def prologue() -> Journey:
    """The opening journey: the mundane world before the supernatural."""
    global _PROLOGUE
    if _PROLOGUE is None:
        from . import prologue as _prologue_mod
        _PROLOGUE = _prologue_mod.build()
    return _PROLOGUE


def hub() -> Journey:
    """The hub: the Tree of Life from which all paths can be walked."""
    global _HUB
    if _HUB is None:
        from . import hub as _hub_mod
        _HUB = _hub_mod.build()
    return _HUB


def resolve(location: str) -> Journey:
    """Resolve a :attr:`GameState.location` string to its :class:`Journey`.

    ``location`` is either ``"prologue"``, ``"hub"``, or a ``"path:<number>"``
    key identifying the path journey the player is currently inside.
    """
    if location == "prologue":
        return prologue()
    if location == "hub":
        return hub()
    if location.startswith("path:"):
        raw = location[len("path:"):]
        try:
            number = int(raw)
        except ValueError:
            raise KeyError(f"Malformed path location: {location!r}") from None
        return journey_for(number)
    raise KeyError(f"Unknown location: {location!r}")
