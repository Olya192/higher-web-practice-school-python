from src.condition.abc import AbstractSecureCondition
from src.area import SecureArea


class DirectorAbsentCondition(AbstractSecureCondition):
    """Условие: директора (Совы) нет в кабинете"""

    def __init__(self, cabin: SecureArea) -> None:
        self._cabin = cabin

    def check_safe(self) -> bool:
        for user in self._cabin.get_inside_users():
            if "CHIEF" in user.roles:
                return False
        return True
