def apply_growth_mindset_layer(text: str) -> str:
    """Append a short growth-mindset framing to the prompt.

    This tells the model to treat errors as learning opportunities and
    to propose improvements if something seems unclear or inconsistent.
    """
    suffix = (
        "\n[WACHSTUMSORIENTIERTER MODUS]\n"
        "Falls im Lösungsweg Widersprüche, Lücken oder Fehler auftreten,\n"
        "benenne sie kurz und schlage aktiv Verbesserungen oder Alternativen vor.\n"
    )
    return text.rstrip() + "\n" + suffix
