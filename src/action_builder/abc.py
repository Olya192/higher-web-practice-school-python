from abc import ABC, abstractmethod
from src.action.abc import SecureAction


class SecureActionBuilder(ABC):
    @abstractmethod
    def build(self) -> SecureAction:
        raise NotImplementedError
