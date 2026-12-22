import json
from pathlib import Path
from collections import deque

from core.models import Choice, Scene, Scenario


class ScenarioValidationError(Exception):
    pass


def load_scenario(path: str | Path) -> Scenario:
    file_path = Path(path)
    if not file_path.exists():
        raise ScenarioValidationError(f"Файл сценария не найден: {file_path}")

    try:
        raw = json.loads(file_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ScenarioValidationError(f"Ошибка синтаксиса JSON: {exc}") from exc

    if "start_scene" not in raw or "scenes" not in raw:
        raise ScenarioValidationError("В сценарии отсутствуют поля start_scene или scenes")

    scenes: dict[str, Scene] = {}
    for scene_id, scene_data in raw["scenes"].items():
        choices = []
        for ch in scene_data.get("choices", []):
            if "text" not in ch or "next_scene" not in ch:
                raise ScenarioValidationError(
                    f"Некорректный выбор в сцене '{scene_id}': нужны поля text и next_scene"
                )
            choices.append(
                Choice(
                    text=ch["text"],
                    next_scene=ch["next_scene"],
                    req_item=ch.get("req_item"),
                    give_item=ch.get("give_item"),
                )
            )
        scenes[scene_id] = Scene(
            id=scene_id,
            text=scene_data.get("text", ""),
            is_final=bool(scene_data.get("is_final", False)),
            choices=choices,
        )

    scenario = Scenario(start_scene=raw["start_scene"], scenes=scenes)
    validate_scenario(scenario)
    return scenario


def validate_scenario(scenario: Scenario) -> None:
    if scenario.start_scene not in scenario.scenes:
        raise ScenarioValidationError(
            f"Стартовая сцена '{scenario.start_scene}' не найдена"
        )

    for scene in scenario.scenes.values():
        for choice in scene.choices:
            if choice.next_scene not in scenario.scenes:
                raise ScenarioValidationError(
                    f"Сцена '{scene.id}' ссылается на несуществующую '{choice.next_scene}'"
                )

    # BFS: проверяем достижимость финальной сцены
    visited = set()
    queue = deque([scenario.start_scene])
    final_reachable = False

    while queue:
        current_id = queue.popleft()
        if current_id in visited:
            continue
        visited.add(current_id)
        current = scenario.scenes[current_id]
        if current.is_final:
            final_reachable = True
            break
        for choice in current.choices:
            if choice.next_scene not in visited:
                queue.append(choice.next_scene)

    if not final_reachable:
        raise ScenarioValidationError("Из стартовой сцены недостижима ни одна финальная сцена")