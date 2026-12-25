"""Tests for :mod:`pathworks.engine.parser` -- the Zork-style command parser.

The parser turns a raw line into a :class:`Command`. These tests check the
classic Infocom behaviours: lower-casing, punctuation stripping, synonym
folding, preposition splitting, and the meta-verb table.
"""

from __future__ import annotations

import unittest

from pathworks.engine.parser import Command, ParseError, Parser


class BasicParseTest(unittest.TestCase):
    def setUp(self):
        self.parser = Parser()

    def test_a_bare_verb_becomes_a_command(self):
        cmd = self.parser.parse("look")
        self.assertEqual(cmd.verb, "look")
        self.assertEqual(cmd.noun, "")

    def test_a_verb_and_noun_become_a_command(self):
        cmd = self.parser.parse("take the lamp")
        self.assertEqual(cmd.verb, "take")
        self.assertEqual(cmd.noun, "the lamp")

    def test_input_is_lower_cased(self):
        cmd = self.parser.parse("TAKE THE LAMP")
        self.assertEqual(cmd.verb, "take")
        self.assertEqual(cmd.noun, "the lamp")

    def test_leading_and_trailing_whitespace_is_stripped(self):
        cmd = self.parser.parse("  take the lamp  ")
        self.assertEqual(cmd.verb, "take")
        self.assertEqual(cmd.noun, "the lamp")

    def test_punctuation_is_ignored(self):
        # The "?" is stripped; everything after the first token becomes the
        # noun, so "what is this?" -> verb "what", noun "is this".
        cmd = self.parser.parse("what is this?")
        self.assertEqual(cmd.noun, "is this")

    def test_punctuation_is_stripped_from_a_verb(self):
        cmd = self.parser.parse("take the lamp!")
        self.assertEqual(cmd.verb, "take")

    def test_a_trailing_preposition_becomes_the_preposition(self):
        cmd = self.parser.parse("take the key with the crowbar")
        self.assertEqual(cmd.verb, "take")
        self.assertEqual(cmd.noun, "the key")
        self.assertEqual(cmd.preposition, "with")

    def test_raw_is_preserved(self):
        cmd = self.parser.parse("Take the lamp")
        self.assertEqual(cmd.raw, "Take the lamp")

    def test_tokens_are_the_whole_line(self):
        cmd = self.parser.parse("take the big blue lamp")
        self.assertEqual(cmd.tokens, ["take", "the", "big", "blue", "lamp"])

    def test_a_number_is_a_valid_verb(self):
        # The engine uses bare digits to pick a numbered choice.
        cmd = self.parser.parse("11")
        self.assertEqual(cmd.verb, "11")
        self.assertTrue(cmd.verb.isdigit())


class SynonymFoldingTest(unittest.TestCase):
    """Classic verb synonyms fold onto canonical verbs."""

    def setUp(self):
        self.parser = Parser()

    def test_take_synonyms_fold_to_take(self):
        for raw in ("grab", "get", "carry", "hold"):
            cmd = self.parser.parse(f"{raw} the lamp")
            self.assertEqual(cmd.verb, "take", f"{raw!r} did not fold to 'take'")

    def test_look_synonyms_fold_to_look(self):
        for raw in ("examine", "inspect", "check", "observe"):
            cmd = self.parser.parse(f"{raw} around")
            self.assertEqual(cmd.verb, "look", f"{raw!r} did not fold to 'look'")

    def test_go_synonyms_fold_to_go(self):
        for raw in ("walk", "travel", "climb", "ascend", "descend"):
            cmd = self.parser.parse(f"{raw} north")
            self.assertEqual(cmd.verb, "go", f"{raw!r} did not fold to 'go'")

    def test_speak_synonyms_fold_to_speak(self):
        for raw in ("say", "talk", "tell", "ask"):
            cmd = self.parser.parse(f"{raw} yes")
            self.assertEqual(cmd.verb, "speak", f"{raw!r} did not fold to 'speak'")

    def test_an_unknown_verb_is_left_alone(self):
        cmd = self.parser.parse("florb the lamp")
        self.assertEqual(cmd.verb, "florb")


class MetaVerbTest(unittest.TestCase):
    """The parser folds the engine's own verbs before the engine sees them."""

    def setUp(self):
        self.parser = Parser()

    def test_l_folds_to_look(self):
        self.assertEqual(self.parser.parse("l").verb, "look")

    def test_i_folds_to_inventory(self):
        self.assertEqual(self.parser.parse("i").verb, "inventory")

    def test_z_folds_to_wait(self):
        self.assertEqual(self.parser.parse("z").verb, "wait")

    def test_inventory_folds_to_its_canonical_form(self):
        self.assertEqual(self.parser.parse("inventory").verb, "inventory")

    def test_tree_folds_to_map(self):
        self.assertEqual(self.parser.parse("tree").verb, "map")


class ErrorTest(unittest.TestCase):
    def test_empty_input_raises_parse_error(self):
        parser = Parser()
        with self.assertRaises(ParseError):
            parser.parse("")

    def test_whitespace_only_raises_parse_error(self):
        parser = Parser()
        with self.assertRaises(ParseError):
            parser.parse("   ")

    def test_punctuation_only_raises_parse_error(self):
        parser = Parser()
        with self.assertRaises(ParseError):
            parser.parse("!?!")


class CommandQueryTest(unittest.TestCase):
    """The ``matches`` helper on a parsed command."""

    def setUp(self):
        self.parser = Parser()

    def test_matches_a_single_word(self):
        cmd = self.parser.parse("turn off the lamp")
        self.assertTrue(cmd.matches("lamp", "off"))

    def test_matches_ignores_case(self):
        cmd = self.parser.parse("turn OFF the LAMP")
        self.assertTrue(cmd.matches("lamp", "off"))

    def test_matches_fails_when_a_word_is_missing(self):
        cmd = self.parser.parse("turn on the lamp")
        self.assertFalse(cmd.matches("lamp", "off"))

    def test_partial_words_do_not_count(self):
        cmd = self.parser.parse("turn on the lamp")
        self.assertFalse(cmd.matches("lampy", "off"))


if __name__ == "__main__":
    unittest.main()
