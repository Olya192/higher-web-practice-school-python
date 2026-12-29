from src.condition.abc import AbstractSecureCondition
from src.user import SecureUser


class UserLoggedCondition(AbstractSecureCondition):
    """Условие: пользователь вошёл в систему"""

    def __init__(self, user: SecureUser | None):
        self.user = user

    def check_safe(self) -> bool:
        return self.user is not None
