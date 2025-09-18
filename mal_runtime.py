"""
Mishrin AI Language (MAL) Runtime v6.0
=======================================

This module implements the core runtime for the Mishrin AI Language (MAL).
It defines a minimal lexicon of symbolic tokens, a simple parser to turn
MAL sentences into structured data, and a plug‑in system that allows
anyone to extend the language with their own vocabulary and actions.

The runtime exposes three key functions:

* ``parse_mal`` – split a MAL sentence into individual tokens and map
  each token through the active lexicon. Unknown tokens pass through
  unchanged.
* ``interpret_to_json`` – convert a list of tokens into a JSON‑serializable
  command object. It handles both simple statements (subject–verb–object)
  and conditionals (``if`` … ``then`` …). For simple statements the
  positions correspond to subject, verb, object and optional tone.
* ``execute`` – dispatch the parsed command to an action function. The
  runtime includes a set of core actions (``send``, ``stop``, ``go``, ``hello``,
  ``think`` and ``write``), and any loaded plug‑ins can register their
  own verbs with their corresponding functions.

Plug‑ins live in the ``packs`` package. Each plug‑in module must define
two variables:

* ``LEXICON`` – a dictionary mapping symbols (e.g. emojis) to words.
* ``ACTIONS`` – a dictionary mapping verbs to callable functions. Action
  functions should return a dictionary describing the action performed.

To load a plug‑in, call ``load_pack_module('packname')``. This will
dynamically import ``packs.packname`` and merge its ``LEXICON`` and
``ACTIONS`` into the active runtime state.

Example:

    >>> from mal_runtime import parse_mal, interpret_to_json, execute, load_pack_module
    >>> load_pack_module('gaming')  # load custom gaming verbs and symbols
    >>> tokens = parse_mal('🙋 play 🎮')
    >>> cmd = interpret_to_json(tokens)
    >>> execute(cmd)
    {'action': 'play', 'object': 'game', 'status': 'Playing game'}

"""

import json
import datetime
import importlib

__all__ = [
    "parse_mal",
    "interpret_to_json",
    "execute",
    "load_pack_module",
    "ACTIVE_LEXICON",
    "ACTIVE_ACTIONS",
]

# ---------------------------------------------------------------------------
# Core Lexicon
#
# The core lexicon defines the minimal built‑in vocabulary for MAL. Each
# entry maps an emoji or ASCII symbol to a human‑readable token. These
# tokens are used by the parser and interpreter.
# ---------------------------------------------------------------------------
MAL_CORE = {
    "👋": "hello", "@hi": "hello",
    "👍": "yes", "+": "yes",
    "👎": "no", "-": "no",
    "✅": "true", "1": "true",
    "❌": "false", "0": "false",
    "🙋": "I", "I": "I",
    "👉": "you", "u": "you",
    "🤝": "we", "👥": "they",
    "📤": "send", ">>send": "send",
    "📥": "receive", ">>get": "receive",
    "📝": "write", ">>note": "write",
    "🧠": "think", ">>think": "think",
    "🏃": "go", ">>go": "go",
    "⏹": "stop", "!!": "stop",
    "⚡": "do_now", "!": "do_now",
    "🙏": "thanks",
    "😊": "polite", "😠": "refusal", "🤔": "unsure",
    "❓": "if", "?": "if",
    "➡️": "then", "->": "then",
    "🌧️": "rain", "☂️": "umbrella",
    "📄": "file", "📱": "phone", "📚": "book",
}

# The active lexicon and actions start with the core entries. When plug‑ins
# are loaded, they will extend these dictionaries. By separating the
# definitions here, the runtime can be reset if needed.
ACTIVE_LEXICON = dict(MAL_CORE)
ACTIVE_ACTIONS = {}

# ---------------------------------------------------------------------------
# Parser
#
# ``parse_mal`` takes a raw MAL sentence (whitespace separated) and returns
# a list of tokens, mapping each token through the active lexicon. Unknown
# tokens are passed through as they are, allowing plug‑ins to handle them.
def parse_mal(sentence: str) -> list[str]:
    """Split a MAL sentence into tokens and map via the active lexicon.

    Parameters
    ----------
    sentence : str
        The raw MAL sentence, with tokens separated by whitespace.

    Returns
    -------
    list[str]
        A list of tokens where each token has been mapped to its
        lexical meaning if known, or left unchanged.
    """
    tokens = sentence.strip().split()
    return [ACTIVE_LEXICON.get(t, t) for t in tokens]


def interpret_to_json(tokens: list[str]) -> dict:
    """Interpret a sequence of MAL tokens into a JSON command structure.

    The interpreter recognizes two forms:

    * A conditional expression: ``[condition] if then [consequence]``. Here
      the token preceding ``if`` is treated as the condition and the token
      following ``then`` is the consequence. The resulting object has
      ``type='conditional'`` with ``'if'`` and ``'then'`` keys.

    * A simple statement: ``[subject] [verb] [object] [tone?]``. The first
      token is the subject, the second the verb, the third the object (if
      present) and the optional fourth token the tone. Missing elements
      become ``None`` in the resulting object.

    Parameters
    ----------
    tokens : list[str]
        The tokenized MAL sentence.

    Returns
    -------
    dict
        A dictionary representing either a conditional or a simple
        statement. The structure is JSON‑serializable.
    """
    # Handle conditionals: look for 'if' and 'then' keywords in the token list.
    if "if" in tokens and "then" in tokens:
        cond_index = tokens.index("if")
        then_index = tokens.index("then")
        condition = tokens[cond_index - 1] if cond_index > 0 else None
        consequence = tokens[then_index + 1] if (then_index + 1) < len(tokens) else None
        return {
            "type": "conditional",
            "if": condition,
            "then": consequence,
        }

    # Otherwise, parse as a simple statement using SVO order.
    command = {
        "type": "statement",
        "subject": None,
        "verb": None,
        "object": None,
        "tone": None,
    }
    if len(tokens) >= 1:
        command["subject"] = tokens[0]
    if len(tokens) >= 2:
        command["verb"] = tokens[1]
    if len(tokens) >= 3:
        command["object"] = tokens[2]
    if len(tokens) >= 4:
        command["tone"] = tokens[3]
    return command


# ---------------------------------------------------------------------------
# Core Runtime Actions
#
# These functions implement the default behaviour of the core verbs. Each
# returns a dictionary describing the action performed. Additional actions
# can be registered by plug‑ins.
def action_send(obj: str, tone: str | None = None) -> dict:
    return {
        "action": "send",
        "object": obj,
        "status": f"Sent {obj}",
        "tone": tone,
    }


def action_stop(tone: str | None = None) -> dict:
    return {
        "action": "stop",
        "status": "System halted",
        "tone": tone,
    }


def action_go(tone: str | None = None) -> dict:
    return {
        "action": "go",
        "status": "Moving forward",
        "tone": tone,
    }


def action_hello(subj: str) -> dict:
    return {
        "action": "hello",
        "from": subj,
        "status": f"Greeting from {subj}",
    }


def action_think(obj: str | None = None) -> dict:
    return {
        "action": "think",
        "object": obj,
        "status": "Processing thought",
    }


def action_write(obj: str | None = None) -> dict:
    timestamp = datetime.datetime.now().isoformat()
    return {
        "action": "write",
        "object": obj,
        "status": f"Written '{obj}' at {timestamp}",
    }


# Register the default actions into the active actions map. This is done
# once at import time so that they are always available. Plug‑ins can
# extend this dictionary with their own verbs and handlers.
CORE_ACTIONS = {
    "send": action_send,
    "stop": action_stop,
    "go": action_go,
    "hello": action_hello,
    "think": action_think,
    "write": action_write,
}
ACTIVE_ACTIONS.update(CORE_ACTIONS)


# ---------------------------------------------------------------------------
# Plug‑in Loader
#
# ``load_pack_module`` dynamically imports a plug‑in from the ``packs``
# package and merges its ``LEXICON`` and ``ACTIONS`` into the active
# dictionaries. If the pack cannot be found, it returns an error.
def load_pack_module(pack_name: str) -> dict:
    """Dynamically load a MAL plug‑in and merge its definitions.

    Parameters
    ----------
    pack_name : str
        The name of the plug‑in to load. This corresponds to the module
        ``packs.<pack_name>``.

    Returns
    -------
    dict
        A status message indicating whether the pack was successfully
        loaded or an error occurred.
    """
    try:
        module = importlib.import_module(f"mal_ecosystem.packs.{pack_name}")
        if hasattr(module, "LEXICON"):
            ACTIVE_LEXICON.update(module.LEXICON)
        if hasattr(module, "ACTIONS"):
            ACTIVE_ACTIONS.update(module.ACTIONS)
        return {"status": f"Pack '{pack_name}' loaded"}
    except ModuleNotFoundError:
        return {"error": f"Pack '{pack_name}' not found"}


# ---------------------------------------------------------------------------
# Dispatcher
#
# The dispatcher reads the parsed command and chooses the appropriate
# action based on the verb. Conditionals are returned without execution,
# allowing higher‑level systems to handle them accordingly.
def execute(command: dict) -> dict:
    """Execute a parsed MAL command by dispatching to the appropriate handler.

    Parameters
    ----------
    command : dict
        The JSON command structure produced by ``interpret_to_json``.

    Returns
    -------
    dict
        A dictionary describing the result of executing the command. If
        the verb is unrecognized, an error dictionary is returned.
    """
    # Handle conditionals at runtime – do not execute them here.
    if command.get("type") == "conditional":
        return {
            "execution": "conditional",
            "if": command.get("if"),
            "then": command.get("then"),
        }

    verb = command.get("verb")
    subject = command.get("subject")
    obj = command.get("object")
    tone = command.get("tone")

    # Look up the action in the active actions dictionary.
    handler = ACTIVE_ACTIONS.get(verb)
    if handler is None:
        return {
            "error": f"Unrecognized verb: {verb}",
            "raw": command,
        }

    # If there is an object, call the handler with the object; otherwise use
    # the subject as the parameter. Many actions only need one argument.
    argument = obj if obj is not None else subject
    return handler(argument)


# ---------------------------------------------------------------------------
# Command‑line Demonstration
#
# When this module is run directly, demonstrate how to use the runtime by
# loading example packs and executing a few sample MAL sentences. This is
# useful for quick testing and exploration.
if __name__ == "__main__":
    print("Mishrin AI Language (MAL) Runtime v6.0\n")
    # Attempt to load some example packs if they exist
    for pack in ["gaming", "finance", "education", "health", "politics", "science"]:
        status = load_pack_module(pack)
        print(status)
    print()
    examples = [
        "👉 📤 📄 😊",       # You send file politely
        "🌧️ ❓ ➡️ ☂️",      # If rain then umbrella
        "🙋 📝 idea",        # I write idea
        "🤕 📥 💊",          # Sick receive medicine (health pack)
        "👥 🗳️ ⚖️",         # People vote law (politics pack)
        "🚀 launch 🌌",       # Rocket launch universe (science pack)
    ]
    for ex in examples:
        tokens = parse_mal(ex)
        cmd = interpret_to_json(tokens)
        result = execute(cmd)
        print(f"MAL: {ex}")
        print("Tokens:", tokens)
        print("Command:", json.dumps(cmd, indent=2))
        print("Execution:", json.dumps(result, indent=2))
        print()