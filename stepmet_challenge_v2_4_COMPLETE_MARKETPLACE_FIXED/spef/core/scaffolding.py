from typing import Literal

Level = Literal["A1", "A2", "B1", "B2", "basic", "intermediate", "advanced"]

def build_scaffolding_frame(level: Level, user_task: str) -> str:
    """Return a textual scaffolding frame for the given level and task.

    This does not try to be smart – it simply wraps the user task with a
    few meta-instructions that enforce structured, step-by-step reasoning.
    """
    header = f"[SCAFFOLDING: level={level}]\n"
    instructions = (
        "Bearbeite die folgende Aufgabe in klaren, nummerierten Schritten.\n"
        "Beginne mit einer groben Struktur, verfeinere dann die Details.\n"
        "Markiere Zwischenergebnisse und Teilergebnisse deutlich.\n\n"
    )
    return header + instructions + user_task.strip() + "\n"
