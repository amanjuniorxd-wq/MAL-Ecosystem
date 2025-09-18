"""
MAL Finance Pack
----------------

This plug‑in introduces vocabulary and actions for financial concepts.
Symbols represent money, stocks, banks and related notions, and actions
allow investing, saving and spending.
"""

LEXICON = {
    "💰": "money",
    "📈": "stocks",
    "📉": "loss",
    "🏦": "bank",
    "💳": "card",
}


def action_invest(obj: str | None = None) -> dict:
    return {
        "action": "invest",
        "object": obj,
        "status": f"Invested in {obj}",
    }


def action_save(obj: str | None = None) -> dict:
    return {
        "action": "save",
        "object": obj,
        "status": f"Saved {obj}",
    }


def action_spend(obj: str | None = None) -> dict:
    return {
        "action": "spend",
        "object": obj,
        "status": f"Spent {obj}",
    }


ACTIONS = {
    "invest": action_invest,
    "save": action_save,
    "spend": action_spend,
}
