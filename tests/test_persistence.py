"""Tests for :mod:`pathworks.engine.persistence` -- save / load / list / delete.

Every test runs against a temporary save directory (via :func:`helpers.isolated_saves`),
so the project's real ``saves/`` folder is never read or written. These tests
check the round-trip, the slot-name sanitisation, and the graceful handling of
missing or corrupt files.
"""

from __future__ import annotations

import json
import os
import unittest

from tests.helpers import isolated_saves
from pathworks.engine import persistence
from pathworks.engine.state import GameState


class SaveLoadRoundTripTest(unittest.TestCase):
    def setUp(self):
        self._ctx = isolated_saves()
        self.dir = self._ctx.__enter__()
        self.addCleanup(self._ctx.__exit__, None, None, None)

    def test_a_saved_state_can_be_loaded(self):
        s = GameState()
        s.location = "path:11"
        s.scene = "approach"
        s.visited = {1, 2, 10}
        s.completed = {11}
        persistence.save_game(s, "test")
        back = persistence.load_game("test")
        self.assertIsNotNone(back)
        self.assertEqual(back.location, "path:11")
        self.assertEqual(back.scene, "approach")
        self.assertEqual(back.visited, {1, 2, 10})
        self.assertEqual(back.completed, {11})

    def test_load_returns_none_for_an_unknown_slot(self):
        self.assertIsNone(persistence.load_game("no-such-slot"))

    def test_save_writes_valid_json(self):
        s = GameState()
        persistence.save_game(s, "test")
        path = os.path.join(self.dir, "test.json")
        self.assertTrue(os.path.exists(path))
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(data["location"], "prologue")

    def test_save_includes_metadata(self):
        s = GameState()
        persistence.save_game(s, "test")
        path = os.path.join(self.dir, "test.json")
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertIn("_meta", data)
        self.assertEqual(data["_meta"]["slot"], "test")
        self.assertIn("saved_at", data["_meta"])

    def test_load_strips_metadata(self):
        s = GameState()
        persistence.save_game(s, "test")
        back = persistence.load_game("test")
        self.assertFalse(hasattr(back, "_meta"))


class SlotSanitisationTest(unittest.TestCase):
    def setUp(self):
        self._ctx = isolated_saves()
        self.dir = self._ctx.__enter__()
        self.addCleanup(self._ctx.__exit__, None, None, None)

    def test_a_slot_name_cannot_escape_the_save_directory(self):
        # A malicious slot name must not be able to write outside the saves dir.
        s = GameState()
        persistence.save_game(s, "../../etc/passwd")
        # The file must have been written inside the save directory, under a
        # sanitised name.
        self.assertTrue(os.path.exists(self.dir))
        names = os.listdir(self.dir)
        self.assertTrue(any(n.endswith(".json") for n in names))

    def test_slot_names_with_spaces_become_filenames(self):
        s = GameState()
        persistence.save_game(s, "my save")
        # The space is preserved in the filename (it is a legal character).
        self.assertTrue(os.path.exists(os.path.join(self.dir, "my save.json")))


class ListAndDeleteTest(unittest.TestCase):
    def setUp(self):
        self._ctx = isolated_saves()
        self.dir = self._ctx.__enter__()
        self.addCleanup(self._ctx.__exit__, None, None, None)

    def test_list_saves_returns_an_empty_list_by_default(self):
        self.assertEqual(persistence.list_saves(), [])

    def test_list_saves_reports_every_slot(self):
        persistence.save_game(GameState(), "alpha")
        persistence.save_game(GameState(), "beta")
        names = {d["slot"] for d in persistence.list_saves()}
        self.assertEqual(names, {"alpha", "beta"})

    def test_list_saves_excludes_the_temp_file(self):
        persistence.save_game(GameState(), "alpha")
        # A leftover .tmp must not be reported as a save.
        with open(os.path.join(self.dir, "alpha.json.tmp"), "w") as fh:
            fh.write("{}")
        names = {d["slot"] for d in persistence.list_saves()}
        self.assertEqual(names, {"alpha"})

    def test_delete_save_removes_a_file(self):
        persistence.save_game(GameState(), "alpha")
        self.assertTrue(persistence.delete_save("alpha"))
        self.assertFalse(persistence.save_exists("alpha"))

    def test_delete_save_returns_false_for_a_missing_file(self):
        self.assertFalse(persistence.delete_save("ghost"))

    def test_list_saves_lists_every_entry_with_a_json_suffix(self):
        # list_saves scans the directory and reports every name ending in
        # ".json" -- it does not distinguish files from directories, so a
        # stray "beta.json" directory shows up as a slot named "beta".
        persistence.save_game(GameState(), "alpha")
        os.makedirs(os.path.join(self.dir, "beta.json"), exist_ok=True)
        names = {d["slot"] for d in persistence.list_saves()}
        self.assertEqual(names, {"alpha", "beta"})


class EdgeCaseTest(unittest.TestCase):
    def setUp(self):
        self._ctx = isolated_saves()
        self.dir = self._ctx.__enter__()
        self.addCleanup(self._ctx.__exit__, None, None, None)

    def test_load_returns_none_for_a_corrupt_file(self):
        path = os.path.join(self.dir, "corrupt.json")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("{not valid json")
        self.assertIsNone(persistence.load_game("corrupt"))

    def test_save_is_atomic_no_half_written_file_is_left(self):
        s = GameState()
        persistence.save_game(s, "alpha")
        # After a successful save there must be no .tmp left behind.
        leftovers = [n for n in os.listdir(self.dir) if n.endswith(".tmp")]
        self.assertEqual(leftovers, [])

    def test_latest_save_returns_the_most_recent(self):
        persistence.save_game(GameState(), "old")
        import time
        time.sleep(0.01)
        persistence.save_game(GameState(), "new")
        latest = persistence.latest_save()
        self.assertIsNotNone(latest)
        self.assertEqual(latest["slot"], "new")

    def test_latest_save_returns_none_when_empty(self):
        self.assertIsNone(persistence.latest_save())

    def test_two_saves_do_not_clobber_each_other(self):
        a = GameState()
        a.location = "path:11"
        b = GameState()
        b.location = "hub"
        persistence.save_game(a, "alpha")
        persistence.save_game(b, "beta")
        self.assertEqual(persistence.load_game("alpha").location, "path:11")
        self.assertEqual(persistence.load_game("beta").location, "hub")


if __name__ == "__main__":
    unittest.main()
