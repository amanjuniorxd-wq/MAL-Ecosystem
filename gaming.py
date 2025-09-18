"""
MAL Gaming Pack
---------------

This plug‑in extends the Mishrin AI Language (MAL) with a vocabulary
and actions related to gaming. It introduces symbols for game concepts
such as playing, fighting, winning and losing, and defines actions to
execute these verbs.
"""

# Lexicon: map game‑related symbols to plain tokens
LEXICON = {
    "🎮": "game",
    "⚔️": "battle",
    "🏆": "victory",
    "💀": "defeat",
    "👾": "enemy",
}


def action_play(obj: str | None = None) -> dict:
    return {
        "action": "play",
        "object": obj,
        "status": f"Playing {obj}",
    }


def action_fight(obj: str | None = None) -> dict:
    return {
        "action": "fight",
        "object": obj,
        "status": f"Fighting {obj}",
    }


def action_win(obj: str | None = None) -> dict:
    return {
        "action": "win",
        "object": obj,
        "status": f"Victory over {obj}",
    }


def action_lose(obj: str | None = None) -> dict:
    return {
        "action": "lose",
        "object": obj,
        "status": f"Defeated by {obj}",
    }


# Actions map verbs to the handler functions defined above
ACTIONS = {
    "play": action_play,
    "fight": action_fight,
    "win": action_win,
    "lose": action_lose,
}
