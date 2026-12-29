from src.action.abc import SecureAction
from src.action_builder.abc import SecureActionBuilder


class StaticActionBuilder(SecureActionBuilder):
    def __init__(self, action: SecureAction) -> None:
        self._action = action

    def build(self) -> SecureAction:
        return self._action
