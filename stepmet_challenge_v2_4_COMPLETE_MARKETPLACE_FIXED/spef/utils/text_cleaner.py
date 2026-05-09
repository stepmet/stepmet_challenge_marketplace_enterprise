import re

def clean_text(text: str) -> str:
    """Very small helper to normalise whitespace and remove trailing spaces."""
    # Collapse multiple blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)
    # Strip trailing spaces on each line
    text = "\n".join(line.rstrip() for line in text.splitlines())
    return text.strip() + "\n"
