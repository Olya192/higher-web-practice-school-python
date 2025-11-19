class SecureRole:
    """Роль пользователя"""

    def __init__(self, name: str) -> None:
        """
        Инициализация роли

        :param name: Имя роли.
        """
        self._name = name

    @property
    def name(self) -> str:
        """Свойство для доступа к имени роли"""
        return self._name
