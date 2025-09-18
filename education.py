"""
MAL Education Pack
------------------

This plug‑in adds vocabulary and actions for educational contexts. It
introduces symbols for books, learning, teaching and studying, as well
as roles like teacher and student.
"""

LEXICON = {
    "📚": "book",
    "✏️": "learn",
    "👩‍🏫": "teacher",
    "🧑‍🎓": "student",
    "📝": "exam",
}


def action_learn(obj: str | None = None) -> dict:
    return {
        "action": "learn",
        "object": obj,
        "status": f"Learning {obj}",
    }


def action_teach(obj: str | None = None) -> dict:
    return {
        "action": "teach",
        "object": obj,
        "status": f"Teaching {obj}",
    }


def action_study(obj: str | None = None) -> dict:
    return {
        "action": "study",
        "object": obj,
        "status": f"Studying {obj}",
    }


ACTIONS = {
    "learn": action_learn,
    "teach": action_teach,
    "study": action_study,
}
