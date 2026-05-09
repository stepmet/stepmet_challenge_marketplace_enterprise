
from fastapi import APIRouter

router = APIRouter(prefix="/api/challenge/coach", tags=["AI Coach"])

@router.post("/chat")
async def coach_chat(payload: dict):
    q = payload.get("question", "")
    return {
        "answer": f"AI Coach Analyse: Für '{q}' empfehlen wir intensiveres Pressing, kompakte Linien und gezieltes Umschalttraining."
    }
