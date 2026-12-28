
class SecureHistoryItem:
    """Объект истории действия"""

    def __init__(self, username: str | None, action: str, result: str):
        self._username = username
        self._action = action
        self._result = result

    def __str__(self):
        return f'[{self._username or 'quest'}] {self._action}->{self._result}'
