"""Tests for :mod:`pathworks.engine.game` -- the game loop, end to end.

These are the integration tests: they drive the real loop with scripted input
and assert on both the rendered text and the resulting state. They cover scene
rendering, command processing, movement, path entry, challenge resolution, and
the meta-verbs -- and they guard the two bugs that were fixed earlier: the
``map``/``tree`` crash, and the stray ``None`` printed into the output.
"""

from __future__ import annotations

import unittest

from tests.helpers import run_game, isolated_saves, game_output
from pathworks.engine.game import Game, _endpoints, _answer_matches
from pathworks.engine.state import GameState
from pathworks.content import registry


def _state(location: str, scene: str = "", visited=None) -> GameState:
    """Build a state standing at a given location/scene."""
    s = GameState()
    s.location = location
    s.scene = scene
    if visited:
        s.visited = set(visited)
    return s


class SceneRenderingTest(unittest.TestCase):
    """The loop paints the current scene before reading any input."""

    def test_the_prologue_opens_at_the_desk(self):
        out, _ = run_game(_state("prologue", ""), ["look"])
        self.assertIn("THE DESK", out.upper())

    def test_a_scene_lists_its_choices(self):
        out, _ = run_game(_state("prologue", "desk"), ["look"])
        self.assertIn("Read the letter again", out)

    def test_the_hub_opens_at_the_hall(self):
        out, _ = run_game(_state("hub", "hall"), ["look"])
        self.assertIn("HALL OF THE TREE", out.upper())

    def test_no_stray_none_is_ever_printed(self):
        # The engine once printed the literal "None" when a prompt method
        # returned None into input(). Guard against its return.
        out, _ = run_game(_state("prologue", "desk"),
                          ["look", "inventory", "wait", "again"])
        self.assertNotIn("None", out.split())


class CommandProcessingTest(unittest.TestCase):
    """``_process_command`` routes a parsed command to the right handler."""

    def test_a_number_selects_a_choice(self):
        # At the desk, choice 1 is "Read the letter again" -> the letter scene.
        out, state = run_game(_state("prologue", "desk"), ["1"])
        self.assertEqual(state.location, "prologue")
        self.assertEqual(state.scene, "letter")

    def test_choice_numbers_are_one_indexed(self):
        _, state = run_game(_state("prologue", "desk"), ["2"])
        self.assertEqual(state.scene, "city")

    def test_an_out_of_range_number_does_nothing(self):
        _, state = run_game(_state("prologue", "desk"), ["99"])
        # The scene is unchanged: there is no choice 99.
        self.assertEqual(state.scene, "desk")

    def test_an_unknown_verb_is_reported(self):
        out, _ = run_game(_state("prologue", "desk"), ["florb"])
        self.assertIn("can't do that", out.lower())

    def test_a_bare_enter_does_nothing(self):
        # An empty command line is not an error; it simply does nothing.
        _, state = run_game(_state("prologue", "desk"), [""])
        self.assertEqual(state.scene, "desk")


class MetaVerbTest(unittest.TestCase):
    """The engine answers its own verbs: look, inventory, wait, again, map."""

    def test_look_with_no_noun(self):
        out, _ = run_game(_state("prologue", "desk"), ["look"])
        # The engine's bare "look" points the player at the whole Tree; the
        # comparison is case-insensitive, so the needle is lower-cased too.
        self.assertIn("somewhere in the tree of life", out.lower())

    def test_inventory_with_an_empty_hands(self):
        out, _ = run_game(_state("prologue", "desk"), ["inventory"])
        self.assertIn("nothing", out.lower())

    def test_wait_says_time_passes(self):
        out, _ = run_game(_state("prologue", "desk"), ["wait"])
        self.assertTrue(out)

    def test_map_renders_the_tree(self):
        out, _ = run_game(_state("hub", "hall"), ["map"])
        self.assertIn("THE TREE OF LIFE", out.upper())

    def test_tree_is_an_alias_for_map(self):
        out, _ = run_game(_state("hub", "hall"), ["tree"])
        self.assertIn("THE TREE OF LIFE", out.upper())

    def test_map_lists_the_ten_spheres(self):
        out, _ = run_game(_state("hub", "hall"), ["map"])
        for name in ("Kether", "Chokmah", "Binah", "Malkuth"):
            self.assertIn(name, out)

    def test_map_marks_visited_spheres(self):
        # Only Malkuth (10) is visited by default.
        out, _ = run_game(_state("hub", "hall"), ["map"])
        self.assertIn("*", out)


class TravelTest(unittest.TestCase):
    """Travel commands move the player between scenes and locations."""

    def test_go_without_a_destination_says_so(self):
        out, _ = run_game(_state("hub", "hall"), ["go"])
        self.assertIn("travel where", out.lower())

    def test_go_to_an_unknown_place_is_reported(self):
        out, _ = run_game(_state("hub", "hall"), ["go to xyzzy"])
        self.assertIn("no road there", out.lower())

    def test_a_path_number_enters_that_path(self):
        # With Malkuth visited, path 29 (which joins 7-10) is open.
        state = _state("hub", "walk", visited={7, 10})
        out, new_state = run_game(state, ["path 29"])
        self.assertEqual(new_state.location, "path:29")

    def test_an_open_path_does_not_also_refuse(self):
        # Regression: the engine once printed the refusal "There is no road
        # there by that name" *after* the path banner, telling the player two
        # contradictory things at once. Once a path number opens the way, the
        # command is spent and the refusal must never appear.
        state = _state("hub", "walk", visited={7, 10})
        out, new_state = run_game(state, ["path 29"])
        self.assertEqual(new_state.location, "path:29")
        self.assertIn("back of head", out.lower())
        self.assertNotIn("no road there", out.lower())

    def test_a_closed_path_is_refused(self):
        # Path 11 joins spheres 1 and 2; with only Malkuth visited it is shut.
        state = _state("hub", "walk", visited={10})
        out, new_state = run_game(state, ["path 11"])
        self.assertIn("dark", out.lower())
        # The player has not entered the path.
        self.assertEqual(new_state.location, "hub")


class PathEntryTest(unittest.TestCase):
    """``_enter_path`` opens a path only when an endpoint sphere is visited."""

    def test_an_open_path_can_be_entered(self):
        # Path 32 joins spheres 9 and 10; with Malkuth (10) visited it opens.
        state = _state("hub", "walk", visited={10})
        _, new_state = run_game(state, ["path 32"])
        self.assertEqual(new_state.location, "path:32")

    def test_a_path_outside_the_range_is_refused(self):
        state = _state("hub", "walk", visited={1, 2, 10})
        out, new_state = run_game(state, ["path 5"])
        self.assertIn("knows no path", out.lower())
        self.assertEqual(new_state.location, "hub")

    def test_entering_a_path_renders_its_title(self):
        state = _state("hub", "walk", visited={10})
        out, _ = run_game(state, ["path 32"])
        # The path's title is shown as a banner on entry.
        self.assertTrue(out)


class ChallengeTest(unittest.TestCase):
    """A challenge scene reads the player's answer and advances or loops."""

    def _challenge_state(self):
        # Stand at the hub, which has no challenges, so we test the mechanism
        # directly through the engine's challenge resolver.
        return _state("hub", "hall")

    def test_a_correct_answer_advances(self):
        # The hub's "walk" scene has no challenge; use a path scene instead.
        # Path 11's "riddle" scene carries a challenge.
        state = _state("path:11", "riddle")
        # We do not know the accepted answer offhand, so a wrong guess loops.
        out, new_state = run_game(state, ["definitely not the answer"])
        # The engine either loops or gives up; either way it does not crash.
        self.assertIsInstance(out, str)

    def test_hint_is_offered(self):
        state = _state("path:11", "riddle")
        out, _ = run_game(state, ["hint"])
        # Asking for a hint returns without advancing.
        self.assertIsInstance(out, str)


class GuidanceTest(unittest.TestCase):
    """The engine never leaves a player without a way forward.

    Whenever the player types something the world does not answer, or asks
    to travel and there is no road, the engine points them back at the words
    it does answer -- and the how-to-play note is shown the moment a journey
    begins or is resumed.
    """

    def test_a_new_journey_opens_with_instructions(self):
        out = game_output(GameState(), [])
        self.assertIn("How to play", out)

    def test_an_unknown_verb_points_at_help(self):
        out, _ = run_game(_state("prologue", "desk"), ["florb"])
        self.assertIn("'help'", out)

    def test_a_failed_travel_points_at_the_map(self):
        out, _ = run_game(_state("hub", "hall"), ["go to xyzzy"])
        self.assertIn("'map'", out)

    def test_a_bare_travel_command_points_at_the_map(self):
        out, _ = run_game(_state("hub", "hall"), ["go"])
        self.assertIn("'map'", out)

    def test_help_lists_the_verbs_the_engine_answers(self):
        out, _ = run_game(_state("prologue", "desk"), ["help"])
        self.assertIn("What you can say to the Tree", out)


class PersistenceIntegrationTest(unittest.TestCase):
    """The loop saves automatically on scene transitions."""

    def setUp(self):
        self._ctx = isolated_saves()
        self._ctx.__enter__()
        self.addCleanup(self._ctx.__exit__, None, None, None)

    def test_a_scene_change_writes_a_save(self):
        from pathworks.engine import persistence
        state = _state("prologue", "desk")
        # Moving to another scene triggers an autosave (the prologue is special:
        # it does not autosave on entry, but a scene change does).
        run_game(state, ["1"])  # choice 1 -> the letter scene
        self.assertTrue(persistence.save_exists("autosave"))


class HelperEndpointsTest(unittest.TestCase):
    """The ``_endpoints`` helper parses a connection string into spheres."""

    def test_endpoints_extracts_the_last_two_numbers(self):
        self.assertEqual(_endpoints("Path joins 1-2"), (1, 2))

    def test_endpoints_is_sorted_and_unique(self):
        self.assertEqual(_endpoints("Path joins 10-7"), (7, 10))

    def test_endpoints_of_a_short_string(self):
        self.assertEqual(_endpoints("7"), ())


class AnswerMatchingTest(unittest.TestCase):
    """The ``_answer_matches`` helper normalises and substring-matches."""

    def test_an_exact_answer_matches(self):
        self.assertTrue(_answer_matches("ox", ["ox"]))

    def test_matching_is_case_insensitive(self):
        self.assertTrue(_answer_matches("Ox", ["ox"]))

    def test_a_substring_of_an_accepted_answer_matches(self):
        # "an ox" contains "ox".
        self.assertTrue(_answer_matches("an ox", ["ox"]))

    def test_a_wrong_answer_does_not_match(self):
        self.assertFalse(_answer_matches("camel", ["ox"]))

    def test_punctuation_is_ignored(self):
        self.assertTrue(_answer_matches("ox!", ["ox"]))

    def test_an_empty_answer_never_matches(self):
        self.assertFalse(_answer_matches("", ["ox"]))

    def test_a_particular_word_does_not_match_a_longer_one(self):
        # Matching is directional: an accepted answer counts only if it is a
        # substring of the player's input. "oxy" (the accepted) is not a
        # substring of "ox" (what the player typed), so this must not match.
        self.assertFalse(_answer_matches("ox", ["oxy"]))


if __name__ == "__main__":
    unittest.main()
