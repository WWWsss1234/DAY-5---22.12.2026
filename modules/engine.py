from core.models import Choice, PlayerState, Scenario, Scene


class GameEngine:
    def __init__(self, scenario: Scenario) -> None:
        self._scenario = scenario
        self._state = PlayerState(current_scene_id=scenario.start_scene)

    @property
    def state(self) -> PlayerState:
        return self._state

    def current_scene(self) -> Scene:
        return self._scenario.scenes[self._state.current_scene_id]

    def available_choices(self) -> list[Choice]:
        scene = self.current_scene()
        result = []
        for ch in scene.choices:
            if ch.req_item and ch.req_item not in self._state.inventory:
                continue
            result.append(ch)
        return result

    def make_choice(self, index: int) -> Scene:
        choices = self.available_choices()
        if index < 0 or index >= len(choices):
            raise ValueError("Недопустимый индекс выбора")
        chosen = choices[index]
        if chosen.give_item and chosen.give_item not in self._state.inventory:
            self._state.inventory.append(chosen.give_item)
        self._state.current_scene_id = chosen.next_scene
        return self.current_scene()

    def is_finished(self) -> bool:
        return self.current_scene().is_final

    def load_state(self, state: PlayerState) -> None:
        self._state = state