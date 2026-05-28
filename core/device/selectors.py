from dataclasses import dataclass
from typing import Iterable


@dataclass(slots=True)
class Selector:
    id: str | None = None
    xpath: str | None = None
    accessibility_id: str | None = None
    text: str | None = None

    def ordered(self) -> Iterable[tuple[str, str]]:
        if self.id:
            yield ("id", self.id)
        if self.accessibility_id:
            yield ("accessibility_id", self.accessibility_id)
        if self.text:
            yield ("text", self.text)
        if self.xpath:
            yield ("xpath", self.xpath)
