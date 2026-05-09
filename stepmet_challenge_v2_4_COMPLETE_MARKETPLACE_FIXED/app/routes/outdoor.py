from __future__ import annotations

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.clients.meteoro_client import MeteoroClient, MeteoroConfig

router = APIRouter(prefix="/api/challenge/outdoor", tags=["challenge-outdoor"])


class OutdoorRiskReq(BaseModel):
    sport: str = Field(..., examples=["ski", "trailrunning", "mtb"])
    lat: float = Field(..., ge=-90, le=90)
    lon: float = Field(..., ge=-180, le=180)
    horizon_seconds: int = Field(7200, ge=300, le=172800)
    dt: int = Field(900, ge=60, le=3600)


@router.post("/risk")
async def outdoor_risk(req: OutdoorRiskReq):
    """Return an outdoor risk assessment by calling the Meteoro service."""
    try:
        cfg = MeteoroConfig.from_env()
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))

    client = MeteoroClient(cfg)
    return await client.outdoor_assess(
        sport=req.sport,
        lat=req.lat,
        lon=req.lon,
        horizon_seconds=req.horizon_seconds,
        dt=req.dt,
        q_in="challenge",
    )
