"""The title screen: the Tree drawn in light, and the words above it.

This module owns the one piece of the game that is *pure presentation* -- the
screen the player sees before the first letter is read. It knows the shape of
the Tree (three pillars, ten spheres, twenty-two roads) and renders it as
ASCII; the prose itself is never invented here, only the geometry.

Two public functions:

* :func:`tree_lines`   -- the Tree as a list of plain text lines, for the
  renderer to lay out and colour.
* :func:`title_screen`  -- the full opening: the word, the Tree, the
  invitation.

Design notes
------------

The Tree is drawn on a fixed grid of columns so the diagram is symmetric
regardless of terminal width. Each sphere is a numbered node; the roads are the
diagonals and horizontals that join them.
"""

from __future__ import annotations

from typing import List, Optional, Set

try:
    import pyfiglet
except ImportError:
    pyfiglet = None

__all__ = ["tree_lines", "title_screen"]


# ---------------------------------------------------------------------------
# The geometry of the Tree
# ---------------------------------------------------------------------------
#
# Table XII of the *777* places the ten spheres on three pillars and seven
# planes. The diagram below reproduces that geometry: the spheres on a grid of
# fixed columns, the roads as the diagonals and horizontals that join them.
#
#   Right pillar (Severity):  2 Chokmah, 4 Chesed, 7 Netzach
#   Middle pillar (Balance):  1 Kether, 6 Tiphereth, 9 Yesod, 10 Malkuth
#   Left pillar (Mercy):      3 Binah, 5 Geburah, 8 Hod
#
# (The *777* names the pillars from the perspective of the Tree, so its
# "right" is our "left"; the geometry is what matters, not the label.)

_TITLE = "PATHWORKS"
_SUBTITLE = "a text adventure of the Tree of Life"
_INVITATION = "Ten spheres. Twenty-two roads. One who walks between them."

# The Tree, authored as a fixed-width grid. Each sphere is a numbered node;
# the names are centered beneath the numbers. The three pillars are at fixed
# column positions, and the roads (diagonals and verticals) connect them.
_TREE: List[str] = [
    "                    ①",
    "                  Kether",
    "          ╱         │          ╲",
    "       ③            │            ②",
    "     Binah          │         Chokmah",
    "       │            │            │",
    "       ⑤            │            ④",
    "    Geburah         │          Chesed",
    "       │            │            │",
    "                    ⑥",
    "                Tiphereth",
    "       │            │            │",
    "       ⑧            │            ⑦",
    "      Hod           │         Netzach",
    "       │            │            │",
    "                    ⑨",
    "                  Yesod",
    "                    │",
    "                    ⑩",
    "                 Malkuth",
]


# ---------------------------------------------------------------------------
# Laying the screen out
# ---------------------------------------------------------------------------

def _centre(text: str, width: int) -> str:
    """Centre ``text`` within ``width`` columns, without wrapping it."""
    text = text.rstrip()
    if not text:
        return ""
    pad = max(0, (width - len(text)) // 2)
    return " " * pad + text


def tree_lines(width: int = 78) -> List[str]:
    """Return the Tree of Life as a list of text lines, centred in ``width``."""
    # Find the longest line to determine the tree's width
    tree_width = max(len(line.rstrip()) for line in _TREE) if _TREE else 0
    
    # Calculate the centering offset for the entire tree block
    # This preserves the relative positions within the tree
    offset = max(0, (width - tree_width) // 2)
    
    # Each line gets the same offset, preserving relative alignment
    return [" " * offset + line for line in _TREE]


def _figlet_title(text: str, width: int) -> List[str]:
    """Render ``text`` using pyfiglet, or fall back to plain text if unavailable."""
    if pyfiglet is None:
        return [text]
    
    # Try fonts in order of preference: Standard, Big, Banner, Slant
    for font in ["Standard", "Big", "Banner", "Slant"]:
        try:
            art = pyfiglet.figlet_format(text, font=font, width=width)
            lines = art.rstrip("\n").split("\n")
            # Truncate to fit if needed
            return [line[:width] for line in lines]
        except Exception:
            continue
    
    # All fonts failed, use plain text
    return [text]


def title_screen(width: int = 78) -> List[str]:
    """Return the full title screen as a list of text lines.

    The screen is built to the given width: the word is centred, the Tree is
    centred beneath it, and the invitation closes. Nothing is wrapped -- the
    art is authored to fit, and the caller should not have to think about it.
    """
    lines: List[str] = []
    rule = "=" * min(width, 62)

    lines.append("")
    lines.append(_centre(rule, width))
    
    # Title using pyfiglet
    title_lines = _figlet_title(_TITLE, width)
    for line in title_lines:
        lines.append(_centre(line, width))
    
    lines.append(_centre(_SUBTITLE, width))
    lines.append(_centre(rule, width))
    lines.append("")
    lines.extend(tree_lines(width))
    lines.append("")
    lines.append(_centre(_INVITATION, width))
    lines.append("")

    return lines