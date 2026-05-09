from __future__ import annotations

from typing import List, Optional
from pydantic import BaseModel, Field


class Match(BaseModel):
    sport: str = Field(default="generic", description="Sport identifier, e.g. 'generic', 'tennis', 'darts'.")
    players: List[str] = Field(min_length=2, description="List of player names.")
    points: List[int] = Field(min_length=2, description="Parallel list of points for each player.")
    winner: Optional[str] = Field(default=None, description="Optional winner name. If omitted, winner is derived from points.")


class ScoreResponse(BaseModel):
    sport: str
    players: List[str]
    points: List[int]
    winner: str
    score: dict
    # Optional convenience payload for clients (e.g., Copilot Studio)
    leaderboard: Optional[list[dict]] = None


# ---------------------------
# Challenge Core (produktive API v1)
# ---------------------------

class League(BaseModel):
    id: Optional[str] = None
    name: str

class Team(BaseModel):
    id: Optional[str] = None
    leagueId: Optional[str] = None
    name: str

class Player(BaseModel):
    id: Optional[str] = None
    teamId: Optional[str] = None
    name: str

class MatchV1(BaseModel):
    id: Optional[str] = None
    sport: str = Field(default="generic")
    ruleset: str = Field(default="generic_v1")
    seasonId: Optional[str] = None
    homeTeamId: Optional[str] = None
    awayTeamId: Optional[str] = None
    startTime: Optional[str] = None
    status: str = Field(default="upcoming", description="upcoming|live|finished")
    score: dict = Field(default_factory=lambda: {"home": 0, "away": 0})

class MatchEvent(BaseModel):
    id: Optional[str] = None
    type: str = Field(description="event type, e.g. goal, penalty")
    timestamp: Optional[str] = None
    team: Optional[str] = Field(default=None, description="home|away")
    teamId: Optional[str] = None
    playerId: Optional[str] = None
    payload: dict = Field(default_factory=dict)

class LeaderboardEntry(BaseModel):
    rank: int
    teamId: str
    played: int
    wins: int
    draws: int
    losses: int
    points: int
    goalsFor: int
    goalsAgainst: int
