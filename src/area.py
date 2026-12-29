from src.user import SecureUser


class SecureArea:
    """Область для действий"""

    def __init__(self, area_type: str, name: str) -> None:
        self._area_type = area_type
        self._name = name
        self._inside_users: set[SecureUser] = set()

    @property
    def area_type(self) -> str:
        return self._area_type

    @property
    def name(self) -> str:
        return self._name

    def get_inside_users(self) -> set[SecureUser]:
        return self._inside_users

    def enter(self, user: SecureUser) -> None:
        self._inside_users.add(user)

    def leave(self, user: SecureUser) -> None:
        self._inside_users.discard(user)

    def __str__(self) -> str:
        return f'{self._area_type}:{self.name}'
