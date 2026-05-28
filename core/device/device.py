import random
from dataclasses import dataclass, field
from typing import Any

from core.device.selector_engine import SelectorEngine
from core.device.selectors import Selector
from core.drivers.base import AbstractDriver
from core.human_driver import ElementBounds, HumanDriver
from core.telemetry.logger import SessionLogger
from core.utils.retry import retry_call
from core.utils.throttle import ActionThrottle


@dataclass(slots=True)
class Device:
    driver: AbstractDriver
    human: HumanDriver
    logger: SessionLogger | None = None
    throttle: ActionThrottle = field(default_factory=lambda: ActionThrottle(actions_per_minute=42))

    def connect(self) -> None:
        self.driver.connect()

    def close(self) -> None:
        self.driver.disconnect()

    def tap(self, selector: Selector) -> None:
        self.throttle.wait_for_slot()
        element = self._find_with_fallback(selector)
        bounds = self._extract_bounds(element)
        x, y = self.human.random_touch_point(bounds)
        retry_call(lambda: self.driver.tap(x=x, y=y))
        self._event("tap", {"selector": list(selector.ordered()), "point": [x, y]})

    def type_text(self, selector: Selector, text: str) -> None:
        self.throttle.wait_for_slot()
        _ = self._find_with_fallback(selector)
        interval = self.human.typing_interval(text)
        retry_call(lambda: self.driver.type_text(text=text, interval_seconds=interval))
        self._event("type_text", {"selector": list(selector.ordered()), "text_length": len(text)})

    def scroll(self, start: tuple[int, int], end: tuple[int, int], total_ms: int = 900) -> None:
        self.throttle.wait_for_slot()
        path = self.human.bezier_scroll_path(start=start, end=end)
        retry_call(lambda: self.driver.swipe_path(points=path, total_ms=total_ms))
        self._event("scroll_raw", {"start": list(start), "end": list(end), "total_ms": total_ms})

    def scroll_feed(self, direction: str = "down", total_ms: int | None = None) -> None:
        viewport = self.driver.get_viewport()
        start, end = self.human.feed_scroll_anchors(viewport=viewport, direction=direction)
        ms = total_ms if total_ms is not None else random.randint(900, 1500)
        self.scroll(start=start, end=end, total_ms=ms)

    @staticmethod
    def _extract_bounds(element: dict[str, Any]) -> ElementBounds:
        left, top, right, bottom = element.get("bounds", (100, 100, 400, 300))
        return ElementBounds(left=left, top=top, right=right, bottom=bottom)

    def _event(self, name: str, payload: dict[str, Any]) -> None:
        if self.logger:
            self.logger.event(name=name, payload=payload)

    def _find_with_fallback(self, selector: Selector) -> Any:
        last_error: Exception | None = None
        for candidate in SelectorEngine.fallback_chain(selector):
            try:
                element = retry_call(lambda: self.driver.find(candidate))
                self._event("selector_match", {"selector": list(candidate.ordered())})
                return element
            except Exception as exc:  # pragma: no cover - depends on real driver behavior
                last_error = exc
                self._event("selector_fallback", {"selector": list(candidate.ordered())})
        if last_error:
            raise last_error
        raise RuntimeError("Selector fallback resolution failed.")
