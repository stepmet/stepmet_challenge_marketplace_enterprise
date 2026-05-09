from collections import defaultdict
from typing import List, Dict

from .base import SportEngine


class GenericEngine(SportEngine):
    """
    Very simple 1-vs-1 engine: compares total points and declares the player
    with more points as winner.
    """

    def validate_match(self, players: List[str], points: List[int]) -> None:
        if len(players) != 2:
            raise ValueError("GenericEngine unterstützt aktuell genau zwei Spieler/Teams.")
        if len(points) != 2:
            raise ValueError("GenericEngine erwartet genau zwei Punktwerte (einen pro Spieler/Team).")

    def determine_winner(self, players: List[str], points: List[int]) -> str:
        self.validate_match(players, points)
        return players[0] if points[0] >= points[1] else players[1]

    def total_points(self, players: List[str], points: List[int]) -> Dict[str, int]:
        self.validate_match(players, points)
        return {
            players[0]: int(points[0]),
            players[1]: int(points[1]),
        }
