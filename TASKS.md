# Pathworks build plan

## Architecture (dependency direction, one way)
- `correspondences.py`  -> symbolic data (source of truth: 777_tables.txt)
- `content/base.py`      -> content model (Journey/Scene/Choice/Challenge + builders)
- `content/paths/*`      -> the 22 path modules (11-32), each exposes build() -> Journey
- `content/paths/package.py` -> assembles all path modules into {number: Journey}
- `engine/*`             -> state, parser, renderer, persistence, commands
- `engine/game.py`       -> the main loop: render, parse, advance, persist
- `main.py`             -> entry point

Dependency rule: content depends on base; engine depends on content; content never imports engine.

## Build order (small incremental pieces, verified as we go)
1. paths/_helpers.py       shared builder helpers for path scenes
2. paths/package.py         assembler -> {number: Journey}
3. reference path modules   paths 11, 12, 13 (to prove the architecture)
4. engine/game.py           the game loop (render/parse/advance/persist)
5. main.py                 entry point
6. verify: fresh run prologue -> hub -> a path, plus save/resume
7. then the remaining 19 path modules