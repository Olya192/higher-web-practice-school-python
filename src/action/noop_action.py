from src.action.abc import SecureAction
from src.condition.abc import SecureCondition
from src.user import SecureUser


class NoopAction(SecureAction):
    def __init__(self, name: str) -> None:
        self._name = name

    def get_action(self):
        return self._name

    def allowed_for(self, user: SecureUser | None,
                    conditions: list[SecureCondition]) -> None:
        # logout/exit/history/leave — доступны всем залогиненным
        pass
