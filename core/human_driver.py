import math
import random
from dataclasses import dataclass


@dataclass(slots=True)
class ElementBounds:
    left: int
    top: int
    right: int
    bottom: int

    @property
    def width(self) -> int:
        return max(1, self.right - self.left)

    @property
    def height(self) -> int:
        return max(1, self.bottom - self.top)


class HumanDriver:
    """Generates non-deterministic motion and typing profiles."""

    def __init__(self, seed: int | None = None):
        self._rng = random.Random(seed)

    def random_touch_point(self, bounds: ElementBounds) -> tuple[int, int]:
        # Heatmap: favor center without locking to exact midpoint.
        center_x = bounds.left + bounds.width / 2
        center_y = bounds.top + bounds.height / 2
        x = int(self._rng.gauss(center_x, bounds.width * 0.15))
        y = int(self._rng.gauss(center_y, bounds.height * 0.18))
        x = min(max(x, bounds.left + 2), bounds.right - 2)
        y = min(max(y, bounds.top + 2), bounds.bottom - 2)
        return x, y

    def typing_interval(self, text: str) -> float:
        length = max(len(text), 1)
        base = 0.06 if length < 20 else 0.045 if length < 80 else 0.032
        jitter = self._rng.uniform(0.005, 0.03)
        return base + jitter

    def bezier_scroll_path(
        self,
        start: tuple[int, int],
        end: tuple[int, int],
        steps: int = 24,
    ) -> list[tuple[int, int]]:
        sx, sy = start
        ex, ey = end
        c1 = (
            sx + self._rng.randint(-60, 60),
            sy + int((ey - sy) * 0.25) + self._rng.randint(-40, 40),
        )
        c2 = (
            ex + self._rng.randint(-60, 60),
            sy + int((ey - sy) * 0.75) + self._rng.randint(-40, 40),
        )

        points: list[tuple[int, int]] = []
        for i in range(steps + 1):
            t = i / steps
            x = int(
                (1 - t) ** 3 * sx
                + 3 * (1 - t) ** 2 * t * c1[0]
                + 3 * (1 - t) * t**2 * c2[0]
                + t**3 * ex
            )
            y = int(
                (1 - t) ** 3 * sy
                + 3 * (1 - t) ** 2 * t * c1[1]
                + 3 * (1 - t) * t**2 * c2[1]
                + t**3 * ey
            )
            micro_jitter = int(math.sin(t * math.pi) * self._rng.uniform(0, 3))
            points.append((x + micro_jitter, y))
        return points

    def feed_scroll_anchors(
        self,
        viewport: tuple[int, int],
        direction: str = "down",
    ) -> tuple[tuple[int, int], tuple[int, int]]:
        width, height = viewport
        base_x = int(width * self._rng.uniform(0.45, 0.55))
        start_y = int(height * self._rng.uniform(0.75, 0.88))
        end_y = int(height * self._rng.uniform(0.2, 0.35))
        if direction == "up":
            start_y, end_y = end_y, start_y
        return (base_x, start_y), (base_x + self._rng.randint(-20, 20), end_y)
