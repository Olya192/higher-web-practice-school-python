from src.action.abc import SecureAction
from src.condition.abc import SecureCondition
from src.exceptions import SecureNoUserException, SecureException
from src.user import SecureUser
from src.database import USERS, PASSWORDS


class LoginAction(SecureAction):
    def get_action(self) -> str:
        return 'auth'

    def allowed_for(self, user: SecureUser | None,
                    conditions: list[SecureCondition]):
        return super().allowed_for(user, conditions)

    @staticmethod
    def authenticate(login: str, password: str) -> str:
        if login not in USERS:
            raise SecureNoUserException(f'Unknown user: {login}')
        idx = USERS.index(login)
        if PASSWORDS[idx] != password:
            raise SecureException("Wrong password")
        return login
