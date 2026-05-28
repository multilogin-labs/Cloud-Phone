import time
from dataclasses import dataclass, field


@dataclass(slots=True)
class ActionThrottle:
    actions_per_minute: int
    _window: list[float] = field(default_factory=list)

    def wait_for_slot(self) -> None:
        now = time.monotonic()
        self._window = [ts for ts in self._window if now - ts < 60.0]
        if len(self._window) >= self.actions_per_minute:
            sleep_for = 60.0 - (now - self._window[0])
            if sleep_for > 0:
                time.sleep(sleep_for)
            now = time.monotonic()
            self._window = [ts for ts in self._window if now - ts < 60.0]
        self._window.append(time.monotonic())

    def update_limit(self, actions_per_minute: int) -> None:
        self.actions_per_minute = max(1, int(actions_per_minute))
