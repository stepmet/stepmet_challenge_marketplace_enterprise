from __future__ import annotations

from typing import List, Dict, Optional


class ApertusClient:
    """Lightweight stub client.

    In dieser Version wird *kein* externer Dienst aufgerufen. Die Klasse
    existiert primär als Platzhalter und kann später durch eine echte
    HTTP-Integration (Apertus, Azure OpenAI, etc.) ersetzt werden.
    """

    def __init__(
        self,
        mode: Optional[str] = None,
        endpoint: Optional[str] = None,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
    ):
        self.mode = (mode or "stub").lower()
        self.endpoint = endpoint
        self.api_key = api_key
        self.model = model or "local-stub"

    def chat(self, messages: List[Dict[str, str]], max_tokens: int = 512, temperature: float = 0.3) -> str:
        # very small stub: just echo the last user message if available
        user_msgs = [m for m in messages if m.get("role") == "user"]
        if user_msgs:
            return f"[Stub-Erklärung basierend auf Benutzeranfrage]\n{user_msgs[-1].get('content', '')}"
        # fallback
        return "[Stub-Erklärung: keine Benutzeranfrage gefunden]"


def explain_score(client: ApertusClient, sport: str, players: list[str], points: list[int], winner: str) -> str:
    """Generate a simple German explanation for the match outcome.

    Dies ist aktuell rein regelbasiert und benötigt keinen LLM.
    """
    players_str = ", ".join(players)
    points_str = ", ".join(str(p) for p in points)
    loser = players[0] if winner == players[1] else players[1]

    user_text = (
        f"Sport: {sport}\n"
        f"Spieler/Teams: {players_str}\n"
        f"Punktwerte: {points_str}\n"
        f"Sieger: {winner}, Verlierer: {loser}\n"
        "Erkläre in 3–5 Sätzen knapp, warum dieses Ergebnis plausibel ist und "
        "formuliere je einen Trainingshinweis für Sieger und Verlierer."
    )
    return client.chat(
        [
            {
                "role": "system",
                "content": "Du bist ein sachlicher Sport-Analyst. "
                           "Erkläre Ergebnisse klar, knapp und motivierend in deutschem Hochdeutsch.",
            },
            {"role": "user", "content": user_text},
        ],
        max_tokens=300,
        temperature=0.2,
    )