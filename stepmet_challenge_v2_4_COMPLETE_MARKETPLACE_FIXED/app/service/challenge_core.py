from __future__ import annotations

import time
import uuid
from threading import Lock
from typing import Any, Dict, List, Optional

_LOCK = Lock()

_LEAGUES: Dict[str, Dict[str, Any]] = {}
_TEAMS: Dict[str, Dict[str, Any]] = {}
_PLAYERS: Dict[str, Dict[str, Any]] = {}
_MATCHES: Dict[str, Dict[str, Any]] = {}
_EVENTS: Dict[str, List[Dict[str, Any]]] = {}

def _id(prefix: str) -> str:
    return f"{prefix}_{uuid.uuid4().hex[:10]}"

def list_leagues() -> List[Dict[str, Any]]:
    with _LOCK:
        return list(_LEAGUES.values())

def upsert_league(payload: Dict[str, Any]) -> Dict[str, Any]:
    with _LOCK:
        lid = payload.get("id") or _id("league")
        obj = {**payload, "id": lid}
        _LEAGUES[lid] = obj
        return obj

def list_teams(league_id: Optional[str] = None) -> List[Dict[str, Any]]:
    with _LOCK:
        teams = list(_TEAMS.values())
        if league_id:
            teams = [t for t in teams if t.get("leagueId") == league_id]
        return teams

def upsert_team(payload: Dict[str, Any]) -> Dict[str, Any]:
    with _LOCK:
        tid = payload.get("id") or _id("team")
        obj = {**payload, "id": tid}
        _TEAMS[tid] = obj
        return obj

def list_players(team_id: Optional[str] = None) -> List[Dict[str, Any]]:
    with _LOCK:
        pls = list(_PLAYERS.values())
        if team_id:
            pls = [p for p in pls if p.get("teamId") == team_id]
        return pls

def upsert_player(payload: Dict[str, Any]) -> Dict[str, Any]:
    with _LOCK:
        pid = payload.get("id") or _id("player")
        obj = {**payload, "id": pid}
        _PLAYERS[pid] = obj
        return obj

def list_matches(season_id: Optional[str] = None, status: Optional[str] = None) -> List[Dict[str, Any]]:
    with _LOCK:
        ms = list(_MATCHES.values())
        if season_id:
            ms = [m for m in ms if m.get("seasonId") == season_id]
        if status:
            ms = [m for m in ms if m.get("status") == status]
        return ms

def get_match(match_id: str) -> Optional[Dict[str, Any]]:
    with _LOCK:
        return _MATCHES.get(match_id)

def create_match(payload: Dict[str, Any]) -> Dict[str, Any]:
    with _LOCK:
        mid = payload.get("id") or _id("match")
        obj = {
            "id": mid,
            "created_at": int(time.time()),
            **payload,
        }
        obj.setdefault("status", "upcoming")
        obj.setdefault("score", {"home": 0, "away": 0})
        _MATCHES[mid] = obj
        _EVENTS.setdefault(mid, [])
        return obj

def patch_match(match_id: str, patch: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    with _LOCK:
        m = _MATCHES.get(match_id)
        if not m:
            return None
        m.update(patch)
        return m

def list_events(match_id: str) -> Optional[List[Dict[str, Any]]]:
    with _LOCK:
        if match_id not in _EVENTS:
            return None
        return list(_EVENTS[match_id])

def add_event(match_id: str, payload: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    with _LOCK:
        if match_id not in _EVENTS:
            return None
        eid = payload.get("id") or _id("evt")
        evt = {"id": eid, "matchId": match_id, **payload}
        _EVENTS[match_id].append(evt)

        # very simple score update for goal events (demo)
        m = _MATCHES.get(match_id)
        if m and evt.get("type") == "goal":
            team = evt.get("team")
            if team == "home":
                m["score"]["home"] = int(m["score"].get("home", 0)) + 1
            elif team == "away":
                m["score"]["away"] = int(m["score"].get("away", 0)) + 1

        return evt

def finalize_score(match_id: str) -> Optional[Dict[str, Any]]:
    with _LOCK:
        m = _MATCHES.get(match_id)
        if not m:
            return None
        m["status"] = "finished"
        return m

def leaderboards(season_id: Optional[str] = None, scope: str = "league") -> List[Dict[str, Any]]:
    # For demo: reuse simple engine leaderboard if available externally.
    # Keep minimal: return empty list. (You can plug your scoring/ranking here.)
    return []
