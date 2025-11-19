
class SecureException(Exception):
    """Базовое исключение"""
    pass


class SecureNoUserException(SecureException):
    """Исключение когда пользователь не найден"""
    pass


class RuntimeSecureException(SecureException):
    """Исключение для рантаймовых ошибок"""
    def __init__(self, message=None, cause=None):
        super().__init__(message)
        self.cause = cause


class SecureRoleUnauthorizedException(SecureException):
    """Исключение при попытке несанкционированного действия"""
    def __init__(self, user):
        self.user = user
        super().__init__(f"User {user.username} is not authorized")


class SecureConditionViolatedException(SecureException):
    """Исключение для нарушения условий действия"""
    def __init__(self, condition):
        self.condition = condition
        super().__init__(f"Condition violated: {condition}")
