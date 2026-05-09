from __future__ import annotations

import os
import random
from dataclasses import dataclass
from typing import Any, Dict, Optional

import httpx


@dataclass(frozen=True)
class MeteoroConfig:
    """Configuration for the Meteoro service.

    Required:
      - METEORO_BASE_URL (e.g. https://stepmet-meteoro-...azurewebsites.net)

    Optional:
      - METEORO_API_KEY (Bearer token without the 'Bearer ' prefix)
      - METEORO_TIMEOUT_SECONDS (float, default 8)
      - METEORO_ENABLED (set to '0' to disable)
    """

    base_url: str
    api_key: Optional[str]
    timeout_seconds: float
    enabled: bool = True

    @staticmethod
    def from_env() -> "MeteoroConfig":
        enabled = os.getenv("METEORO_ENABLED", "1").strip() not in {"0", "false", "False"}

        base_url = os.getenv("METEORO_BASE_URL", "").strip().rstrip("/")
        if not base_url:
            raise ValueError("METEORO_BASE_URL is not set")

        api_key = os.getenv("METEORO_API_KEY")
        timeout_seconds = float(os.getenv("METEORO_TIMEOUT_SECONDS", "8"))
        return MeteoroConfig(base_url=base_url, api_key=api_key, timeout_seconds=timeout_seconds, enabled=enabled)


class MeteoroClient:
    """Async client for SteP-met Meteoro (Challenge -> Meteoro).

    Includes:
      - optional Bearer auth via METEORO_API_KEY
      - sensible timeouts
      - retries with jitter
      - safe fallback result if Meteoro is unavailable
    """

    def __init__(self, cfg: MeteoroConfig) -> None:
        self._cfg = cfg

    def _headers(self) -> Dict[str, str]:
        headers: Dict[str, str] = {"accept": "application/json"}
        if self._cfg.api_key:
            headers["authorization"] = f"Bearer {self._cfg.api_key}"
        return headers

    async def health(self) -> Dict[str, Any]:
        url = f"{self._cfg.base_url}/healthz"
        async with httpx.AsyncClient(timeout=self._cfg.timeout_seconds) as client:
            r = await client.get(url, headers=self._headers())
            r.raise_for_status()
            return r.json()

    async def outdoor_assess(
        self,
        *,
        sport: str,
        lat: float,
        lon: float,
        horizon_seconds: int = 7200,
        dt: int = 900,
        q_in: str = "challenge",
    ) -> Dict[str, Any]:
        if not self._cfg.enabled:
            return {
                "status": "disabled",
                "source": "meteoro",
                "reason": "meteoro_disabled",
                "risk_score": 0.0,
                "recommendation": "Meteoro coupling disabled (METEORO_ENABLED=0).",
            }

        url = f"{self._cfg.base_url}/api/meteoro/outdoor/assess"
        payload = {
            "sport": sport,
            "lat": lat,
            "lon": lon,
            "horizon_seconds": horizon_seconds,
            "dt": dt,
            "q_in": q_in,
        }

        max_attempts = 3
        base_sleep = 0.6
        last_exc: Optional[Exception] = None

        for attempt in range(1, max_attempts + 1):
            try:
                async with httpx.AsyncClient(timeout=self._cfg.timeout_seconds) as client:
                    r = await client.post(url, json=payload, headers=self._headers())
                    r.raise_for_status()
                    return r.json()
            except (httpx.TimeoutException, httpx.HTTPError) as exc:
                last_exc = exc
                if attempt == max_attempts:
                    break
                sleep_s = base_sleep * (2 ** (attempt - 1)) + random.uniform(0, 0.25)
                await _async_sleep(sleep_s)

        return {
            "status": "degraded",
            "source": "meteoro",
            "reason": "meteoro_unavailable",
            "details": str(last_exc) if last_exc else "unknown_error",
            "recommendation": "Fallback: Wetter/Risiko manuell prüfen; Startfenster konservativ planen.",
            "risk_score": 0.5,
        }


async def _async_sleep(seconds: float) -> None:
    import asyncio
    await asyncio.sleep(seconds)
