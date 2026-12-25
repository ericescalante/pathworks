"""Tests for :mod:`pathworks.engine.commands` -- the in-fiction meta-verbs.

``dispatch_meta`` answers the verbs that belong to the engine rather than to any
particular path: ``look``, ``inventory``, ``wait``, ``again``. Each handler is
stateless: it reads the :class:`GameState` and returns words, or ``None`` when
it has nothing to say.
"""

from __future__ import annotations

import unittest

from pathworks.engine import commands
from pathworks.engine.state import GameState


class DispatchTest(unittest.TestCase):
    def test_an_unknown_verb_returns_none(self):
        result = commands.dispatch_meta("florb", "", GameState(), renderer=None)
        self.assertIsNone(result)

    def test_a_known_verb_returns_a_string(self):
        result = commands.dispatch_meta("wait", "", GameState(), renderer=None)
        self.assertIsInstance(result, str)
        self.assertTrue(result)


class LookTest(unittest.TestCase):
    def test_looking_with_no_noun_is_a_generic_prompt(self):
        result = commands.dispatch_meta("look", "", GameState(), renderer=None)
        self.assertIsInstance(result, str)
        self.assertTrue(result)

    def test_looking_at_a_noun_says_nothing_new(self):
        result = commands.dispatch_meta("look", "lamp", GameState(), renderer=None)
        self.assertIsInstance(result, str)


class InventoryTest(unittest.TestCase):
    def test_an_empty_inventory_reports_as_much(self):
        result = commands.dispatch_meta("inventory", "", GameState(), renderer=None)
        self.assertIsInstance(result, str)
        self.assertIn("nothing", result.lower())

    def test_a_full_inventory_lists_the_items(self):
        s = GameState()
        s.inventory = {"lamp", "key", "chalice"}
        result = commands.dispatch_meta("inventory", "", s, renderer=None)
        self.assertIn("lamp", result)
        self.assertIn("key", result)
        self.assertIn("chalice", result)

    def test_inventory_is_sorted(self):
        s = GameState()
        s.inventory = {"zebra", "apple", "mango"}
        result = commands.dispatch_meta("inventory", "", s, renderer=None)
        # The handler sorts the items; check the order is alphabetical.
        self.assertLess(result.index("apple"), result.index("mango"))
        self.assertLess(result.index("mango"), result.index("zebra"))


class WaitTest(unittest.TestCase):
    def test_waiting_says_time_passes(self):
        result = commands.dispatch_meta("wait", "", GameState(), renderer=None)
        self.assertIsInstance(result, str)
        self.assertTrue(result)


class AgainTest(unittest.TestCase):
    def test_again_reports_nothing_to_repeat(self):
        result = commands.dispatch_meta("again", "", GameState(), renderer=None)
        self.assertIsInstance(result, str)
        self.assertTrue(result)


class HelpTest(unittest.TestCase):
    """The help verb lists the verbs the engine really answers."""

    def test_help_lists_every_verb_it_advertises(self):
        result = commands.dispatch_meta("help", "", GameState(), renderer=None)
        self.assertIsInstance(result, str)
        for verb in ("look", "inventory", "wait", "again", "map",
                     "travel", "save", "load", "help", "quit"):
            self.assertIn(verb, result)

    def test_help_points_the_player_at_the_words_that_never_change(self):
        result = commands.dispatch_meta("help", "", GameState(), renderer=None)
        self.assertIn("'help'", result)


class HowToPlayTest(unittest.TestCase):
    """The note shown at the start of a journey, and after a load."""

    def test_how_to_play_lists_the_core_verbs(self):
        text = commands.how_to_play()
        for verb in ("look", "travel", "map", "save"):
            self.assertIn(verb, text)

    def test_how_to_play_points_at_the_help_verb(self):
        text = commands.how_to_play()
        self.assertIn("'help'", text)
        self.assertIn("'?'", text)


if __name__ == "__main__":
    unittest.main()
