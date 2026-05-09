
from fastapi import APIRouter

router = APIRouter(prefix="/api/challenge/support", tags=["AI Support"])

@router.post("/chat")
async def support_chat(payload: dict):
    q = payload.get("question", "")
    return {
        "answer": f"AI Support Antwort: Anfrage '{q}' verarbeitet. Nutzen Sie /docs für technische API-Details und Dashboardfunktionen."
    }
