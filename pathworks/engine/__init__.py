"""Pathworks engine: state, parsing, rendering, and persistence.

The engine is deliberately content-agnostic. It knows how to read a
:class:`~pathworks.content.base.Journey`, drive its scene graph, evaluate the
player's input, and persist state -- but it holds no narrative of its own.
All story lives in :mod:`pathworks.content`.
"""

from .state import GameState
from .parser import Parser, ParseError
from .renderer import Renderer
from .persistence import save_game, load_game, list_saves, delete_save

__all__ = [
    "GameState",
    "Parser",
    "ParseError",
    "Renderer",
    "save_game",
    "load_game",
    "list_saves",
    "delete_save",
]