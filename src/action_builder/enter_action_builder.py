from src.action.abc import SecureAction
from src.action_builder.abc import SecureActionBuilder
from src.condition.abc import SecureCondition
from src.exceptions import SecureRoleUnauthorizedException
from src.user import SecureUser
from src.database import ROLE_ACTIONS
from src.condition.director_absent import DirectorAbsentCondition


class EnterAction(SecureAction):
    def __init__(self, args: list[str]) -> None:
        self._args = args

    def get_action(self) -> str:
        return "enter"

    def allowed_for(self, user: SecureUser | None,
                    conditions: list[SecureCondition]) -> None:
        if user is None:
            raise SecureRoleUnauthorizedException(user)

        num = int(self._args[0])
        if num == 1:
            area_type = "school"
        elif num == 2:
            area_type = "room"
        elif num == 3:
            area_type = "cabin"
        else:
            area_type = "class"

        for role in user.roles:
            for row in ROLE_ACTIONS:
                if row[0] != role:
                    continue
                for perm in row[1:]:
                    if perm == "enter":
                        return
                    if perm == f"enter:{area_type}":
                        return
                    if perm == f"enter:{area_type}?":
                        return

        raise SecureRoleUnauthorizedException(user)


class EnterActionBuilder(SecureActionBuilder):
    def __init__(self) -> None:
        self._args: list[str] = []

    def with_args(self, args: list[str]) -> "EnterActionBuilder":
        self._args = args
        return self

    def build(self) -> SecureAction:
        return EnterAction(self._args)
