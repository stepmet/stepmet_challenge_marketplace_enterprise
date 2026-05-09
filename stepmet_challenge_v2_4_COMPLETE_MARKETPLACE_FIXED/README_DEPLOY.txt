SteP-met Challenge (GitHub → Azure App Service) Deploy Notes
===========================================================

Empfohlenes Setup (wie Forest)
-----------------------------
1) Azure App Service (Linux) – Stack: Python 3.11
2) Deployment: GitHub Actions (Deployment Center → GitHub)
3) Startbefehl (Configuration → General settings → Startup Command):

   bash startup.sh

Warum das stabil ist:
- nutzt den gleichen Start-Mechanismus wie Forest
- verhindert Pfad-/Interpreter-Probleme
- läuft sauber mit Oryx Build (Dependencies werden beim Deploy installiert)

Alternative (direkter Gunicorn-Startbefehl)
-------------------------------------------
python3 -m gunicorn app.main:app -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:$PORT --timeout 120 --workers 1

Copilot Studio / Swagger
------------------------
- OpenAPI: /openapi.json
- Health: /api/challenge/health (und /healthz ist hidden)
- Legacy Endpoints (/score, /leaderboard) sind include_in_schema=False (keine Doppel-Endpunkte im Swagger)

Hinweis: Azure Blob Storage
---------------------------
Wenn BLOB_STORAGE_ENABLED=true gesetzt ist (siehe env.example), werden Leaderboard/State best-effort persistiert.
Ohne Storage läuft die App in-memory (für Demos/Tests).
