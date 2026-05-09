from typing import Literal

Domain = Literal["system_dev", "daz_a2", "abu", "generic"]


def build_learning_or_dev_path(domain: Domain, level: str) -> str:
    """Return a short domain-specific path/plan.

    Für "system_dev" ist dies ein Entwicklungs- / TRL-Fahrplan,
    für "daz_a2" bzw. "abu" ein grober didaktischer Ablauf.
    """
    if domain == "system_dev":
        return f"""[ENTWICKLUNGSPFAD: SYSTEM_DEV, LEVEL={level}]
1. Anforderungsklärung und Zieldefinition.
2. Architekturentwurf (Module, Datenflüsse, Schnittstellen).
3. MVP definieren und priorisieren.
4. Implementierung mit KI-Unterstützung (SPEF).
5. Testen in realitätsnaher Umgebung (TRL 5–7).
6. Iteratives Hardening, Monitoring und Dokumentation."""
    if domain == "daz_a2":
        return f"""[LERNPFAD: DaZ A2]
1. Kurzer Einstieg mit einer Alltagssituation (Dialog, Bild, Audio).
2. Wichtige Redemittel und Wortschatz gemeinsam herausarbeiten.
3. Kurze angeleitete Übung (Lücken, Zuordnen, Mini-Dialog).
4. Partner- oder Gruppenübung mit freierem Sprechen/Schreiben.
5. Reflexion: Was habe ich gelernt, was brauche ich noch?"""
    if domain == "abu":
        return f"""[LERNPFAD: ABU]
1. Einstieg über ein konkretes Alltagsbeispiel.
2. Fachliche Begriffe klären und im Kontext verwenden.
3. Kurze Theorie-Sequenz mit Visualisierung.
4. Anwendung auf Fallbeispiele oder Rechnungen.
5. Reflexion: Was bedeutet das für meinen Alltag/Beruf?"""
    # generic fallback
    return f"""[PFAD: GENERISCH, LEVEL={level}]
1. Problem klären und Ziel definieren.
2. Vorwissen sammeln und strukturieren.
3. Lösungsmöglichkeiten skizzieren.
4. Beste Option ausarbeiten.
5. Ergebnisse reflektieren und dokumentieren."""
