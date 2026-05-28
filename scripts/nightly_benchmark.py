import json
from datetime import UTC, datetime
from pathlib import Path

from validator.runner import ValidationRunner


def run_benchmark(sessions_per_profile: int = 3) -> dict:
    profiles = ["conservative", "balanced", "aggressive"]
    runner = ValidationRunner()
    results: dict[str, dict] = {}

    for profile in profiles:
        scores: list[int] = []
        for idx in range(sessions_per_profile):
            session_id = f"nightly_{profile}_{idx}"
            check_results, _ = runner.run_session(session_id=session_id)
            avg = int(sum(r.score for r in check_results) / max(1, len(check_results)))
            scores.append(avg)
        results[profile] = {
            "avg_score": int(sum(scores) / len(scores)),
            "min_score": min(scores),
            "max_score": max(scores),
            "sessions": sessions_per_profile,
        }

    return {
        "generated_at": datetime.now(UTC).isoformat(),
        "profiles": results,
    }


def main() -> None:
    payload = run_benchmark()
    output_dir = Path("docs/generated")
    output_dir.mkdir(parents=True, exist_ok=True)
    output = output_dir / "nightly_benchmark.json"
    output.write_text(json.dumps(payload, ensure_ascii=True, indent=2), encoding="utf-8")
    print(f"Nightly benchmark written: {output}")


if __name__ == "__main__":
    main()
