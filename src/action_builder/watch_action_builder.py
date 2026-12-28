from src.action.abc import SecureAction
from src.action_builder.abc import SecureActionBuilder
from src.condition.abc import SecureCondition
from src.exceptions import SecureRoleUnauthorizedException
from src.user import SecureUser
from src.database import ROLE_ACTIONS


class WatchAction(SecureAction):
    def __init__(self, args: list[str]) -> None:
        self._args = args

    def get_action(self) -> str:
        return "watch"

    def allowed_for(self, user: SecureUser | None,
                    conditions: list[SecureCondition]) -> None:
        if user is None:
            raise SecureRoleUnauthorizedException(user)

        for role in user.roles:
            for row in ROLE_ACTIONS:
                if row[0] != role:
                    continue
                for perm in row[1:]:
                    if perm == "watch":
                        return
                    if perm == "watch:journal":
                        return
                    if perm == "watch:journal?":
                        return

        raise SecureRoleUnauthorizedException(user)


class WatchActionBuilder(SecureActionBuilder):
    def __init__(self) -> None:
        self._args: list[str] = []

    def with_args(self, args: list[str]) -> "WatchActionBuilder":
        self._args = args
        return self

    def build(self) -> SecureAction:
        return WatchAction(self._args)
