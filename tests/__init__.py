"""The Pathworks test suite.

The suite is organised to mirror the package it exercises, module for module:

* :mod:`tests.test_correspondences` -- the authoritative symbolic data;
* :mod:`tests.test_content`        -- the content model and the registry;
* :mod:`tests.test_state`          -- the saveable game state;
* :mod:`tests.test_parser`        -- the Zork-style command parser;
* :mod:`tests.test_persistence`  -- save / load / list / delete;
* :mod:`tests.test_commands`     -- the in-fiction meta-verbs;
* :mod:`tests.test_engine`       -- the game loop, end to end.

The helpers in :mod:`tests.helpers` keep every test hermetic: input is scripted,
output is captured, and the save directory is redirected to a temporary folder
so no test ever reads or writes the project's real ``saves/`` directory.
"""
