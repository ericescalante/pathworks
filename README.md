# Pathworks

> *Ten circles of light stride up into the dark, twenty-two roads of humming
> glass running between them. The Tree does not move, but it seems to be
> leaning toward you, the way a great attention leans.*

**Pathworks** is a text adventure in the tradition of Zork — but instead of a
cursed pyramid, the dungeon is a *Tree*. You are a translator, alone in your
study, when a letter arrives that should not exist. It is the last hour of
the mundane world. The supernatural journeys begin the moment you answer it.

Twenty-two paths climb the Qabalistic Tree of Life, from **Malkuth**, the
Kingdom of earth and senses, to **Kether**, the Crown. Each path is drawn
straight from the imagery of *777* — the letters, signs, colours, numbers,
and entities of the Tree: the Ox, the Ape, the Serpent, the Hanged Man. Each
takes five to seven minutes to walk. Along the way you will answer riddles
and face trials. Some paths are stories. Some are challenges. Some are
simply the silence between the spheres.

The Tree keeps no score, but it keeps everything: your journey is saved
automatically, so you may set it down at any time and return when you are
ready to resume.

The goal is not to *win*. The goal is to be changed.

---

## Requirements

- Python 3.10 or newer
- **pyfiglet** for ASCII art title rendering: `pip install pyfiglet`

## Running the game

From the project root:

```sh
python3 main.py
```

To play without ANSI colour:

```sh
python3 main.py --no-color
```

The game opens on the prologue — *The Letter* — and from there you may walk
any of the twenty-two paths. Ordinary adventure-game verbs work
(`look`, `wait`, `again`, `inventory`); the Tree is patient and will wait for
you between sessions, since your state is checkpointed after every scene.

## Running the tests

The test suite is plain `unittest` and needs no extra tooling:

```sh
python3 -m unittest discover -s tests
```

Or to run everything and see a little more detail:

```sh
python3 -m unittest discover -s tests -v
```

To run a single test module:

```sh
python3 -m unittest tests.test_engine
```

---

## A note on the structure

- `main.py` — the entry point; wires the package onto the import path and
  hands control to the engine.
- `pathworks/` — the game itself.
  - `correspondences.py` — the symbolic source of truth (see
    `777_tables.txt`).
  - `content/` — the prologue, the hub, and the twenty-two path modules
    (`paths/p11.py` … `paths/p32.py`).
  - `engine/` — state, parser, renderer, persistence, commands, and the
    main loop.
- `tests/` — the test suite: content, correspondences, parser, commands,
  state, persistence, and end-to-end engine tests.
- `saves/` — your saved journeys.

The dependency rule is one-way: *content* never imports *engine*; *engine*
walks the *content*. The engine never invents a word of prose.

Every journey is saved automatically, and the Tree — as ever — is waiting.

---

## Stack

Little Python project generated via this AI stack:

- Engine: inoai/splash
- Model: mlx-community/Qwen4-35B-A3B-4bit
- Opencode 
- Opencode plugin for Visual Studio Code

Love is the law, love under will.
