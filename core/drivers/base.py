from abc import ABC, abstractmethod
from typing import Any

from core.device.selectors import Selector


class AbstractDriver(ABC):
    """Unified contract for Appium/ADB-like drivers."""

    @abstractmethod
    def connect(self) -> None:
        ...

    @abstractmethod
    def disconnect(self) -> None:
        ...

    @abstractmethod
    def healthcheck(self) -> bool:
        ...

    @abstractmethod
    def find(self, selector: Selector) -> Any:
        ...

    @abstractmethod
    def tap(self, x: int, y: int) -> None:
        ...

    @abstractmethod
    def type_text(self, text: str, interval_seconds: float) -> None:
        ...

    @abstractmethod
    def swipe_path(self, points: list[tuple[int, int]], total_ms: int) -> None:
        ...

    @abstractmethod
    def get_viewport(self) -> tuple[int, int]:
        """Return (width, height) for viewport-aware interactions."""
        ...
