"""Save / load / list / delete for :class:`~pathworks.engine.state.GameState`.

A "save" is a single JSON file inside the ``saves/`` directory. The filename is
derived from the slot name; the slot defaults to ``"autosave"`` so the game can
silently checkpoint, while the player can also keep named slots.

The module is deliberately tiny and has no knowledge of the story: it only knows
how to turn a :class:`GameState` into JSON and back again.
"""

from __future__ import annotations

import json
import os
import time
from dataclasses import asdict
from typing import Any, Dict, List, Optional

__all__ = [
    "save_game",
    "load_game",
    "list_saves",
    "delete_save",
    "save_exists",
    "latest_save",
]

# The directory that holds save files. It lives beside the package root, one
# level above ``pathworks/``, resolved from this file's location so the game
# works no matter where it is launched from.
_HERE = os.path.abspath(os.path.dirname(__file__))
_ROOT = os.path.abspath(os.path.join(_HERE, "..", ".."))
SAVE_DIR = os.path.join(_ROOT, "saves")

DEFAULT_SLOT = "autosave"


def _slot_path(slot: str) -> str:
    """Return the absolute path of the JSON file for ``slot``.

    Slot names are sanitised so a player cannot escape the saves directory with
    something like ``"../../etc/passwd"``.
    """
    safe = "".join(c for c in slot if c.isalnum() or c in ("-", "_", " ")).strip()
    if not safe:
        safe = "unnamed"
    # Collapse any stray path separators, then force a .json extension.
    safe = safe.replace("/", "_").replace("\\", "_")
    if not safe.lower().endswith(".json"):
        safe += ".json"
    return os.path.join(SAVE_DIR, safe)


def _ensure_dir() -> None:
    os.makedirs(SAVE_DIR, exist_ok=True)


def save_game(state, slot: str = DEFAULT_SLOT) -> str:
    """Write ``state`` to disk under ``slot``; return the path written."""
    _ensure_dir()
    data = _stamp(state, slot)
    path = _slot_path(slot)
    # Write atomically-ish: dump to a temp file then rename, so a crash mid-write
    # cannot leave a half-written save behind.
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, sort_keys=True, ensure_ascii=False)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, path)
    return path


def load_game(slot: str = DEFAULT_SLOT) -> Optional[Any]:
    """Return the :class:`GameState` stored under ``slot``, or ``None``."""
    path = _slot_path(slot)
    if not os.path.exists(path):
        return None
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (json.JSONDecodeError, OSError):
        return None
    return _restore(data)


def list_saves() -> List[Dict[str, Any]]:
    """Return a list of ``{slot, path, modified, size}`` for every save."""
    _ensure_dir()
    out: List[Dict[str, Any]] = []
    for name in sorted(os.listdir(SAVE_DIR)):
        if not name.endswith(".json"):
            continue
        full = os.path.join(SAVE_DIR, name)
        try:
            stat = os.stat(full)
        except OSError:
            continue
        out.append({
            "slot": name[:-5],
            "path": full,
            "modified": stat.st_mtime,
            "size": stat.st_size,
        })
    # New later saves first.
    out.sort(key=lambda d: d["modified"], reverse=True)
    return out


def delete_save(slot: str = DEFAULT_SLOT) -> bool:
    """Remove the save for ``slot``; True if it existed."""
    path = _slot_path(slot)
    if os.path.exists(path):
        os.remove(path)
        return True
    return False


def save_exists(slot: str = DEFAULT_SLOT) -> bool:
    """True when a save file exists for ``slot``."""
    return os.path.exists(_slot_path(slot))


def latest_save() -> Optional[Dict[str, Any]]:
    """The most recently modified save, or ``None`` when there are none."""
    saves = list_saves()
    return saves[0] if saves else None


# -- internal helpers ------------------------------------------------------

def _stamp(state, slot: str) -> Dict[str, Any]:
    """Return the on-disk shape of a save: the state plus a little metadata."""
    data = state.to_dict() if hasattr(state, "to_dict") else dict(state)
    data["_meta"] = {
        "slot": slot,
        "saved_at": time.time(),
        "saved_at_human": time.strftime("%Y-%m-%d %H:%M:%S"),
        "version": 1,
    }
    return data


def _restore(data: Dict[str, Any]):
    """Rebuild a ``GameState`` from its saved dict form."""
    # Import lazily to avoid a circular import at module load.
    from .state import GameState

    clean = {k: v for k, v in data.items() if not k.startswith("_")}
    return GameState.from_dict(clean)
