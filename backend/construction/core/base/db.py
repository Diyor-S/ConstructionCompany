from abc import ABC, abstractmethod
from typing import ContextManager, Any


class BaseDatabase(ABC):
    @abstractmethod
    def connect(self) -> ContextManager[Any]:
        ...
