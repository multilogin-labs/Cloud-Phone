from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class SessionContext:
    session_id: str
    provider: str = "multilogin"
    driver_mode: str = "auto"
    behavior_profile: str = "balanced"
    capabilities: dict[str, Any] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)
