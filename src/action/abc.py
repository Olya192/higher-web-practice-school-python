from abc import ABC, abstractmethod

from src.condition.abc import SecureCondition
from src.user import SecureUser


class SecureAction(ABC):
    """Интерфейс для экшенов"""

    @abstractmethod
    def get_action(self) -> str:
        """Метод для получения наименования экшена"""
        raise NotImplementedError

    @abstractmethod
    def allowed_for(self, user: SecureUser | None,
                    conditions: list[SecureCondition]) -> None:
        """
        Метод для проверки разрешено ли действие пользователю.

        :param user: Пользователь или None, если он не авторизован.
        :param conditions: Список условий для разрешения совершения действия.
        """
        raise NotImplementedError
