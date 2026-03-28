from abc import ABC, abstractmethod
from typing import Any


class BaseCalculator(ABC):
    name: str
    description: str

    @abstractmethod
    def calculate(self, **kwargs) -> dict[str, Any]:
        pass

    def validate_inputs(self, **kwargs) -> None:
        pass
