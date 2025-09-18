"""
MAL Health Pack
---------------

This plug‑in introduces vocabulary and actions related to health. Symbols
represent sickness, medicine, doctors, hospitals and heart. Actions
include healing, diagnosing and treating.
"""

LEXICON = {
    "🤕": "sick",
    "💊": "medicine",
    "👨‍⚕️": "doctor",
    "🏥": "hospital",
    "❤️": "heart",
}


def action_heal(obj: str | None = None) -> dict:
    return {
        "action": "heal",
        "object": obj,
        "status": f"Healing {obj}",
    }


def action_diagnose(obj: str | None = None) -> dict:
    return {
        "action": "diagnose",
        "object": obj,
        "status": f"Diagnosing {obj}",
    }


def action_treat(obj: str | None = None) -> dict:
    return {
        "action": "treat",
        "object": obj,
        "status": f"Treating {obj}",
    }


ACTIONS = {
    "heal": action_heal,
    "diagnose": action_diagnose,
    "treat": action_treat,
}
