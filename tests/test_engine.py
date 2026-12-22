import unittest
from pathlib import Path
import tempfile

from core.models import PlayerState
from modules.engine import GameEngine
from modules.loader import ScenarioValidationError, load_scenario
from modules.save_manager import load_state, save_state


class TestGameEngine(unittest.TestCase):
    def setUp(self) -> None:
        self.scenario = load_scenario("data/scenario.json")
        self.engine = GameEngine(self.scenario)

    def test_start_scene(self) -> None:
        self.assertEqual(self.engine.current_scene().id, "hallway")

    def test_choice_requires_item(self) -> None:
        choices = self.engine.available_choices()
        self.assertEqual(len(choices), 1)

    def test_pick_item_and_finish(self) -> None:
        self.engine.make_choice(0)  # Осмотреть пол -> find_key
        self.assertIn("rusty_key", self.engine.state.inventory)
        choices = self.engine.available_choices()
        self.assertEqual(len(choices), 1)  # в find_key один выбор
        self.engine.make_choice(0)  # Назад к двери -> hallway
        choices = self.engine.available_choices()
        self.assertEqual(len(choices), 2)  # теперь оба выбора доступны
        self.engine.make_choice(1)  # Открыть дверь -> freedom
        self.assertTrue(self.engine.is_finished())

    def test_save_and_load(self) -> None:
        self.engine.make_choice(0)
        with tempfile.TemporaryDirectory() as tmp:
            save_path = Path(tmp) / "save.json"
            save_state(self.engine.state, save_path)
            loaded = load_state(save_path)
            self.assertEqual(loaded.current_scene_id, self.engine.state.current_scene_id)
            self.assertEqual(loaded.inventory, self.engine.state.inventory)

    def test_validation_unknown_scene(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.json"
            bad.write_text(
                '{"start_scene": "a", "scenes": {"a": {"text": "x", '
                '"choices": [{"text": "y", "next_scene": "missing"}]}}}',
                encoding="utf-8",
            )
            with self.assertRaises(ScenarioValidationError):
                load_scenario(bad)


if __name__ == "__main__":
    unittest.main()