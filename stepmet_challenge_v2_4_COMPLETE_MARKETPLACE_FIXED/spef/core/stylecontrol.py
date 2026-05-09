from typing import Literal

Style = Literal["technical", "neutral", "schuelerfreundlich"]

def apply_style_control(style: Style, text: str) -> str:
    """Inject style hints into the prompt based on the desired style.

    - "technical": concise, architecture- and code-oriented.
    - "neutral": balanced, explanatory.
    - "schuelerfreundlich": simple, learner-friendly German.
    """
    if style == "technical":
        hint = (
            "\n[STIL: TECHNISCH]\n"
            "Nutze eine sachliche, präzise Sprache. Strukturiere mit Überschriften,\n"
            "Listen und Tabellen, wo sinnvoll. Vermeide unnötige Ausschmückungen.\n"
        )
    elif style == "schuelerfreundlich":
        hint = (
            "\n[STIL: SCHÜLERFREUNDLICH]\n"
            "Erkläre Begriffe einfach. Nutze kurze Sätze. Verwende Beispiele aus dem Alltag.\n"
        )
    else:
        hint = (
            "\n[STIL: NEUTRAL]\n"
            "Nutze eine gut verständliche, ausgewogene Sprache.\n"
        )
    return text.rstrip() + "\n" + hint
