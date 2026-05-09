"""Minimal example for using the SteP-met Prompt Engineering Framework (SPEF)
for a system development / TRL roadmap task.
"""

from main import stepmet_pipeline

if __name__ == "__main__":
    result = stepmet_pipeline(
        domain="system_dev",
        level="advanced",
        style="technical",
        user_task="""
Wir entwickeln ein KI-gestütztes Lernsystem (SteP-met Study Mode Enterprise)
für Berufslernende in der Schweiz.

Erstelle:
- eine TRL-Roadmap von TRL 4 auf TRL 7 (Azure-Deployment-fähig),
- einen groben Architekturvorschlag (Module, Datenflüsse),
- eine Liste möglicher Azure-Ressourcen (nur auflisten, keine Konfiguration im Detail).
""",
    )
    print(result)
