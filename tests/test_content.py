"""Tests for :mod:`pathworks.content` -- the model, the builders, the registry.

The content package is the narrative core: the prologue, the hub, and the
twenty-two numbered paths. These tests check that every journey is well-formed
(a reachable entry scene, non-empty prose, valid choice targets) and that the
registry resolves a location string to the right journey.
"""

from __future__ import annotations

import unittest

from pathworks.content import registry
from pathworks.content import base


class BuilderTest(unittest.TestCase):
    """The small builder API the path modules are written against."""

    def test_scene_defaults_title_to_its_id(self):
        s = base.scene("approach")
        self.assertEqual(s.scene_id, "approach")
        self.assertEqual(s.title, "approach")

    def test_scene_paragraphs_from_a_string(self):
        s = base.scene("x", text="one\n\ntwo\n\nthree")
        self.assertEqual(s.paragraphs(), ["one", "two", "three"])

    def test_scene_paragraphs_from_a_list(self):
        s = base.scene("x", text=["one", "two"])
        self.assertEqual(s.paragraphs(), ["one", "two"])

    def test_scene_paragraphs_drops_blank_entries(self):
        s = base.scene("x", text=["one", "  ", "", "two"])
        self.assertEqual(s.paragraphs(), ["one", "two"])

    def test_choose_builds_a_choice(self):
        ch = base.choose("Go north", "hall")
        self.assertEqual(ch.label, "Go north")
        self.assertEqual(ch.target, "hall")
        self.assertFalse(ch.hide_if_taken)

    def test_challenge_builds_a_challenge(self):
        ch = base.challenge("What is it?", ["ox"], "peak", on_failure="approach")
        self.assertEqual(ch.prompt, "What is it?")
        self.assertEqual(ch.accepts, ["ox"])
        self.assertEqual(ch.on_success, "peak")
        self.assertEqual(ch.on_failure, "approach")


class SceneGraphTest(unittest.TestCase):
    """A Journey is a directed graph of scenes with a single entry."""

    def test_journey_scene_returns_a_named_scene(self):
        j = base.Journey(number=0, title="T", scenes={"a": base.scene("a")},
                         entry="a")
        self.assertEqual(j.scene("a").scene_id, "a")

    def test_journey_scene_raises_on_an_unknown_id(self):
        j = base.Journey(number=0, title="T", scenes={}, entry="")
        with self.assertRaises(KeyError):
            j.scene("nope")

    def test_all_ids_lists_every_scene(self):
        j = base.Journey(
            number=0, title="T",
            scenes={"a": base.scene("a"), "b": base.scene("b")},
            entry="a",
        )
        self.assertEqual(sorted(j.all_ids()), ["a", "b"])


class RegistryTest(unittest.TestCase):
    """The registry is the single source of truth for what exists."""

    def test_registry_holds_twenty_two_paths(self):
        reg = registry.get_registry()
        self.assertEqual(len(reg), 22)
        self.assertEqual(sorted(reg.keys()), list(range(11, 33)))

    def test_all_numbers_is_ascending_and_complete(self):
        self.assertEqual(registry.all_numbers(), list(range(11, 33)))

    def test_journey_for_returns_a_journey(self):
        j = registry.journey_for(11)
        self.assertEqual(j.number, 11)
        self.assertTrue(j.title)

    def test_journey_for_raises_on_an_unknown_number(self):
        with self.assertRaises(KeyError):
            registry.journey_for(99)

    def test_prologue_is_a_journey_with_a_desk_entry(self):
        p = registry.prologue()
        self.assertEqual(p.entry, "desk")
        self.assertIn("desk", p.scenes)

    def test_hub_is_a_journey_with_a_hall_entry(self):
        h = registry.hub()
        self.assertEqual(h.entry, "hall")
        self.assertIn("hall", h.scenes)

    def test_resolve_handles_the_three_location_kinds(self):
        self.assertIs(registry.resolve("prologue"), registry.prologue())
        self.assertIs(registry.resolve("hub"), registry.hub())
        self.assertEqual(registry.resolve("path:11").number, 11)

    def test_resolve_raises_on_a_malformed_path(self):
        with self.assertRaises(KeyError):
            registry.resolve("path:not-a-number")

    def test_resolve_raises_on_an_unknown_location(self):
        with self.assertRaises(KeyError):
            registry.resolve("there-and-back-again")


class JourneyWellFormedTest(unittest.TestCase):
    """Every path the registry hands back must be a playable, coherent graph."""

    def setUp(self):
        self.reg = registry.get_registry()

    def test_every_path_has_a_nonempty_scene_graph(self):
        for number, j in self.reg.items():
            self.assertTrue(j.scenes, f"path {number} has no scenes")

    def test_every_path_entry_scene_exists(self):
        for number, j in self.reg.items():
            self.assertIn(
                j.entry, j.scenes,
                f"path {number} entry scene {j.entry!r} is missing",
            )

    def test_every_choice_target_resolves_inside_its_journey(self):
        # A choice may target another scene in the same journey, or the special
        # tokens "hub" and "" (stay). Anything else must still be a real scene.
        for number, j in self.reg.items():
            for scene in j.scenes.values():
                for choice in scene.choices:
                    self.assertIn(
                        choice.target, {"", "hub"} | set(j.scenes),
                        f"path {number}: choice {choice.label!r} targets "
                        f"unknown scene {choice.target!r}",
                    )

    def test_every_choice_target_is_a_known_scene_or_token(self):
        for number, j in self.reg.items():
            for scene in j.scenes.values():
                for choice in scene.choices:
                    if choice.target == "":
                        continue  # "stay here" is always valid
                    if choice.target == "hub":
                        continue  # return to the Tree
                    self.assertIn(
                        choice.target, j.scenes,
                        f"path {number}: dangling target {choice.target!r}",
                    )

    def test_every_challenge_has_a_prompt_and_an_success_target(self):
        for number, j in self.reg.items():
            for scene in j.scenes.values():
                ch = scene.challenge
                if ch is None:
                    continue
                self.assertTrue(ch.prompt, f"path {number} has a promptless challenge")
                # The success target must be a real scene (or the hub).
                self.assertIn(
                    ch.on_success, {"hub"} | set(j.scenes),
                    f"path {number}: challenge success target {ch.on_success!r} unknown",
                )

    def test_no_path_is_empty_of_choices_except_the_final_handoff(self):
        # Only the prologue's "start" scene is allowed to be a dead end.
        for number, j in self.reg.items():
            for scene in j.scenes.values():
                if scene.challenge is None:
                    self.assertTrue(
                        scene.choices or scene.scene_id == "start",
                        f"path {number} scene {scene.scene_id!r} has no out",
                    )


if __name__ == "__main__":
    unittest.main()
