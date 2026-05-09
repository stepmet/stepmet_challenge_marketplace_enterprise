from typing import Optional, Literal

from pydantic import BaseModel


SchoolLevel = Literal[
    "sek_a",
    "sek_b",
    "sek_c",
    "sportschool",
    "vocational_efz",
    "vocational_eba",
    "fh",
    "other",
]


class CompetitionContext(BaseModel):
    """
    Context object describing the competitive environment of a match.

    This captures sport, league (e.g. NLA, Super League) and school level
    (Sek, Berufsbildung, Sportschule, FH, etc.).
    """
    sport: str = "generic"
    league: Optional[str] = None
    school_level: Optional[SchoolLevel] = None
    season: Optional[str] = None
