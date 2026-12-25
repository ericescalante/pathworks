"""Shared test utilities for the Pathworks suite.

These helpers keep the individual test modules honest and hermetic:

* :class:`ScriptedInput`   -- feeds a fixed list of lines to ``input()`` so the
  game loop can be driven deterministically from a test.
* :func:`isolated_saves`   -- redirects the persistence module's ``SAVE_DIR`` to
  a fresh temporary directory, so tests never touch the real ``saves/`` folder.
  The isolation is reentrant: nested calls share one temporary directory, so a
  save written inside an inner context stays visible to the outer one.
* :func:`captured_output`  -- captures everything the game prints, so assertions
  can be made on the rendered text.
* :func:`run_game`          -- drives a :class:`~pathworks.engine.game.Game`
  through a scripted command list and returns both the printed output and the
  resulting state, so a test can assert on the transition as well as the text.
  It always runs inside an isolated save directory, so driving the loop never
  writes to the project's real ``saves/`` folder.
* :func:`game_output`       -- the "what does the player actually see" entry
  point: a full :meth:`~pathworks.engine.game.Game.run` (title, boot, loop),
  again inside an isolated save directory.

The isolation is reference-counted at module level. ``persistence`` resolves
every save path from its own ``SAVE_DIR`` global at call time, so rebinding
that name redirects all reads and writes; the helpers below simply guarantee
that the name is always pointed at a temporary directory while a test drives
the game.
"""

from __future__ import annotations

import io
import shutil
import tempfile
from contextlib import contextmanager
from typing import List, Optional, Tuple
from unittest import mock

from pathworks.engine import persistence
from pathworks.engine.state import GameState


__all__ = [
    "ScriptedInput",
    "isolated_saves",
    "captured_output",
    "run_game",
    "game_output",
]


# -- save directory isolation ------------------------------------------------
#
# A stack of temporary directories would be overkill; one is enough, as long as
# it is refcounted. ``_isolation_depth`` counts how many nested isolations are
# in force. The directory is created on the way in (depth 0 -> 1) and removed
# on the way out (depth 1 -> 0), so the project's real ``saves/`` folder is
# never read or written while a test runs.

_isolation_depth = 0
_isolated_dir: Optional[str] = None
_real_saves_dir: Optional[str] = None


def _enter_isolation() -> str:
    """Begin (or extend) an isolation; return the active save directory."""
    global _isolation_depth, _isolated_dir, _real_saves_dir
    if _isolation_depth == 0:
        _real_saves_dir = persistence.SAVE_DIR
        _isolated_dir = tempfile.mkdtemp(prefix="pathworks-test-saves-")
        persistence.SAVE_DIR = _isolated_dir
    _isolation_depth += 1
    return _isolated_dir


def _exit_isolation() -> None:
    """End (or unwind) an isolation; tear the directory down at depth zero."""
    global _isolation_depth, _isolated_dir, _real_saves_dir
    _isolation_depth -= 1
    if _isolation_depth == 0:
        persistence.SAVE_DIR = _real_saves_dir
        shutil.rmtree(_isolated_dir, ignore_errors=True)
        _isolated_dir = None
        _real_saves_dir = None


@contextmanager
def isolated_saves():
    """Point the persistence layer at a fresh, empty temporary directory.

    Yields the path of the temporary directory. The isolation is reentrant:
    nested calls reuse the same directory, so the isolation a test sets up in
    ``setUp`` stays in force for any :func:`run_game` call it makes, and the
    save it writes is visible afterwards. On the final exit the directory is
    removed and the original ``SAVE_DIR`` is restored, so the project's real
    ``saves/`` folder is never read or written by a test.
    """
    directory = _enter_isolation()
    try:
        yield directory
    finally:
        _exit_isolation()


class ScriptedInput:
    """A stand-in for ``builtins.input`` that replays a fixed script.

    Each call returns the next line of the script. Once the script is
    exhausted, it raises :class:`EOFError`, exactly as a closed stdin would,
    so the game loop terminates the way it does when the player hangs up.
    """

    def __init__(self, lines: List[str]) -> None:
        self._lines = list(lines)
        self.consumed: List[str] = []

    def __call__(self) -> str:
        if not self._lines:
            raise EOFError
        line = self._lines.pop(0)
        self.consumed.append(line)
        return line

    @property
    def remaining(self) -> int:
        return len(self._lines)


@contextmanager
def captured_output():
    """Capture everything written to ``sys.stdout`` for the duration.

    Yields the :class:`io.StringIO` buffer; read ``.getvalue()`` afterwards.
    """
    buffer = io.StringIO()
    with mock.patch("sys.stdout", new=buffer):
        yield buffer


def run_game(state: GameState, commands: List[str],
             slot: str = "autosave") -> Tuple[str, GameState]:
    """Drive the game loop with a scripted command list.

    Unlike :meth:`Game.run`, this bypasses the title screen and the boot
    sequence, so the state you pass in is the state the loop actually starts
    from. That makes it the right tool for testing a specific scene transition.

    The loop runs inside an isolated save directory, so an autosave triggered
    by a scene transition lands in a temporary file that is removed when the
    script ends -- the project's real ``saves/`` folder is never touched.

    Returns the pair ``(output, state)``, where ``output`` is everything the
    game printed and ``state`` is the state after the script ran out (the loop
    terminates on the ``EOFError`` a closed stdin produces, exactly as it would
    if the player hung up).
    """
    from pathworks.engine.game import Game

    with isolated_saves(), captured_output() as buffer:
        with mock.patch("builtins.input", ScriptedInput(commands)):
            game = Game(state=state, use_colour=False, width=78, slot=slot)
            try:
                game._loop()
            except SystemExit:
                pass
    return buffer.getvalue(), game.state


def game_output(state: GameState, commands: List[str],
                slot: str = "autosave") -> str:
    """Run a full :meth:`Game.run` (title, boot, and loop) and return the text.

    This is the "what does the player actually see" entry point: it includes the
    title screen and the resume-or-fresh decision. The state you pass in is used
    only if the boot sequence does not overwrite it (a fresh boot always starts a
    new game, so prefer :func:`run_game` when you care about a specific state).

    Like :func:`run_game`, this runs inside an isolated save directory, so no
    test ever writes to the project's real ``saves/`` folder.
    """
    from pathworks.engine.game import Game

    with isolated_saves(), captured_output() as buffer:
        with mock.patch("builtins.input", ScriptedInput(commands)):
            game = Game(state=state, use_colour=False, width=78, slot=slot)
            try:
                game.run()
            except SystemExit:
                pass
    return buffer.getvalue()