"""
MAL Politics Pack
-----------------

This plug‑in adds vocabulary and actions for political discourse. Symbols
cover voting, law, state, rights and people. Actions include voting,
passing laws and protesting.
"""

LEXICON = {
    "🗳️": "vote",
    "⚖️": "law",
    "🏛️": "state",
    "🗣️": "rights",
    "👥": "people",
}


def action_vote(obj: str | None = None) -> dict:
    return {
        "action": "vote",
        "object": obj,
        "status": f"Voting for {obj}",
    }


def action_pass_law(obj: str | None = None) -> dict:
    return {
        "action": "pass_law",
        "object": obj,
        "status": f"Law passed: {obj}",
    }


def action_protest(obj: str | None = None) -> dict:
    return {
        "action": "protest",
        "object": obj,
        "status": f"Protesting {obj}",
    }


ACTIONS = {
    "vote": action_vote,
    "pass_law": action_pass_law,
    "protest": action_protest,
}
