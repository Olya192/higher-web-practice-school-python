from abc import ABC, abstractmethod

from src.exceptions import RuntimeSecureException


class SecureCondition(ABC):
    """Интерфейс для условий проверки действий"""

    @abstractmethod
    def check(self) -> bool:
        """
        Проверка условия.

        :return: True если условие удовлетворяется, иначе False.
        """
        raise NotImplementedError


class AbstractSecureCondition(SecureCondition):
    """Абстрактное условие для действия"""

    def check(self) -> bool:
        """
        Проверка с отлавливанием ошибки и прокидыванием кастомной.

        :return: True если условие удовлетворяется, иначе False.
        :raises RuntimeSecureException: При любой ошибке.
        """
        try:
            return self.check_safe()
        except Exception as e:
            raise RuntimeSecureException(e)

    @abstractmethod
    def check_safe(self) -> bool:
        """
        Настоящая проверка условия.

        :return: True если условие удовлетворяется, иначе False.
        """
        raise NotImplementedError
