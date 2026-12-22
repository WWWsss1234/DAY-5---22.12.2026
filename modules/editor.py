import json
from pathlib import Path


def run_editor(output_path: str | Path) -> None:
    scenes: dict[str, dict] = {}
    print("=== Редактор сценариев ===")
    while True:
        scene_id = input("ID сцены (или пусто для завершения): ").strip()
        if not scene_id:
            break
        text = input("Текст сцены: ").strip()
        is_final = input("Финальная сцена? (y/n): ").strip().lower() == "y"
        choices = []
        if not is_final:
            while True:
                choice_text = input("Текст выбора (пусто — закончить): ").strip()
                if not choice_text:
                    break
                next_scene = input("ID следующей сцены: ").strip()
                give_item = input("Выдать предмет (пусто — нет): ").strip() or None
                req_item = input("Требовать предмет (пусто — нет): ").strip() or None
                choice = {"text": choice_text, "next_scene": next_scene}
                if give_item:
                    choice["give_item"] = give_item
                if req_item:
                    choice["req_item"] = req_item
                choices.append(choice)
        scenes[scene_id] = {
            "text": text,
            "is_final": is_final,
            "choices": choices,
        }

    if not scenes:
        print("Сцены не добавлены.")
        return

    start = input("ID стартовой сцены: ").strip()
    if start not in scenes:
        print(f"Ошибка: сцена '{start}' не найдена.")
        return

    scenario = {"start_scene": start, "scenes": scenes}
    Path(output_path).write_text(
        json.dumps(scenario, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Сценарий сохранён в {output_path}")