"""Text output: turning game events into the words the player reads.

The renderer is deliberately dumb -- it holds no state and knows nothing about
the story. It is given blocks of text and it prints them, with a little
typography (rule lines, blurb boxes, coloured headings) to make the reading
experience feel like a printed book rather than a terminal dump.

All content -- the prose, the labels, the hints -- comes from elsewhere. The
renderer only decides how it is presented.
"""

from __future__ import annotations

import os
import shutil
from typing import Iterable, List, Optional, Sequence, Tuple

__all__ = ["Renderer"]


# ANSI colour codes, used sparingly for headings and emphasis. The game is
# read, not played with the eyes, but a little colour helps navigation.
_RESET = "\033[0m"
_BOLD = "\033[1m"
_DIM = "\033[2m"
_UNDERLINE = "\033[4m"
_BLINK = "\033[5m"
_ALT = "\033[3m"  # actually "italic" on most terminals

_FG = {
    "black": "\033[30m",
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "white": "\033[37m",
}


# ---------------------------------------------------------------------------
# Truecolor / 256-colour gradient machinery
# ---------------------------------------------------------------------------
#
# Omarchy-style art is coloured with a smooth gradient that runs across the
# columns of the picture. Terminals disagree about how many colours they
# understand, so the gradient is emitted as 24-bit "truecolor" when the
# terminal advertises it (``$COLORTERM``) and approximated to the 256-colour
# cube otherwise. Both paths draw the same picture; only the fidelity differs.

_TRUECOLOR: Optional[bool] = None


def _truecolor() -> bool:
    """True when the terminal advertises 24-bit colour via ``$COLORTERM``.

    The answer is cached: ``COLORTERM`` does not change mid-run, and the check
    is a single environment lookup either way.
    """
    global _TRUECOLOR
    if _TRUECOLOR is None:
        term = os.environ.get("COLORTERM", "").lower()
        _TRUECOLOR = "truecolor" in term or "24bit" in term
    return _TRUECOLOR


def _fg_rgb(r: int, g: int, b: int) -> str:
    """The ANSI foreground code for an RGB colour.

    Uses 24-bit colour when the terminal supports it, and falls back to the
    nearest colour of the 256-colour cube otherwise.
    """
    r = max(0, min(255, r))
    g = max(0, min(255, g))
    b = max(0, min(255, b))
    if _truecolor():
        return f"\033[38;2;{r};{g};{b}m"
    # Approximate to the 256-colour cube: each channel snaps to one of six
    # levels, giving 6*6*6 = 216 colours plus the 24 grayscale steps.
    def cube(v: int) -> int:
        return 0 if v < 48 else 1 + (v - 35) // 40
    return f"\033[38;5;{16 + 36 * cube(r) + 6 * cube(g) + cube(b)}m"


# A palette of colours for the gradient, as (r, g, b) tuples. The default
# palette runs from the dark of the hidden world, through violet and magenta,
# to a struck gold -- the ascent of the light up the Tree, from Malkuth to
# Kether.
_DEFAULT_PALETTE: Tuple[Tuple[int, int, int], ...] = (
    (0x8b, 0x5f, 0xff),  # bright purple
    (0x4a, 0x1e, 0x6f),  # violet
    (0x8e, 0x2a, 0x8e),  # magenta
    (0xc7, 0x3d, 0x5a),  # rose
    (0xe8, 0x6d, 0x2c),  # amber
    (0xff, 0xc7, 0x3a),  # gold
)


def _sample(palette: Sequence[Tuple[int, int, int]], p: float) -> Tuple[int, int, int]:
    """Interpolate the palette at position ``p`` in ``[0, 1]``."""
    if not palette:
        return (255, 255, 255)
    n = len(palette)
    x = p * (n - 1)
    i = min(int(x), n - 2) if n > 1 else 0
    a = palette[i]
    b = palette[i + 1] if i + 1 < n else palette[i]
    t = x - i
    return tuple(int(round(a[k] + (b[k] - a[k]) * t)) for k in range(3))


def _gradient(text: str, palette: Sequence[Tuple[int, int, int]]) -> str:
    """Return ``text`` with a smooth colour gradient running across its columns.

    Only the visible characters are coloured; spaces are left alone so the runs
    of the gradient do not paint over the blank space. The colour is a function
    of the character's position within the visible run, so every line spans the
    whole palette regardless of its length.
    """
    if not text or not text.strip():
        return text
    # The visible span: from the first to the last non-space character.
    start = len(text) - len(text.lstrip())
    end = len(text.rstrip())
    span = max(1, end - start)
    out: List[str] = []
    pos = 0
    for ch in text:
        if ch.isspace():
            out.append(ch)
            continue
        p = pos / span
        r, g, b = _sample(palette, p)
        out.append(_fg_rgb(r, g, b))
        out.append(ch)
        pos += 1
    out.append(_RESET)
    return "".join(out)



class Renderer:
    """Prints the game's text to the terminal."""

    def __init__(self, use_colour: bool = True, width: int = 78) -> None:
        self.use_colour = use_colour
        self.width = width

    # -- low-level helpers -------------------------------------------------

    def _c(self, code: str) -> str:
        if not self.use_colour:
            return ""
        return code

    def _style(self, text: str, *codes: str) -> str:
        if not self.use_colour or not codes:
            return text
        return "".join(codes) + text + _RESET

    def gradient(self, text: str, palette: Optional[Sequence[Tuple[int, int, int]]] = None) -> str:
        """Return ``text`` with a smooth colour gradient across its columns.

        This is the raw material for :meth:`art`; it is exposed so a caller can
        colour a single line. When colour is switched off the text is returned
        untouched, so the output degrades to plain text rather than losing the
        picture.
        """
        if not self.use_colour:
            return text
        return _gradient(text, palette or _DEFAULT_PALETTE)


    def _wrap(self, text: str, indent: str = "") -> List[str]:
        """Wrap ``text`` to the terminal width, honouring ``indent``."""
        import textwrap

        lines: List[str] = []
        for paragraph in text.split("\n\n"):
            wrapped = textwrap.fill(
                paragraph,
                width=self.width,
                initial_indent=indent,
                subsequent_indent=indent,
            )
            lines.append(wrapped)
        return lines

    # -- public API --------------------------------------------------------

    def blank(self) -> None:
        print()

    def rule(self, char: str = "=") -> None:
        print(self._c(_DIM) + char * self.width + self._c(_RESET))

    def heading(self, text: str) -> None:
        """A centred, bold, underlined heading."""
        width = self.width
        text = text.upper()
        pad = (width - len(text)) // 2
        print()
        print(self._c(_BOLD) + " " * pad + text + self._c(_RESET))
        print(self._c(_DIM) + "-" * width + self._c(_RESET))

    def scene(self, text: str) -> None:
        """The main body of a scene: normal prose, wrapped."""
        for line in self._wrap(text):
            print(line)

    def dialogue(self, speaker: str, text: str) -> None:
        """A line of dialogue, with the speaker's name in bold."""
        prefix = self._style(f"{speaker.lower():>12}", _BOLD, _FG["cyan"]) + "  "
        # indent the dialogue by the width of the speaker label
        import textwrap

        wrapped = textwrap.fill(
            text, width=self.width,
            initial_indent=prefix, subsequent_indent=" " * (14),
        )
        print(wrapped)

    def thought(self, text: str) -> None:
        """Interior monologue / narration, in italics."""
        for line in self._wrap(text):
            print(self._c(_ALT) + line + self._c(_RESET))

    def system(self, text: str) -> None:
        """Meta-messages from the engine itself (save/load, quit, ...)."""
        print(self._style(text, _DIM, _ALT))

    def art(self, lines: List[str],
            palette: Optional[Sequence[Tuple[int, int, int]]] = None) -> None:
        """Print a block of art, each line coloured by a running gradient.

        This is the workhorse for the title screen: the Tree is drawn once, in
        colour, and the gradient runs across the columns of every line so the
        picture glows rather than sits flat on the page.
        """
        for line in lines:
            print(self.gradient(line, palette))


    def prompt(self, text: str) -> None:
        print()
        print(self._style(text, _BOLD, _FG["green"]) + " > ", end="")

    def banner(self, title: str, subtitle: str = "") -> None:
        """A framed banner, used for the title screen and path transitions."""
        width = self.width
        inner = width - 4
        top = "+" + "-" * inner + "+"
        print(self._c(_FG["magenta"]) + top + self._c(_RESET))
        for line in title.split("\n"):
            pad = (inner - len(line)) // 2
            print(self._c(_FG["magenta"]) + "|" + self._c(_RESET)
                  + " " * pad + self._style(line, _BOLD, _FG["yellow"])
                  + " " * (inner - pad - len(line)) + self._c(_FG["magenta"]) + "|"
                  + self._c(_RESET))
        if subtitle:
            for line in subtitle.split("\n"):
                pad = (inner - len(line)) // 2
                print(self._c(_FG["magenta"]) + "|" + self._c(_RESET)
                      + " " * pad + line
                      + " " * (inner - pad - len(line)) + self._c(_FG["magenta"]) + "|"
                      + self._c(_RESET))
        print(self._c(_FG["magenta"]) + top + self._c(_RESET))

    def divider(self) -> None:
        print(self._c(_DIM) + "." * self.width + self._c(_RESET))

    def choices(self, options: Iterable[str]) -> None:
        """Print a numbered list of choices the player can pick from."""
        for i, option in enumerate(options, 1):
            print(self._style(f"  {i}.", _BOLD, _FG["cyan"]) + " " + option)