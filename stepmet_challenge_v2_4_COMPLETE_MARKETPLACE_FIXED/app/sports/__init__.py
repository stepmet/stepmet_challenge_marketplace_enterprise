from typing import Dict

from .base import SportEngine
from .generic import GenericEngine


# Single generic instance is reused for many sports for now.
_generic = GenericEngine()

SPORT_REGISTRY: Dict[str, SportEngine] = {
    # generic / fallback
    "generic": _generic,

    # Rückwärtskompatible Standard-Sportarten
    "table_tennis": _generic,
    "tischtennis": _generic,
    "tennis": _generic,
    "volleyball": _generic,
    "football": _generic,
    "fussball": _generic,
    "soccer": _generic,
    "unihockey": _generic,
    "floorball": _generic,
    "billiard": _generic,
    "billard": _generic,
    "darts": _generic,
    "swimming": _generic,
    "schwimmen": _generic,
    "rugby": _generic,

    # Ice hockey / Eishockey
    "ice_hockey": _generic,
    "eishockey": _generic,
}


def get_engine(sport: str) -> SportEngine:
    """Return the best matching sport engine for the given sport name."""
    key = (sport or "generic").lower()
    return SPORT_REGISTRY.get(key, _generic)
