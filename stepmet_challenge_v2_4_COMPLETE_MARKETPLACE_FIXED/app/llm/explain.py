from __future__ import annotations

from app.config import settings


async def explain_match(sport: str, players: list[str], points: list[int], winner: str) -> str:
    """Return a short natural-language explanation.

    - If Azure/OpenAI credentials are present, use a lightweight LLM call.
    - Otherwise, return a deterministic explanation (safe fallback for demos).
    """
    fallback = (
        f"In {sport}, {winner} wins because they achieved the highest score. "
        + "Points: "
        + ", ".join(f"{p}={pts}" for p, pts in zip(players, points))
        + "."
    )

    if not (settings.azure_openai_endpoint and settings.azure_openai_api_key and settings.azure_openai_deployment):
        return fallback

    try:
        from openai import AzureOpenAI  # type: ignore
    except Exception:
        return fallback

    client = AzureOpenAI(
        api_key=settings.azure_openai_api_key,
        azure_endpoint=settings.azure_openai_endpoint,
        api_version=settings.azure_openai_api_version,
    )

    prompt = (
        "Explain in 1-2 short sentences (German) why the winner won based on points. "
        "Be concise and friendly.\n\n"
        f"Sport: {sport}\n"
        f"Players: {players}\n"
        f"Points: {points}\n"
        f"Winner: {winner}\n"
    )

    try:
        resp = client.responses.create(
            model=settings.azure_openai_deployment,
            input=prompt,
            max_output_tokens=120,
        )
        text = getattr(resp, "output_text", None)
        if text:
            return text.strip()

        out_parts: list[str] = []
        for item in getattr(resp, "output", []) or []:
            for c in getattr(item, "content", []) or []:
                if getattr(c, "type", "") == "output_text":
                    out_parts.append(getattr(c, "text", ""))
        return ("".join(out_parts).strip() or fallback)
    except Exception:
        return fallback
