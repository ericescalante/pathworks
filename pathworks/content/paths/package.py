"""The assembler: turns the twenty-two path modules into one registry.

The registry (``content/registry.py``) asks this module for the numbered
:class:`~pathworks.content.base.Journey` objects, keyed by their Path number.
This module does not know or care how a path is written; it only *finds* the
path modules that live beside it and assembles what they expose.

Discovery is automatic: any module in this package named ``p<digits>`` (for
example ``p11`` or ``p32``) is treated as a Path module, imported, and asked
to ``build()`` its :class:`Journey`. Modules whose ``build()`` has not yet been
written are simply absent, so the registry reflects only the paths that exist
-- which keeps the incremental build honest.

Dependency direction, one way: this module imports the content model
(:mod:`..base`) and the symbolic data (:mod:`...correspondences`); nothing in
:mod:`pathworks.engine` is ever imported here.
"""

from __future__ import annotations

import importlib
import os
import pkgutil
from typing import Dict, List

from ..base import Journey

__all__ = [
    "journeys",
    "get",
    "journey_for",
    "all_numbers",
]


def _module_name(number: int) -> str:
    """Return the module name for a Path number, e.g. ``11 -> "p11"``."""
    return f"p{number}"


def _number_from_module(name: str) -> int | None:
    """If a module name denotes a Path (``p11`` ... ``p32``), return the int.

    Returns ``None`` for anything that is not a Path module, so that helpers
    (``_helpers``) and the assembler itself (``package``) are ignored.
    """
    if name.startswith("p") and name[1:].isdigit():
        return int(name[1:])
    return None


def _available_numbers() -> List[int]:
    """Return the Path numbers that have a module in this package, ascending.

    Uses :mod:`pkgutil` to look at the package directory, so a path module is
    picked up the moment its file is added -- no hand-maintained list to keep
    in sync.
    """
    numbers: List[int] = []
    here = os.path.dirname(__file__) or "."
    for mod_info in pkgutil.iter_modules([here]):
        number = _number_from_module(mod_info.name)
        if number is not None:
            numbers.append(number)
    return sorted(numbers)


def _import(number: int) -> Journey:
    """Import the module for the given Path number and return its Journey."""
    mod = importlib.import_module(f".{_module_name(number)}", __package__)
    return mod.build()


def journeys() -> Dict[int, Journey]:
    """Return every available path journey, keyed by its Path number."""
    registry: Dict[int, Journey] = {}
    for number in _available_numbers():
        registry[number] = _import(number)
    return registry


def get(number: int) -> Journey:
    """Return the journey for the given path number, or raise if absent."""
    reg = journeys()
    if number not in reg:
        raise KeyError(f"No journey exists for path number {number!r}.")
    return reg[number]


def journey_for(number: int) -> Journey:
    """Return the journey for the given path number (alias of :func:`get`)."""
    return get(number)


def all_numbers() -> List[int]:
    """Return every registered path number, ascending."""
    return sorted(journeys().keys())
