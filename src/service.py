from src.action_builder.watch_action_builder import WatchActionBuilder
from src.action_builder.enter_action_builder import EnterActionBuilder
from src.action.abc import SecureAction
from src.action.login_action import LoginAction
from src.action.noop_action import NoopAction
from src.action_builder.abc import SecureActionBuilder
from src.action_builder.static_builder import StaticActionBuilder
from src.condition.abc import SecureCondition
from src.condition.user_logged import UserLoggedCondition


class SecureService:
    """Сервис для работы с действиями"""

    def __init__(self) -> None:
        """Инициализация сервиса"""

        self._secure_actions: dict[str, SecureAction] = {}
        self._secure_actions_builders: dict[str, SecureActionBuilder] = {}

        self._secure_actions['A'] = LoginAction()
        self._secure_actions['X'] = NoopAction('exit')
        self._secure_actions['Q'] = NoopAction('logout')
        self._secure_actions['H'] = NoopAction('history')
        self._secure_actions['L'] = NoopAction('leave')

        self._secure_actions_builders['E'] = EnterActionBuilder()
        self._secure_actions_builders['J'] = WatchActionBuilder()

    def check_action(self, action: SecureAction, conditions: list[SecureCondition]) -> None:
        """
        Проверка разрешений для действия.

        :param action: действия для проверки.
        :param conditions: список условий для действия.
        """
        user = None

        for condition in conditions:
            if isinstance(condition, UserLoggedCondition):
                user = condition.user

        action.allowed_for(user, conditions)

    def build_action(self, action: str) -> SecureActionBuilder:
        """
        Сборка действия.

        :param action: Строка действия.
        :return: Подходящий билдер для действия.
        """
        static_action = self._secure_actions.get(action)
        if static_action:
            return StaticActionBuilder(static_action)
        else:
            return self._secure_actions_builders[action]
