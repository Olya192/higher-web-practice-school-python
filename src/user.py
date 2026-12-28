from src.database import USERS, PASSWORDS, USER_ICONS, USER_ROLES


class SecureUser:
    """Класс пользователя"""

    def __init__(self, username: str) -> None:
        self._username = username

    @property
    def username(self) -> str:
        return self._username

    @property
    def icon(self) -> str:
        return USER_ICONS.get(self._username, "❓")

    @property
    def roles(self) -> list[str]:
        idx = USERS.index(self._username)
        return USER_ROLES[idx]

    @property
    def password(self) -> str:
        idx = USERS.index(self._username)
        return PASSWORDS[idx]

    def __hash__(self) -> int:
        return hash(self._username)

    def __eq__(self, other: object) -> bool:
        return isinstance(other, SecureUser) and self._username == other._username

    def __str__(self) -> str:
        return f'{self.icon}{self._username}'
