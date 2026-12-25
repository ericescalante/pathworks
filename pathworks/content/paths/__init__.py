"""The twenty-two Paths of the Tree, numbered 11-32.

Each path is a module exposing ``build() -> Journey``. This package does not
care *how* a path is written; it only assembles them. :mod:`package` is the
single entry point the registry uses: it imports every path module, calls
``build()``, and returns the numbered :class:`~pathworks.content.base.Journey`
objects keyed by their Path number.

A path module is free to import whatever it likes from :mod:`..base` (the
content model) and from :mod:`...correspondences` (the authoritative symbolic
data), but it must not import from :mod:`pathworks.engine` -- the dependency
arrow points one way: the engine reads content, never the reverse.
"""

from __future__ import annotations

from .package import journeys, get, journey_for, all_numbers  # noqa: F401

__all__ = ["journeys", "get", "journey_for", "all_numbers"]
