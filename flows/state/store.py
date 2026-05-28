import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


class FlowStateStore:
    def __init__(self, flow_name: str, account_id: str, output_dir: str = "flows/state"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.path = self.output_dir / f"{flow_name}_{account_id}.json"

    def write(self, step: str, status: str, data: dict[str, Any] | None = None) -> None:
        payload = {
            "step": step,
            "status": status,
            "updated_at": datetime.now(UTC).isoformat(),
            "data": data or {},
        }
        self.path.write_text(json.dumps(payload, ensure_ascii=True, indent=2), encoding="utf-8")

    def read(self) -> dict[str, Any] | None:
        if not self.path.exists():
            return None
        return json.loads(self.path.read_text(encoding="utf-8"))
