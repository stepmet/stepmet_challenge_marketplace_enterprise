from dataclasses import dataclass

@dataclass
class SimpleEvaluation:
    """Very lightweight evaluation container.

    This is intentionally simple and can be replaced by more advanced
    evaluation (Rubrics, checklists, etc.) later.
    """
    completeness: int  # 1–5
    structure: int     # 1–5
    clarity: int       # 1–5
    comments: str = ""

    def as_dict(self):
        return {
            "completeness": self.completeness,
            "structure": self.structure,
            "clarity": self.clarity,
            "comments": self.comments,
        }
