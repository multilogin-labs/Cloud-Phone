import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


class SessionLogger:
    def __init__(self, session_id: str, output_dir: str = "logs"):
        self.session_id = session_id
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.file_path = self.output_dir / f"{session_id}.jsonl"

    def event(self, name: str, payload: dict[str, Any] | None = None) -> None:
        row = {
            "ts": datetime.now(UTC).isoformat(),
            "session_id": self.session_id,
            "event": name,
            "payload": payload or {},
        }
        with self.file_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=True) + "\n")
