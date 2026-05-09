
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse(
        "challenge_dashboard.html",
        {"request": request}
    )

@router.get("/support-dashboard", response_class=HTMLResponse)
async def support_dashboard(request: Request):
    return templates.TemplateResponse(
        "support_dashboard.html",
        {"request": request}
    )

@router.get("/api/challenge/ai/status")
async def ai_status():
    return {
        "status": "active",
        "module": "Sports AI Analytics",
        "ml_layer": "prepared",
        "copilot_connector": "prepared",
        "teams_connector": "prepared"
    }

@router.get("/api/challenge/ai/insights")
async def ai_insights():
    return {
        "team_analysis": [
            {
                "team": "Falcons",
                "insight": "Defensive transitions weak",
                "recommendation": "Increase defensive rotation training"
            },
            {
                "team": "Sharks",
                "insight": "High pass error rate",
                "recommendation": "Pressing & pass accuracy drills"
            }
        ]
    }


# --- AI SPORTS POST EXTENSIONS ---

@router.post("/api/challenge/ai/run")
async def ai_run(payload: dict):
    return {
        "status": "success",
        "mode": payload.get("mode", "team_analysis"),
        "analysis": "Defensive Umschaltmomente schwach",
        "recommendation": "Pressing- und Rotationsübungen erhöhen",
        "risk_score": 0.42
    }

@router.post("/api/challenge/ai/chat")
async def ai_chat(payload: dict):
    question = payload.get("question", "")
    return {
        "status": "ok",
        "question": question,
        "answer": "Die KI empfiehlt zusätzliche Analyse der Matchdaten und Trainingsintensität.",
        "connector": "Copilot 365 / Teams vorbereitet"
    }

@router.post("/api/challenge/ai/team-analysis")
async def team_analysis(payload: dict):
    return {
        "team": payload.get("team", "Unknown"),
        "stability": 0.74,
        "offense": 0.68,
        "defense": 0.59,
        "fatigue": 0.33,
        "recommendation": "Defensivübergänge optimieren"
    }

@router.post("/api/challenge/ai/player-analysis")
async def player_analysis(payload: dict):
    return {
        "player": payload.get("player", "Unknown"),
        "performance": 0.81,
        "pass_accuracy": 0.77,
        "decision_quality": 0.69,
        "recommendation": "Passdrucktraining"
    }

@router.post("/api/challenge/ai/training-plan")
async def training_plan(payload: dict):
    return {
        "status": "generated",
        "focus": "Defensive Stabilität",
        "sessions": [
            "5v4 Transition",
            "Pressing Rotation",
            "Ball Recovery"
        ]
    }
