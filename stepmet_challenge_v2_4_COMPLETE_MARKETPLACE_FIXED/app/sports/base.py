from abc import ABC, abstractmethod
from typing import List, Dict


class SportEngine(ABC):
    """Abstract base class for sport-specific scoring engines."""

    @abstractmethod
    def validate_match(self, players: List[str], points: List[int]) -> None:
        ...

    @abstractmethod
    def determine_winner(self, players: List[str], points: List[int]) -> str:
        ...

    @abstractmethod
    def total_points(self, players: List[str], points: List[int]) -> Dict[str, int]:
        ...
