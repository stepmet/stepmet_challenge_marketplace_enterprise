from __future__ import annotations

import logging

from fastapi import FastAPI, HTTPException
from pydantic import ValidationError
from starlette.concurrency import run_in_threadpool

from app.domain.models import (
    Match, ScoreResponse,
    League, Team, Player, MatchV1, MatchEvent
)
from app.service import engine
from app.service.blob_storage import AzureBlobStore
from app.service.challenge_meta import get_meta
from app.service.challenge_core import (
    list_leagues, upsert_league,
    list_teams, upsert_team,
    list_players, upsert_player,
    list_matches, get_match, create_match, patch_match,
    list_events, add_event, finalize_score, leaderboards,
)


log = logging.getLogger("challenge")


app = FastAPI(title="SteP-met Challenge", version="1.1.1")


@app.on_event("startup")
async def _startup() -> None:
    """Load persisted state from Azure Blob Storage (best-effort)."""
    try:
        store = AzureBlobStore.from_env()
    except Exception:
        # Storage not configured; run in-memory
        return

    def _load() -> None:
        store.ensure_container()
        state = store.read_json()
        engine.import_state(state)

    await run_in_threadpool(_load)


@app.get("/healthz", include_in_schema=False)
def healthz() -> dict:
    return {"status": "ok"}


@app.get("/api/challenge/health")
def challenge_health() -> dict:
    return {"status": "ok"}


# ----------------------
# Legacy demo endpoints (hidden in Swagger)
# Keep for backwards compatibility; productive API is /api/challenge/*
# ----------------------
@app.post("/score", response_model=ScoreResponse, include_in_schema=False)
async def score(match: Match) -> ScoreResponse:
    score_obj, winner = engine.score_match(match)
    engine.record_match(match, winner)

    # Persist leaderboard (best-effort)
    try:
        store = AzureBlobStore.from_env()

        def _save() -> None:
            store.write_json(engine.export_state())

        await run_in_threadpool(_save)
    except Exception:
        pass

    # Build response explicitly to avoid ResponseModel validation surprises
    try:
        return ScoreResponse(
            sport=match.sport,
            players=match.players,
            points=match.points,
            winner=winner,
            score=score_obj,
            leaderboard=engine.leaderboard(),
        )
    except ValidationError:
        log.exception("ScoreResponse validation failed")
        raise HTTPException(status_code=500, detail="internal_error")


@app.get("/leaderboard", include_in_schema=False)
def get_leaderboard() -> list[dict]:
    return engine.leaderboard()


# ----------------------
# Meta endpoints
# ----------------------
@app.get("/api/challenge/meta/sports")
def meta_sports():
    return get_meta().get("sports", [])

@app.get("/api/challenge/meta/rulesets")
def meta_rulesets(sport: str | None = None):
    rulesets = get_meta().get("rulesets", [])
    if sport:
        rulesets = [r for r in rulesets if r.get("sport") == sport]
    return rulesets

@app.get("/api/challenge/meta/seasons")
def meta_seasons(leagueId: str | None = None):
    seasons = get_meta().get("seasons", [])
    if leagueId:
        seasons = [s for s in seasons if s.get("leagueId") == leagueId]
    return seasons


# ----------------------
# Competitions
# ----------------------
@app.get("/api/challenge/leagues")
def leagues():
    return list_leagues()

@app.post("/api/challenge/leagues")
def leagues_upsert(payload: League):
    return upsert_league(payload.model_dump())

@app.get("/api/challenge/teams")
def teams(leagueId: str | None = None):
    return list_teams(leagueId)

@app.post("/api/challenge/teams")
def teams_upsert(payload: Team):
    return upsert_team(payload.model_dump())

@app.get("/api/challenge/players")
def players(teamId: str | None = None):
    return list_players(teamId)

@app.post("/api/challenge/players")
def players_upsert(payload: Player):
    return upsert_player(payload.model_dump())


# ----------------------
# Matches
# ----------------------
@app.get("/api/challenge/matches")
def matches(seasonId: str | None = None, status: str | None = None):
    return list_matches(seasonId, status)

@app.get("/api/challenge/matches/{matchId}")
def match_get(matchId: str):
    m = get_match(matchId)
    if not m:
        raise HTTPException(status_code=404, detail="match_not_found")
    return m

@app.post("/api/challenge/matches")
def match_create(payload: MatchV1):
    return create_match(payload.model_dump(exclude_none=True))

@app.patch("/api/challenge/matches/{matchId}")
def match_patch(matchId: str, patch: dict):
    m = patch_match(matchId, patch)
    if not m:
        raise HTTPException(status_code=404, detail="match_not_found")
    return m


# ----------------------
# Events & Scoring
# ----------------------
@app.get("/api/challenge/matches/{matchId}/events")
def events_get(matchId: str):
    evts = list_events(matchId)
    if evts is None:
        raise HTTPException(status_code=404, detail="match_not_found")
    return evts

@app.post("/api/challenge/matches/{matchId}/events")
def events_add(matchId: str, payload: MatchEvent):
    evt = add_event(matchId, payload.model_dump(exclude_none=True))
    if not evt:
        raise HTTPException(status_code=404, detail="match_not_found")
    return evt

@app.post("/api/challenge/matches/{matchId}/score/finalize")
def score_finalize(matchId: str):
    m = finalize_score(matchId)
    if not m:
        raise HTTPException(status_code=404, detail="match_not_found")
    return m


# ----------------------
# Leaderboards & Stats (stub)
# ----------------------
@app.get("/api/challenge/leaderboards")
def leaderboards_get(seasonId: str | None = None, scope: str = "league"):
    return leaderboards(seasonId, scope)


# --- SteP-met Challenge Dashboard Extension ---
try:
    from app.routers.dashboard_routes import router as dashboard_router
    app.include_router(dashboard_router)
except Exception as e:
    print(f"Dashboard router warning: {e}")


from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="app/templates")

from app.routers.coach_routes import router as coach_router
from app.routers.support_routes import router as support_router

app.include_router(coach_router)
app.include_router(support_router)

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse(
        "challenge_dashboard.html",
        {"request": request}
    )

@app.get("/support-dashboard", response_class=HTMLResponse)
async def support_dashboard(request: Request):
    return templates.TemplateResponse(
        "support_dashboard.html",
        {"request": request}
    )
