from __future__ import annotations

from dataclasses import dataclass, asdict
from threading import Lock
from typing import Dict, List, Tuple, Any, Optional

from app.domain.models import Match


@dataclass
class LeaderboardEntry:
    player: str
    wins: int = 0
    losses: int = 0
    matches: int = 0


_LOCK = Lock()
_LEADERBOARD: Dict[str, LeaderboardEntry] = {}


def export_state() -> dict[str, Any]:
    """Export current in-memory state as JSON-serializable dict."""
    with _LOCK:
        return {
            "version": 1,
            "leaderboard": {k: asdict(v) for k, v in _LEADERBOARD.items()},
        }


def import_state(state: Optional[dict[str, Any]]) -> None:
    """Import state produced by export_state(). Safe to call with None."""
    if not state:
        return
    lb = state.get("leaderboard")
    if not isinstance(lb, dict):
        return
    with _LOCK:
        _LEADERBOARD.clear()
        for player, payload in lb.items():
            if isinstance(payload, dict):
                _LEADERBOARD[player] = LeaderboardEntry(
                    player=payload.get("player", player),
                    wins=int(payload.get("wins", 0) or 0),
                    losses=int(payload.get("losses", 0) or 0),
                    matches=int(payload.get("matches", 0) or 0),
                )


def _resolve_winner(match: Match) -> str:
    """Deterministic winner: highest points wins; tie -> first player."""
    if not match.players or not match.points or len(match.players) != len(match.points):
        return match.players[0] if match.players else "unknown"

    max_points = max(match.points)
    idx = match.points.index(max_points)
    return match.players[idx]


def score_match(match: Match) -> Tuple[dict, str]:
    """Return a deterministic, simple score object + winner.

    You can swap this out later with sport-specific rules.
    """
    winner = _resolve_winner(match)
    total = sum(match.points) if match.points else 0
    by_player = {p: pts for p, pts in zip(match.players, match.points)}

    score = {
        "total_points": total,
        "by_player": by_player,
        "sport": match.sport,
    }
    return score, winner


def record_match(match: Match, winner: str) -> None:
    with _LOCK:
        for player in match.players:
            entry = _LEADERBOARD.get(player) or LeaderboardEntry(player=player)
            entry.matches += 1
            if player == winner:
                entry.wins += 1
            else:
                entry.losses += 1
            _LEADERBOARD[player] = entry


def leaderboard() -> List[dict]:
    with _LOCK:
        entries = sorted(
            _LEADERBOARD.values(),
            key=lambda e: (e.wins, -e.losses, e.player.lower()),
            reverse=True,
        )
        return [asdict(e) for e in entries]
