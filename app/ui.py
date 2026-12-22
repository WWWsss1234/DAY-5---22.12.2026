from modules.engine import GameEngine


def run_ui(engine: GameEngine) -> None:
    while not engine.is_finished():
        scene = engine.current_scene()
        print("\n" + "=" * 50)
        print(scene.text)
        if engine.state.inventory:
            print(f"Инвентарь: {', '.join(engine.state.inventory)}")

        choices = engine.available_choices()
        if not choices:
            print("Нет доступных действий.")
            break

        for i, choice in enumerate(choices, start=1):
            print(f"  {i}. {choice.text}")

        raw = input("Ваш выбор: ").strip()
        try:
            index = int(raw) - 1
            engine.make_choice(index)
        except (ValueError, IndexError):
            print("Некорректный ввод, попробуйте снова.")

    print("\n" + "=" * 50)
    print("Игра завершена.")