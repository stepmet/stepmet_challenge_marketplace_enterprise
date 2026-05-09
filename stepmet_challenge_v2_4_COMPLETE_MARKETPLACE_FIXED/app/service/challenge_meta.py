import json
import os
from functools import lru_cache
from typing import Any, Dict

DEFAULT_META = {
    "schema_version": "1.0",
    "sports": [{"id": "generic", "label": "Generic"}],
    "rulesets": [{"id": "generic_v1", "sport": "generic", "label": "Generic v1"}],
    "seasons": [],
}

def _load_json(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

@lru_cache(maxsize=1)
def get_meta() -> Dict[str, Any]:
    path = os.getenv("CHALLENGE_META_PATH", "config/challenge_meta.json")
    if os.path.exists(path):
        try:
            return _load_json(path)
        except Exception:
            return DEFAULT_META
    return DEFAULT_META
