#!/usr/bin/env python3
"""Pathworks -- a text adventure of the Qabalistic Tree of Life.

This is the entry point for the game. Running it directly starts the full
experience: the title screen, the resume-or-fresh decision, and the loop that
walks the twenty-two paths of the Tree.

Usage::

    python3 main.py            # play, with colour when on a terminal
    python3 main.py --no-color # plain text, no ANSI codes

The heavy lifting lives in :mod:`pathworks.engine.game`; this file only wires
the package onto the import path and hands control to it, so the game can be
launched from anywhere with ``python3 /path/to/main.py``.
"""

from __future__ import annotations

import os
import sys


def _bootstrap() -> None:
    """Make the ``pathworks`` package importable no matter where we're run from.

    ``main.py`` lives at the project root, one level above the package, so its
    own directory is the right place to look. We insert it at the front of
    ``sys.path`` rather than relying on the current working directory, which
    changes when the script is invoked by absolute path.
    """
    root = os.path.dirname(os.path.abspath(__file__))
    if root not in sys.path:
        sys.path.insert(0, root)


def main() -> int:
    """Start the game and return its exit code."""
    _bootstrap()
    from pathworks.engine.game import run

    return run()


if __name__ == "__main__":
    raise SystemExit(main())
