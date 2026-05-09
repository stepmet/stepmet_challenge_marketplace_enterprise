from __future__ import annotations

from typing import Any, Dict

from spef.main import SPEFPipeline


_pipeline = SPEFPipeline()


def build_user_task_from_match(match: Dict[str, Any]) -> str:
    """Create a short natural-language task description from a match payload."""
    sport = match.get("sport", "Sport")
    players = match.get("players", [])
    points = match.get("points", [])
    parts = [f"Sport: {sport}"]
    if players:
        parts.append("Players: " + ", ".join(map(str, players)))
    if points:
        parts.append("Points: " + ", ".join(map(str, points)))
    return " | ".join(parts)


def generate_feedback(match: Dict[str, Any], learner_profile: Dict[str, Any] | None = None) -> Dict[str, Any]:
    """Run the SPEF pipeline and return its result.

    This is an optional feature; it is NOT required for scoring.
    """
    task = build_user_task_from_match(match)
    ctx: Dict[str, Any] = {"task": task, "match": match}
    if learner_profile:
        ctx["learner_profile"] = learner_profile
    return _pipeline.run(ctx)
