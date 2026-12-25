"""The content package: all narrative and symbolic material for Pathworks.

Nothing here is engine code. The registry below is the single source of truth
for what paths exist and which :class:`~pathworks.content.base.Journey` each
number corresponds to. The engine (``pathworks.engine.game``) imports this
registry and knows how to walk the scene graphs it returns.
"""

from __future__ import annotations

from typing import Dict, Tuple

from . import registry as _registry

# Re-export the registry so callers can simply do
# ``from pathworks.content import registry``.
registry = _registry

__all__ = ["registry"]
