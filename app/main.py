from pathlib import Path

from app.ui import run_ui
from modules.editor import run_editor
from modules.engine import GameEngine
from modules.loader import load_scenario
from modules.save_manager import load_state, save_state

SAVE_PATH = Path("data/save.json")


def main() -> None:
    print("1. Играть")
    print("2. Редактор сценариев")
    mode = input("Выберите режим: ").strip()

    if mode == "2":
        run_editor("data/scenario.json")
        return

    scenario = load_scenario("data/scenario.json")
    engine = GameEngine(scenario)

    if SAVE_PATH.exists():
        answer = input("Найдено сохранение. Загрузить? (y/n): ").strip().lower()
        if answer == "y":
            engine.load_state(load_state(SAVE_PATH))

    run_ui(engine)

    if input("Сохранить прогресс? (y/n): ").strip().lower() == "y":
        save_state(engine.state, SAVE_PATH)
        print(f"Сохранено в {SAVE_PATH}")


if __name__ == "__main__":
    main()