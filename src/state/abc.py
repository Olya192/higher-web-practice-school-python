from abc import ABC, abstractmethod

from src.area import SecureArea
from src.history import SecureHistoryItem
from src.user import SecureUser


class SecureState(ABC):
    """Интерфейс для проверки состояния"""

    @abstractmethod
    def get_area_list(self) -> list[SecureArea]:
        """
        Получение списка всех областей.

        :return: Список всех областей.
        """
        raise NotImplementedError

    @abstractmethod
    def get_action_history(self) -> list[SecureHistoryItem]:
        """
        Получение списка с историей действий.

        :return: Список с историей действий.
        """
        raise NotImplementedError

    @abstractmethod
    def do_action(self, user: SecureUser | None, action: str, args: list[str]) -> str | None:
        """
        Выполнение действия.

        :param user: Пользователь или None - если он не залогинен.
        :param action: Строка действия.
        :param args: Аргументы действия.
        :return: Имя пользователя, который прошел проверку и выполнил действие.
        """
        raise NotImplementedError

    @abstractmethod
    def get_logged_in_users(self) -> set[SecureUser]:
        """
        Получение списка всех залогиненых пользователей.

        :return: Множество пользователей, вошедших в систему.
        """
        raise NotImplementedError
