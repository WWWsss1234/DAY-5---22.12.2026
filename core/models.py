from dataclasses import dataclass, field
from typing import Any


@dataclass
class Choice:
    text: str
    next_scene: str
    req_item: str | None = None
    give_item: str | None = None


@dataclass
class Scene:
    id: str
    text: str
    is_final: bool = False
    choices: list[Choice] = field(default_factory=list)


@dataclass
class Scenario:
    start_scene: str
    scenes: dict[str, Scene]


@dataclass
class PlayerState:
    current_scene_id: str
    inventory: list[str] = field(default_factory=list)
    stats: dict[str, int] = field(default_factory=dict)