from typing import Any

from core.device.selectors import Selector
from core.drivers.base import AbstractDriver


class ADBDriver(AbstractDriver):
    """Adapter for ADB-over-air interactions."""

    def __init__(self, serial: str):
        self.serial = serial
        self._connected = False

    def connect(self) -> None:
        self._connected = True

    def disconnect(self) -> None:
        self._connected = False

    def healthcheck(self) -> bool:
        return self._connected and bool(self.serial)

    def find(self, selector: Selector) -> dict[str, Any]:
        return {"selector": list(selector.ordered()), "bounds": (60, 150, 880, 540)}

    def tap(self, x: int, y: int) -> None:
        _ = (x, y)

    def type_text(self, text: str, interval_seconds: float) -> None:
        _ = (text, interval_seconds)

    def swipe_path(self, points: list[tuple[int, int]], total_ms: int) -> None:
        _ = (points, total_ms)

    def get_viewport(self) -> tuple[int, int]:
        return 1080, 1920
