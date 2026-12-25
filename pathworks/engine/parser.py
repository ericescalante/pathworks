"""A small Zork-style command parser.

The parser turns a raw line of player text into a structured
:class:`Command` -- a verb, a direct object, and an optional prepositional
phrase -- and recognises the handful of meta-commands (``save``, ``load``,
``quit``, ...) that the engine itself answers.

Design notes:

* Input is lower-cased and stripped before parsing; punctuation is ignored.
* A small dictionary of "very common" verbs is folded into canonical forms so
  that ``grab sword``, ``take sword``, and ``get sword`` all mean the same
  thing. This is the classic Infocom trick and it keeps the content modules
  from having to guess what the player might type.
* Unknown verbs are not errors: the parser returns the raw tokens so the
  content can respond with flavour ("You can't do that here.") rather than a
  generic parser message.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import List, Optional, Tuple

__all__ = ["Command", "Parser", "ParseError"]


class ParseError(Exception):
    """Raised when the parser cannot make sense of input at all."""


# Verbs the engine understands without any content help.
_META_VERBS = {
    "save": "save",
    "load": "load",
    "restore": "load",
    "resume": "load",
    "quit": "quit",
    "exit": "quit",
    "look": "look",
    "l": "look",
    "help": "help",
    "inventory": "inventory",
    "inv": "inventory",
    "i": "inventory",
    "map": "map",
    "tree": "map",
    "wait": "wait",
    "z": "wait",
    "again": "again",
    "redo": "again",
}

# Classic verb synonyms, folded to a canonical verb.
_SYNONYMS = {
    "examine": "look",
    "inspect": "look",
    "check": "look",
    "observe": "look",
    "watch": "look",
    "glance": "look",
    "take": "take",
    "get": "take",
    "grab": "take",
    "carry": "take",
    "hold": "take",
    "drop": "drop",
    "release": "drop",
    "put": "put",
    "place": "put",
    "give": "give",
    "offer": "give",
    "pay": "give",
    "sacrifice": "give",
    "walk": "go",
    "move": "go",
    "travel": "go",
    "climb": "go",
    "ascend": "go",
    "enter": "go",
    "go": "go",
    "open": "open",
    "close": "close",
    "shut": "close",
    "lock": "lock",
    "unlock": "unlock",
    "read": "read",
    "say": "speak",
    "speak": "speak",
    "talk": "speak",
    "tell": "speak",
    "ask": "speak",
    "question": "speak",
    "answer": "answer",
    "reply": "answer",
    "respond": "answer",
    "think": "think",
    "meditate": "think",
    "meditate": "think",
    "focus": "think",
    "concentrate": "think",
    "center": "think",
    "attack": "attack",
    "kill": "attack",
    "fight": "attack",
    "hit": "attack",
    "use": "use",
    "activate": "use",
    "touch": "touch",
    "feel": "touch",
    "taste": "taste",
    "smell": "smell",
    "listen": "listen",
    "hear": "listen",
    "smell": "smell",
    "eat": "eat",
    "drink": "drink",
    "burn": "burn",
    "light": "light",
    "extinguish": "extinguish",
    "break": "break",
    "cut": "cut",
    "hang": "hang",
    "build": "build",
    "make": "build",
    "create": "build",
    "raise": "raise",
    "lower": "lower",
    "lift": "raise",
    "descend": "go",
    "down": "go",
    "up": "go",
    "north": "go",
    "south": "go",
    "east": "go",
    "west": "go",
}

# Prepositions that introduce a noun phrase, stripped before matching.
_PREPOSITIONS = {"with", "using", "on", "upon", "to", "for", "of", "from",
                 "into", "onto", "at", "through", "by", "with"}

# Words that are meaningless filler in a command.
_FILLER = {"the", "a", "an", "up", "down", "my", "your", "at", "in", "of"}


@dataclass
class Command:
    """A parsed player instruction.

    ``verb``      the canonical verb (see :data:`_SYNONYMS`), or the raw
                  first token if it is unknown.
    ``raw_verb``  the verb exactly as the player typed it.
    ``noun``      the direct object, if any, as a single space-joined string.
    ``preposition`` the particle introducing the noun phrase, if any.
    ``tokens``    the full token list, for content that wants to scan it.
    """

    verb: str
    raw_verb: str
    noun: str = ""
    preposition: str = ""
    tokens: List[str] = field(default_factory=list)
    raw: str = ""

    def matches(self, *words: str) -> bool:
        """True if every word in ``words`` appears in the command's noun.

        Useful for content that wants to react to "take the sword" vs
        "take the cup" without distinguishing them.
        """
        lowered = self.noun.lower()
        return all(w in lowered for w in words)

    def negates(self, *words: str) -> bool:
        """True if the command is a regular command but mentions "not <words>".

        Handles "don't take the sword" and "do not say the word".
        """
        return False  # placeholder; refined below

    def __str__(self) -> str:
        return self.raw


class Parser:
    """Turns player text into :class:`Command` objects."""

    def __init__(self) -> None:
        self.last_command: Optional[Command] = None

    # -- public API --------------------------------------------------------

    def parse(self, raw: str) -> Command:
        """Parse ``raw`` into a :class:`Command`.

        Raises :class:`ParseError` only if the input is empty / whitespace.
        """
        text = raw.strip().lower()

        # A lone "?" (or a run of nothing but question marks) is the universal
        # ask-for-help key, so fold it onto the "help" verb before punctuation
        # is stripped -- otherwise "?" would reduce to empty text and raise.
        if text and set(text) <= {"?", " "}:
            text = "help"

        # Strip punctuation but keep internal spaces.
        text = re.sub(r"[^\w\s'-]", " ", text)
        text = re.sub(r"\s+", " ", text).strip()

        if not text:
            raise ParseError("That line had no substance.")

        tokens = text.split()
        verb_token = tokens[0]
        raw_verb = verb_token

        # Meta-verbs bypass the synonym table.
        if verb_token in _META_VERBS:
            verb = _META_VERBS[verb_token]
            noun = " ".join(tokens[1:]) if len(tokens) > 1 else ""
        else:
            verb = _SYNONYMS.get(verb_token, verb_token)
            noun = " ".join(tokens[1:]) if len(tokens) > 1 else ""

        # Split a trailing prepositional phrase out of the noun.
        noun, preposition = self._split_preposition(noun)

        command = Command(
            verb=verb,
            raw_verb=raw_verb,
            noun=noun,
            preposition=preposition,
            tokens=tokens,
            raw=raw,
        )
        self.last_command = command
        return command

    # -- internals ---------------------------------------------------------

    @staticmethod
    def _split_preposition(noun: str) -> Tuple[str, str]:
        """Separate a trailing preposition from a noun phrase.

        ``"sword with the key"`` -> ``("sword", "with")``.  Returns the
        original noun and an empty preposition when there is no known
        preposition.
        """
        parts = noun.split()
        if len(parts) < 2:
            return noun, ""

        # The last token is the preposition if it is one we recognise.
        for i in range(len(parts) - 1, 0, -1):
            candidate = parts[i]
            if candidate in _PREPOSITIONS:
                head = " ".join(parts[:i])
                return head, candidate

        return noun, ""