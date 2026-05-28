from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(slots=True)
class CheckResult:
    name: str
    category: str
    passed: bool
    score: int
    details: str


class BaseCheck(ABC):
    @abstractmethod
    def run(self) -> CheckResult:
        ...
