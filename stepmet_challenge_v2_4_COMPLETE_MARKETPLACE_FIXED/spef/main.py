from pathlib import Path
from typing import Literal, Optional

from .core.scaffolding import build_scaffolding_frame
from .core.mindset import apply_growth_mindset_layer
from .core.stylecontrol import apply_style_control
from .core.learningpaths import build_learning_or_dev_path
from .utils.text_cleaner import clean_text

Domain = Literal["system_dev", "daz_a2", "abu", "generic"]
Level = Literal["A1", "A2", "B1", "B2", "basic", "intermediate", "advanced"]
Style = Literal["technical", "neutral", "schuelerfreundlich"]


def _load_base_prompt() -> str:
    """Load the generic SPEF base prompt from the prompts directory."""
    base_dir = Path(__file__).resolve().parent
    prompt_path = base_dir / "prompts" / "base_prompt.txt"
    return prompt_path.read_text(encoding="utf-8")


def stepmet_pipeline(
    domain: Domain,
    level: Level,
    style: Style,
    user_task: str,
    trl_context: Optional[str] = None,
) -> str:
    """Build a fully composed prompt for an LLM.

    In dieser Version wird kein LLM aufgerufen – die Funktion gibt den
    fertig zusammengesetzten Prompt zurück. Dieser kann in Tests oder in
    einer späteren Pipeline direkt an Azure OpenAI übergeben werden.
    """
    base_prompt = _load_base_prompt()
    scaffolding = build_scaffolding_frame(level, user_task)
    learning_path = build_learning_or_dev_path(domain, level)

    if trl_context:
        trl_block = f"\n[TRL-KONTEXT]\n{trl_context.strip()}\n"
    else:
        trl_block = ""

    composed = (
        base_prompt.rstrip()
        + "\n\n"
        + scaffolding.rstrip()
        + "\n\n"
        + learning_path.rstrip()
        + trl_block
    )
    composed = apply_growth_mindset_layer(composed)
    composed = apply_style_control(style, composed)
    composed = clean_text(composed)
    return composed


if __name__ == "__main__":
    example = stepmet_pipeline(
        domain="generic",
        level="basic",
        style="neutral",
        user_task="Erkläre kurz, was das SteP-met Prompt Engineering Framework (SPEF) ist.",
    )
    print(example)
