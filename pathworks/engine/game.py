"""The main loop: render, parse, advance, persist.

The :class:`Game` object owns the loop that turns player input into movement
through the scene graphs. It is the only module that knows both the parser and
the content: it renders the current scene, reads the player's next command,
advances the graph, and persists the state after every change.

Design notes
------------

* The engine never invents content. Every word of prose comes from a
  :class:`~pathworks.content.base.Journey`; the engine only walks it.
* Choice targets follow three conventions, resolved by
  :meth:`Game._resolve_target`:

  - an empty target means "stay here";
  - the special token ``"hub"`` returns the player to the Tree of Life;
  - a ``"path:<number>"`` target enters that numbered path;
  - any other target is a scene id inside the current journey.

* A scene with an empty choice list and no challenge is a dead end. The
  prologue uses exactly one of these -- its ``"start"`` scene -- and the
  engine treats it as the hand-off to the hub, as the content intends.
* Saving is automatic: the state is checkpointed to the default slot after
  every scene change, so the player can resume at any moment.
"""

from __future__ import annotations

import os
import sys
from typing import Dict, List, Optional, Tuple

from ..content import registry
from ..content.base import Challenge, Journey, Scene
from .commands import dispatch_meta, how_to_play
from .parser import Command, ParseError, Parser
from .persistence import (DEFAULT_SLOT, delete_save, latest_save, list_saves,
                         load_game, save_game)
from .renderer import Renderer
from .state import GameState

__all__ = ["Game", "main", "run"]


# The canonical meta-verbs the engine itself answers. ``dispatch_meta``
# handles the in-fiction ones (look/inventory/wait/again); the loop here
# intercepts the others (save/load/quit/map/tree) because they need the
# engine, not the content.
_META_COMMANDS = {
    "save", "load", "restore", "resume", "quit", "exit",
    "look", "inventory", "inv", "i", "map", "tree",
    "wait", "z", "again", "redo", "help",
}

# A path is "open" when the player has stood in at least one of the spheres
# it joins. This mirrors the rule the hub itself states.
_OPEN_RULE = "at least one of the spheres it joins"


class Game:
    """One playthrough of Pathworks: state, scenes, and the loop between."""

    def __init__(self,
                 state: Optional[GameState] = None,
                 use_colour: bool = True,
                 width: int = 78,
                 slot: str = DEFAULT_SLOT) -> None:
        self.state = state if state is not None else GameState()
        self.renderer = Renderer(use_colour=use_colour, width=width)
        self.parser = Parser()
        self.slot = slot
        self.turn_count = 0

    # -- entry points ------------------------------------------------------

    def run(self) -> None:
        """The full game: title screen, resume-or-fresh decision, and loop."""
        self._clear_screen()
        self._title_screen()
        self._boot()
        self._show_instructions()
        self._loop()

    def _show_instructions(self) -> None:
        """Print the how-to-play note, so the player is never lost.

        Shown once after boot -- whether the journey is new or resumed --
        before the first prompt, and again whenever the player asks for
        'help'.
        """
        self.renderer.system(how_to_play())

    # -- boot ----------------------------------------------------------------

    def _clear_screen(self) -> None:
        """Clear the terminal screen when the game boots."""
        import os
        os.system('cls' if os.name == 'nt' else 'clear')

    def _title_screen(self) -> None:
        r = self.renderer
        from . import titles
        
        # Get the full title screen
        screen = titles.title_screen(self.renderer.width)
        
        # Render the title (PATHWORKS) with gradient
        # Lines 2-6 are the pyfiglet title
        for line in screen[2:7]:
            if line.strip():
                r.art([line])
        
        # Render the subtitle and rule
        r.system(screen[8])  # subtitle
        r.system(screen[9])  # rule
        r.system("")
        
        # Render the tree with gradient
        # Lines 11+ are the tree; the last three lines are blank/invitation/blank,
        # so stop two short of the end to keep the invitation out of the tree art.
        tree_lines = screen[11:-2]
        for line in tree_lines:
            if line.strip():
                r.art([line])
        
        # Render the invitation
        for line in screen[-3:]:
            if line.strip():
                r.system(line)
        
        r.system("")




    def _boot(self) -> None:
        """Set up a new game, or offer to resume the saved one."""
        saves = list_saves()
        if saves:
            amount = "save" if len(saves) == 1 else "saves"
            names = " and ".join(s["slot"] for s in saves[:3])
            if len(saves) > 3:
                names += f", and {len(saves) - 3} other {amount}"
            r = self.renderer
            r.system(f"You have {amount} stored: {names}.")
            if self._confirm("Which save would you like to load? ",
                             defaults="yes",
                             allow_empty=True):
                self._load_slot(saves[0]["slot"])
                return
            if self._confirm("Start a new journey from the beginning? ",
                             defaults="yes"):
                self._new_game()
                return
        self._new_game()

    def _new_game(self) -> None:
        self.state = GameState()
        self._set_location("prologue", "")

    def _load_slot(self, slot: str) -> None:
        # ``load_game`` already returns a rebuilt ``GameState`` (it runs the
        # saved dict through ``GameState.from_dict`` internally), so use it
        # directly rather than converting a second time.
        state = load_game(slot)
        if state is None:
            self.renderer.system("The requested save could not be read.")
            return
        self.state = state
        self.slot = slot
        self._set_location(self.state.location, self.state.scene,
                            fresh=True)
        self.renderer.system("Your journey continues. The Tree is waiting.")

    # -- the loop --------------------------------------------------------------

    def _loop(self) -> None:
        """Read, evaluate, and advance: the heart of the engine."""
        while True:
            scene = self._current_scene()
            if scene is None:
                # Location lost (e.g. a load produced an unknown scene): the
                # only recovery is the hub.
                self._set_location("hub", "hall")
                continue

            self._render_scene(scene)

            if scene.challenge is not None:
                command = self._read_command()
                if command is None:
                    return
                self._resolve_challenge(scene, command.raw)
            else:
                command = self._read_command()
                if command is None:
                    return
                self._process_command(command)

            self.state.turns += 1

    def _read_command(self) -> Optional[Command]:
        """Prompt for input and parse it. Returns None on quit."""
        try:
            self.renderer.prompt("")
            raw = input()
        except (KeyboardInterrupt, EOFError):
            self._save()
            self.renderer.system("")
            self.renderer.system("Your journey is held in memory, alone.")
            return None

        try:
            return self.parser.parse(raw)
        except ParseError:
            self.renderer.system(
                "The Tree doesn't understand those words. Type 'help' to "
                "see what you can say.")
            return self._read_command()

    # -- scene rendering -------------------------------------------------------

    def _current_scene(self) -> Optional[Scene]:
        """The scene the player currently stands in, or None if unresolved."""
        journey = self._current_journey()
        if journey is None:
            return None
        if self.state.scene:
            return journey.scene(self.state.scene)
        return journey.scene(journey.entry)

    def _current_journey(self) -> Optional[Journey]:
        """Resolve the current location string to its Journey."""
        try:
            return registry.resolve(self.state.location)
        except KeyError:
            return None

    def _render_scene(self, scene: Scene) -> None:
        """Paint the current scene: title, prose, and the leads out of it."""
        r = self.renderer
        r.blank()
        if scene.title:
            r.heading(scene.title)
        r.blank()

        for paragraph in scene.paragraphs():
            r.scene(paragraph)

        if scene.challenge is not None:
            self._render_challenge(scene)
        else:
            self._render_choices(scene)

    def _render_choices(self, scene: Scene) -> None:
        """List the available leads, or close the scene out."""
        r = self.renderer
        leads = [choice.label for choice in scene.choices]
        r.divider()
        if not leads:
            # A scene with no out: the only way forward is the hub.
            r.system("(The way opens onto the Tree.)")
            self._set_location("hub", "hall")
            return
        for i, line in enumerate(leads, 1):
            r.system(f"  {i}. {line}")
        r.prompt("")

    def _render_challenge(self, scene: Scene) -> None:
        """An interactive scene reads differently: the question hangs."""
        r = self.renderer
        if scene.challenge.prompt:
            r.blank()
            r.thought(scene.challenge.prompt)
        r.prompt("")

    # -- movement ----------------------------------------------------------------

    def _set_location(self, location: str, scene_id: str,
                      fresh: bool = False) -> None:
        """Move the player to a location and scene, and remember the change."""
        self.state.location = location
        self.state.scene = scene_id

        if fresh:
            return

        journey = self._current_journey()
        if journey is not None and self._should_autosave(journey):
            self._save()

    def _should_autosave(self, journey: Journey) -> bool:
        """Autosave on every meaningful scene transition, but not on entry."""
        return journey.number != 0 or self.state.location != "prologue"

    def _process_command(self, command: Command) -> None:
        """Take a parsed input and act on it: meta, numbers, travel, speak."""
        if not command.raw:
            return

        # Meta verbs the engine answers directly.
        if command.verb in ("save", "load", "restore", "resume", "quit",
                            "exit", "map", "tree"):
            if self._meta(command):
                return
            # fall through for "map"/"tree" handled below? no: handled here.

        if command.verb in _META_COMMANDS:
            result = dispatch_meta(command.verb, command.noun, self.state,
                                   self.renderer)
            if result:
                self.renderer.system(result)
            return

        # Numeric: pick a choice by number.
        if command.verb.isdigit():
            self._take_number(int(command.verb))
            return

        # Travel to another world?
        if command.verb in ("travel", "go", "move", "walk", "ascend",
                            "descend", "enter", "path"):
            if self._travel(command.noun):
                return

        # Otherwise: the player is trying to do something the world has no
        # rule for. Give them the room to say what they mean -- and the way
        # back to the list of words the Tree does answer.
        self.renderer.system(
            "You can't do that here. The Tree only offers what it offers. "
            "Type 'help' to see what you can say.")

    def _meta(self, command: Command) -> bool:
        """Handle save / load / quit / map. Returns True if handled."""
        if command.verb == "save":
            self._save()
            return True
        if command.verb == "load":
            if self._load_slot(command.noun or DEFAULT_SLOT):
                pass
            return True
        if command.verb == "quit":
            self._save()
            self.renderer.system("Holding that to the last, your journey "
                                 "ends here. Not all journeys do.")
            raise SystemExit(0)
        if command.verb in ("map", "tree"):
            self._show_map()
        return True

    def _show_map(self) -> None:
        """A compact rendering of the Tree: spheres, visits, and open paths."""
        from ..correspondences import sephira as _sephira_data
        r = self.renderer
        visited = set(self.state.visited)
        r.blank()
        r.system("                     THE TREE OF LIFE")
        r.system("")
        for n in range(1, 11):
            s = _sephira_data(n).name
            mark = "*" if n in visited else " "
            r.system(f" {mark} ({n:>2}) {s}")
        r.system("")
        open_paths = self._open_paths()
        if open_paths:
            r.system("Open paths: " + ", ".join(str(p) for p in open_paths))
        else:
            r.system("No paths stand open to you.")

    def _open_paths(self) -> List[int]:
        """Paths whose join-spheres the player has at least one of visited.

        A path is open when the player has stood in at least one of the spheres
        it joins. Only paths that are actually registered -- their module exists
        in the package -- are considered, so the list reflects what the game
        truly offers, not what the *777* describes in the abstract.
        """
        result: List[int] = []
        for number in registry.all_numbers():
            journey = registry.journey_for(number)
            endpoints = _endpoints(_connections_of(journey))
            if any(n in self.state.visited for n in endpoints):
                result.append(number)
        return result

    def _take_number(self, number: int) -> None:
        """Select the Nth lead the renderer offered."""
        scene = self._current_scene()
        if scene is None:
            return
        idx = number - 1
        if 0 <= idx < len(scene.choices):
            choice = scene.choices[idx]
            self._resolve_target(choice.target, sourcechoice=choice.label)

    def _travel(self, raw: str) -> bool:
        """Parse a travel attempt: 'path <number>' or a sphere name."""
        if not raw:
            self.renderer.system(
                "Travel where? The Tree is before you. Type 'map' to see "
                "the roads that stand open.")
            return True

        tokens = [t for t in raw.lower().split() if t.isalpha() or t.isdigit()]
        if not tokens:
            self.renderer.system("Travel where? The Tree is before you.")
            return True

        # A number anywhere in the phrase names the path: "29", "path 29",
        # "go to path 29". Whether the path opens or refuses, the command is
        # spent -- the engine has said its piece -- so there is nothing left to
        # parse and we stop here rather than falling through to the refusal.
        for token in tokens:
            if token.isdigit():
                self._enter_path(int(token))
                return True

        # No number: the player named a place instead. Only numbered paths open,
        # so the Tree does not know the name.
        self.renderer.system(
            "There is no road there by that name. Speak a path's name or "
            "number, or type 'map' to see the roads that stand open.")
        return True

    def _enter_path(self, number: int) -> bool:
        """Open the numbered path, if the Tree allows it."""
        if number < 11 or number > 32:
            self.renderer.system(
                "The Tree knows no path of that number. It knows twenty-two.")
            return True

        journey = registry.journey_for(number)
        endpoints = _endpoints(journey_scene := _connections_of(journey))
        if not any(n in self.state.visited for n in endpoints):
            self.renderer.system(
                "The glass is dark. You have not stood in either sphere "
                "this path joins, so it does not open to you.")
            return True

        self._set_location(f"path:{number}", journey.entry, fresh=True)
        self.renderer.banner(journey.title, journey.subtitle)
        return False

    def _resolve_target(self, target: str, sourcechoice: str = "") -> None:
        """Move to a target: '' stay, 'hub' the Tree, 'path:N', or a scene."""
        if target == "":
            return  # stay where we are
        if target == "hub":
            self._set_location("hub", "hall")
            return
        if target.startswith("path:"):
            raw = target[len("path:"):]
            try:
                number = int(raw)
            except ValueError:
                self.renderer.system("The Glass doesn't know that road.")
                return
            if self._enter_path(number):
                return
            return

        # A scene id in the current journey.
        scene = self._current_scene()
        journey = self._current_journey()
        if scene is not None and journey is not None:
            if target in journey.scenes:
                self._set_location(self.state.location, target)
                return
        self.renderer.system("The way we traveled leads none of us knows "
                             "where.")

    # -- the challenge interface ----------------------------------------------------

    def _resolve_challenge(self, scene: Scene, answer: str) -> None:
        """Read a challenge answer, then advance or loop the scene."""
        challenge = scene.challenge
        if challenge is None:
            return

        if answer.lower().strip() == "hint":
            hint = challenge.hint or "There is no hint; the question is whole."
            self.renderer.system(f"* {hint}")
            return

        if _answer_matches(answer, challenge.accepts):
            self.renderer.system("What you said is true. The scene opens.")
            self._mark_solved(scene)
            self._advance(challenge.on_success)
        else:
            wrong = self._wrong_guess(scene, challenge, answer)
            if wrong:
                self._advance(wrong)

    def _wrong_guess(self, scene: Scene, challenge: Challenge,
                     answer: str) -> Optional[str]:
        """A wrong answer: try again, or give up if the scene says so."""
        self.turn_count += 0  # turns are counted by the loop
        remaining = challenge.attempts
        if remaining is not None and remaining > 0:
            # The scene may cap attempts; we don't track them per-challenge
            # across saves, so simply loop back for another go.
            self.renderer.system(
                f"The way is closed. Try again. ({remaining} "
                f"{'try' if remaining == 1 else 'tries'} remain)")
            return scene.scene_id if challenge.on_failure == "" else None

        if challenge.give_up:
            self.renderer.system("The path gives way. You may move on.")
            return challenge.give_up
        return None

    def _mark_solved(self, scene: Scene) -> None:
        """Record the challenge as solved so it is never asked twice."""
        self.state.mark_solved(f"{self.state.location}:{scene.scene_id}")

    def _advance(self, target: str) -> None:
        """Follow a challenge's on_success / on_failure target."""
        self._resolve_target(target)

    # -- persistence ----------------------------------------------------------------

    def _save(self) -> None:
        try:
            save_game(self.state, self.slot)
        except OSError as exc:
            self.renderer.system(f"Saving failed: {exc}")

    # -- questions -------------------------------------------------------------------

    def _confirm(self, message: str,
                 defaults: Optional[bool] = None,
                 allow_empty: bool = False) -> bool:
        """A yes/no question; None means the caller decides the default."""
        answer = self._ask(message)
        if not answer:
            return bool(defaults) if defaults is not None else allow_empty
        return answer.lower() in ("y", "yes")

    def _ask(self, message: str) -> str:
        try:
            self.renderer.prompt(message)
            return input().strip()
        except (KeyboardInterrupt, EOFError):
            return ""


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _endpoints(connections: str) -> Tuple[int, ...]:
    """Return the sphere numbers a connection string joins, ascending."""
    import re
    nums = [int(n) for n in re.findall(r"\d+", connections)]
    return tuple(sorted(set(nums[-2:]))) if len(nums) >= 2 else ()


def _connections_of(journey: Journey) -> str:
    """The connection string of a journey's world, for the open-path rule.

    A Journey does not carry its own connection string; the path registry does.
    We read it from the correspondences module, which is the source of truth.
    """
    from ..correspondences import path as _path_data
    return _path_data(journey.number).connections


def _answer_matches(answer: str, accepts: List[str]) -> bool:
    """True if the player's answer matches any accepted form.

    Matching is case-insensitive and ignores punctuation; an accepted answer
    counts if it appears as a substring of the player's input, so "the ox"
    matches "an ox" and "ox" alone.
    """
    def normalize(text: str) -> str:
        return "".join(ch for ch in text.lower() if ch.isalnum() or ch.isspace())

    norm = " ".join(normalize(answer).split())
    if not norm:
        return False
    for accepted in accepts:
        norm_acc = " ".join(normalize(accepted).split())
        if norm_acc and norm_acc in norm:
            return True
    return False


def registry_path_name(number: int) -> str:
    """Human name of a path number, e.g. 11 -> 'Ox (אלף)'."""
    from ..correspondences import path as _path_data
    p = _path_data(number)
    return f"{p.name} ({p.hebrew})"


def run(args: Optional[List[str]] = None) -> int:
    """Entry point for ``python -m pathworks`` and the console script."""
    args = args or sys.argv[1:]
    colour = _colour_allowed(args)
    width = _terminal_width()

    game = Game(use_colour=colour, width=width)
    try:
        game.run()
    except (KeyboardInterrupt, SystemExit):
        game._save()
    return 0


def _colour_allowed(args: List[str]) -> bool:
    """Honour the --no-color flag and the NO_COLOR environment."""
    if "--no-color" in args:
        return False
    if os.environ.get("NO_COLOR"):
        return False
    return sys.stdout.isatty()


def _terminal_width() -> int:
    """Terminal width, clamped to a readable range."""
    try:
        width = int(os.environ.get("COLUMNS", "0"))
    except ValueError:
        width = 0
    if width <= 0:
        try:
            width = os.get_terminal_size().columns
        except (AttributeError, OSError, ValueError):
            width = 78
    return max(50, min(width - 2, 100))


def main() -> int:
    """Console entry point."""
    return run()


if __name__ == "__main__":
    raise SystemExit(main())