from typing import Any

from core.device.selectors import Selector
from core.drivers.base import AbstractDriver


class AppiumDriver(AbstractDriver):
    """Adapter for Appium WebDriver behavior."""

    def __init__(self, endpoint: str, capabilities: dict[str, Any]):
        self.endpoint = endpoint
        self.capabilities = capabilities
        self._connected = False

    def connect(self) -> None:
        self._connected = True

    def disconnect(self) -> None:
        self._connected = False

    def healthcheck(self) -> bool:
        return self._connected and bool(self.endpoint)

    def find(self, selector: Selector) -> dict[str, Any]:
        return {"selector": list(selector.ordered()), "bounds": (80, 120, 900, 420)}

    def tap(self, x: int, y: int) -> None:
        _ = (x, y)

    def type_text(self, text: str, interval_seconds: float) -> None:
        _ = (text, interval_seconds)

    def swipe_path(self, points: list[tuple[int, int]], total_ms: int) -> None:
        _ = (points, total_ms)

    def get_viewport(self) -> tuple[int, int]:
        width = int(self.capabilities.get("viewportWidth", 1080))
        height = int(self.capabilities.get("viewportHeight", 1920))
        return width, height
