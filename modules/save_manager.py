import json
from pathlib import Path

from core.models import PlayerState


def save_state(state: PlayerState, path: str | Path) -> None:
    data = {
        "current_scene_id": state.current_scene_id,
        "inventory": state.inventory,
        "stats": state.stats,
    }
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def load_state(path: str | Path) -> PlayerState:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    return PlayerState(
        current_scene_id=raw["current_scene_id"],
        inventory=list(raw.get("inventory", [])),
        stats=dict(raw.get("stats", {})),
    )