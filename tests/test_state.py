"""Tests for :mod:`pathworks.engine.state` -- the saveable game state.

The state is a flat, serialisable record of a playthrough. These tests pin the
serialisation contract: sets become sorted lists on the way out, come back as
sets on the way in, unknown keys are ignored so old saves stay loadable, and
the convenience mutators behave.
"""

from __future__ import annotations

import json
import unittest

from pathworks.engine.state import GameState


class DefaultStateTest(unittest.TestCase):
    """A fresh state begins at the bottom of the Tree, empty-handed."""

    def test_new_state_starts_in_the_prologue(self):
        s = GameState()
        self.assertEqual(s.location, "prologue")
        self.assertEqual(s.scene, "")

    def test_new_state_has_visited_malkuth_only(self):
        s = GameState()
        self.assertEqual(s.visited, {10})
        self.assertEqual(s.sephira, 10)

    def test_new_state_has_no_completed_paths(self):
        s = GameState()
        self.assertEqual(s.completed, set())
        self.assertEqual(s.solved, set())
        self.assertEqual(s.knows, set())
        self.assertEqual(s.inventory, set())

    def test_default_sets_are_not_shared_between_instances(self):
        a = GameState()
        b = GameState()
        a.visited.add(1)
        self.assertNotIn(1, b.visited, "mutable default leaked between instances")


class SerialisationTest(unittest.TestCase):
    """to_dict / from_dict must round-trip every field."""

    def _round_trip(self, state):
        return GameState.from_dict(state.to_dict())

    def test_round_trip_preserves_scalars(self):
        s = GameState()
        s.location = "path:11"
        s.scene = "approach"
        s.sephira = 1
        s.turns = 42
        back = self._round_trip(s)
        self.assertEqual(back.location, "path:11")
        self.assertEqual(back.scene, "approach")
        self.assertEqual(back.sephira, 1)
        self.assertEqual(back.turns, 42)

    def test_round_trip_preserves_sets(self):
        s = GameState()
        s.visited = {1, 2, 10}
        s.completed = {11, 32}
        s.knows = {"aleph", "ox"}
        s.inventory = {"lamp", "key"}
        back = self._round_trip(s)
        self.assertEqual(back.visited, {1, 2, 10})
        self.assertEqual(back.completed, {11, 32})
        self.assertEqual(back.knows, {"aleph", "ox"})
        self.assertEqual(back.inventory, {"lamp", "key"})

    def test_to_dict_turns_sets_into_sorted_lists(self):
        s = GameState()
        s.visited = {10, 1, 2}
        d = s.to_dict()
        self.assertEqual(d["visited"], [1, 2, 10])
        self.assertIsInstance(d["visited"], list)

    def test_to_dict_is_json_serialisable(self):
        s = GameState()
        s.visited = {1, 10}
        text = json.dumps(s.to_dict())
        self.assertIsInstance(text, str)
        self.assertGreater(len(text), 0)

    def test_from_dict_ignores_unknown_keys(self):
        data = {"location": "hub", "scene": "hall", "a_future_field": 123}
        s = GameState.from_dict(data)
        self.assertEqual(s.location, "hub")
        self.assertEqual(s.scene, "hall")
        self.assertFalse(hasattr(s, "a_future_field"))

    def test_from_dict_tolerates_missing_keys(self):
        s = GameState.from_dict({})
        self.assertEqual(s.location, "prologue")
        self.assertEqual(s.visited, {10})

    def test_json_round_trip(self):
        s = GameState()
        s.location = "path:29"
        s.scene = "peak"
        s.completed = {11}
        text = s.to_json()
        back = GameState.from_json(text)
        self.assertEqual(back.location, "path:29")
        self.assertEqual(back.scene, "peak")
        self.assertEqual(back.completed, {11})

    def test_from_dict_coerces_set_fields_to_ints(self):
        # A hand-edited save might store visited as strings; they must become int.
        data = {"visited": ["1", "2"], "completed": ["11"]}
        s = GameState.from_dict(data)
        self.assertEqual(s.visited, {1, 2})
        self.assertEqual(s.completed, {11})


class MutatorTest(unittest.TestCase):
    """The convenience methods the engine calls during play."""

    def test_mark_solved_and_has_solved(self):
        s = GameState()
        self.assertFalse(s.has_solved("path:11:gate"))
        s.mark_solved("path:11:gate")
        self.assertTrue(s.has_solved("path:11:gate"))

    def test_solved_is_a_set(self):
        s = GameState()
        s.mark_solved("a")
        s.mark_solved("a")  # idempotent
        self.assertEqual(s.solved, {"a"})

    def test_learn_reports_whether_the_word_is_new(self):
        s = GameState()
        self.assertTrue(s.learn("aleph"))
        self.assertFalse(s.learn("aleph"))  # already known
        self.assertTrue(s.knows_word("aleph"))

    def test_visit_adds_a_sphere_and_advances_the_placeholder(self):
        s = GameState()
        s.visit(1)
        self.assertIn(1, s.visited)
        self.assertEqual(s.sephira, 1)

    def test_complete_path_and_path_complete(self):
        s = GameState()
        self.assertFalse(s.path_complete(11))
        s.complete_path(11)
        self.assertTrue(s.path_complete(11))

    def test_describe_mentions_location_and_scene(self):
        s = GameState()
        s.location = "hub"
        s.scene = "hall"
        text = s.describe()
        self.assertIn("loc=hub", text)
        self.assertIn("scene=hall", text)

    def test_started_at_is_a_number(self):
        s = GameState()
        self.assertIsInstance(s.started_at, (int, float))


if __name__ == "__main__":
    unittest.main()
