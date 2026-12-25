"""Tests for :mod:`pathworks.correspondences` -- the authoritative data.

Everything the game says about letters, numbers, colours, names, and entities
is drawn from this module, so these tests pin the data down: the ten spheres and
twenty-two paths exist, the lookups behave, and the connection strings parse
into real spheres. If this module is wrong, every scene built on it is wrong.
"""

from __future__ import annotations

import unittest

from pathworks import correspondences as c


class SephiraLookupTest(unittest.TestCase):
    """The ten spheres, numbers 1-10."""

    def test_all_ten_sephiroth_exist(self):
        spheres = c.all_sephiroth()
        self.assertEqual(len(spheres), 10)
        self.assertEqual([s.number for s in spheres], list(range(1, 11)))

    def test_sephira_returns_the_right_sphere(self):
        self.assertEqual(c.sephira(1).name, "Kether")
        self.assertEqual(c.sephira(10).name, "Malkuth")
        self.assertEqual(c.sephira(6).name, "Tiphereth")

    def test_sephira_numbers_are_unique_and_ordered(self):
        numbers = [s.number for s in c.all_sephiroth()]
        self.assertEqual(numbers, sorted(numbers))
        self.assertEqual(len(numbers), len(set(numbers)))

    def test_every_sphere_has_a_name_and_hebrew_letter(self):
        for s in c.all_sephiroth():
            self.assertTrue(s.name, f"sphere {s.number} has no name")
            self.assertTrue(s.hebrew, f"sphere {s.number} has no hebrew")

    def test_out_of_range_sphere_raises_value_error(self):
        for bad in (0, 11, 33, -1):
            with self.assertRaises(ValueError):
                c.sephira(bad)


class PathLookupTest(unittest.TestCase):
    """The twenty-two paths, numbers 11-32."""

    def test_all_twenty_two_paths_exist(self):
        paths = c.all_paths()
        self.assertEqual(len(paths), 22)
        self.assertEqual([p.number for p in paths], list(range(11, 33)))

    def test_path_returns_the_right_path(self):
        self.assertEqual(c.path(11).name, "Ox")
        self.assertEqual(c.path(32).name, "Tau")
        self.assertEqual(c.path(29).name, "Back of Head")

    def test_path_numbers_are_unique_and_ordered(self):
        numbers = [p.number for p in c.all_paths()]
        self.assertEqual(numbers, sorted(numbers))
        self.assertEqual(len(numbers), len(set(numbers)))

    def test_every_path_has_a_name_and_connection(self):
        for p in c.all_paths():
            self.assertTrue(p.name, f"path {p.number} has no name")
            self.assertTrue(p.connections, f"path {p.number} has no connections")

    def test_out_of_range_path_raises_value_error(self):
        # The engine once crashed here by asking for path 1..10; the lookup
        # must reject anything outside 11-32.
        for bad in (1, 10, 33, 0):
            with self.assertRaises(ValueError):
                c.path(bad)


class ConnectionParsingTest(unittest.TestCase):
    """The connection strings must parse into two real spheres."""

    def test_every_connection_string_names_two_valid_spheres(self):
        for p in c.all_paths():
            x, y = c._connection_pair(p.connections)
            self.assertIn(x, range(1, 11), f"path {p.number}: bad sphere {x}")
            self.assertIn(y, range(1, 11), f"path {p.number}: bad sphere {y}")

    def test_paths_of_returns_paths_adjacent_to_a_sphere(self):
        # Path 11 joins Kether (1) and Chokmah (2), so it must appear in both.
        for sphere in (1, 2):
            self.assertIn(11, [p.number for p in c.paths_of(sphere)])

    def test_paths_of_is_symmetric_with_the_connection_pair(self):
        for p in c.all_paths():
            x, y = c._connection_pair(p.connections)
            for sphere in (x, y):
                self.assertIn(p, c.paths_of(sphere))


class ColourScaleTest(unittest.TestCase):
    """The five colour scales of Tables XV-XVIII, plus Jellinek."""

    def test_colour_scales_returns_all_five_scales(self):
        scales = c.colour_scales(11)
        self.assertEqual(
            set(scales.keys()),
            {"King", "Queen", "Emperor", "Empress", "Jellinek"},
        )

    def test_colour_scales_values_are_strings(self):
        for scale in c.colour_scales(1).values():
            self.assertIsInstance(scale, str)

    def test_every_sphere_carries_a_full_colour_set(self):
        for s in c.all_sephiroth():
            scales = c.colour_scales(s.number)
            # At least the King and Queen scales must be populated.
            self.assertTrue(scales["King"], f"sphere {s.number} has no King colour")
            self.assertTrue(scales["Queen"], f"sphere {s.number} has no Queen colour")


class WorldTest(unittest.TestCase):
    """The four worlds, keyed by their elemental numbers."""

    def test_all_four_worlds_exist(self):
        worlds = c.all_worlds()
        self.assertEqual(len(worlds), 4)
        self.assertEqual([w.number for w in worlds], [11, 23, 31, 32])

    def test_world_of_returns_the_right_world(self):
        self.assertEqual(c.world_of(11).name, "Yetzirah")
        self.assertEqual(c.world_of(32).name, "Assiah")

    def test_out_of_range_world_raises_value_error(self):
        for bad in (1, 10, 33):
            with self.assertRaises(ValueError):
                c.world_of(bad)


if __name__ == "__main__":
    unittest.main()
