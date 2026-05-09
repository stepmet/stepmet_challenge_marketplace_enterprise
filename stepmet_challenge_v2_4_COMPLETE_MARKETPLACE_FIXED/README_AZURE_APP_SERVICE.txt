SteP-met Challenge – Azure App Service ZIP Package

Dieses ZIP ist vorbereitet für ein Deployment auf Azure App Service (Linux, Python).

Struktur:
- requirements.txt
- env.example
- app/
- spef/
- anchorage/

Wichtige Hinweise für Azure:
- Runtime-Stack: Python 3.11 (oder 3.10)
- Startup Command im App Service (empfohlen):
    gunicorn --chdir /home/site/wwwroot -k uvicorn.workers.UvicornWorker app.main:app --bind 0.0.0.0:${PORT:-8000} --timeout 120
- Health Endpoint: /healthz

---

## Azure Hinweis (wichtig)
Wenn in den Deployment-Logs "Skipping build. Project type: Run-From-Zip" erscheint, werden **requirements.txt** nicht installiert.
Stelle in App-Einstellungen sicher:
- ENABLE_ORYX_BUILD=true
- SCM_DO_BUILD_DURING_DEPLOYMENT=true
- WEBSITE_RUN_FROM_PACKAGE=0 (oder Variable entfernen)

Danach ZIP erneut via "Bereitstellungscenter → Durchsuchen" hochladen und App neu starten.
