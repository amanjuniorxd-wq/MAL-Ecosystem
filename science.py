"""
MAL Science Pack
----------------

This plug‑in provides vocabulary and actions for scientific discourse.
Symbols cover atoms, energy, the universe, planets and rockets. Actions
include discovering, researching and launching.
"""

LEXICON = {
    "🔬": "science",
    "⚛️": "atom",
    "💡": "energy",
    "🌌": "universe",
    "🪐": "planet",
    "🚀": "rocket",
}


def action_discover(obj: str | None = None) -> dict:
    return {
        "action": "discover",
        "object": obj,
        "status": f"Discovered {obj}",
    }


def action_research(obj: str | None = None) -> dict:
    return {
        "action": "research",
        "object": obj,
        "status": f"Researching {obj}",
    }


def action_launch(obj: str | None = None) -> dict:
    return {
        "action": "launch",
        "object": obj,
        "status": f"Launched {obj}",
    }


ACTIONS = {
    "discover": action_discover,
    "research": action_research,
    "launch": action_launch,
}
