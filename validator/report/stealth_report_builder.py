from datetime import UTC, datetime
from pathlib import Path

from validator.checks.base_check import CheckResult


class StealthReportBuilder:
    def __init__(self, output_dir: str = "validator/outputs"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def build(self, session_id: str, results: list[CheckResult]) -> Path:
        average_score = int(sum(result.score for result in results) / max(len(results), 1))
        outcome = "PASS" if all(result.passed for result in results) else "WARN"
        risk_level = self._risk_level(average_score=average_score)
        timestamp = datetime.now(UTC).isoformat()
        rows = "\n".join(
            f"<tr><td>{r.name}</td><td>{r.category}</td><td>{'PASS' if r.passed else 'WARN'}</td><td>{r.score}</td><td>{r.details}</td></tr>"
            for r in results
        )
        recommendations = self._recommendations(results)
        reco_list = "".join(f"<li>{item}</li>" for item in recommendations)
        html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Stealth Report - {session_id}</title>
  <style>
    body {{ font-family: Inter, Arial, sans-serif; margin: 2rem; color: #0f172a; }}
    .hero {{ border: 1px solid #cbd5e1; border-radius: 12px; padding: 1rem; }}
    .badge {{ display: inline-block; padding: .2rem .6rem; border-radius: 999px; background: #dbeafe; }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 1rem; }}
    th, td {{ border: 1px solid #e2e8f0; padding: .5rem; text-align: left; }}
    th {{ background: #f8fafc; }}
  </style>
</head>
<body>
  <section class="hero">
    <h1>Cloud Phone Stealth Report</h1>
    <p><strong>Session:</strong> {session_id}</p>
    <p><strong>Generated:</strong> {timestamp}</p>
    <p><strong>Outcome:</strong> <span class="badge">{outcome}</span> | <strong>Average score:</strong> {average_score}/100 | <strong>Risk:</strong> {risk_level}</p>
  </section>
  <section aria-label="Validation matrix">
    <h2>Validation Matrix</h2>
    <table>
      <thead><tr><th>Check</th><th>Category</th><th>Status</th><th>Score</th><th>Details</th></tr></thead>
      <tbody>{rows}</tbody>
    </table>
  </section>
  <section aria-label="Recommendations">
    <h2>Recommendations</h2>
    <ul>{reco_list}</ul>
  </section>
</body>
</html>
"""
        output_file = self.output_dir / f"stealth_report_{session_id}.html"
        output_file.write_text(html, encoding="utf-8")
        return output_file

    @staticmethod
    def _risk_level(average_score: int) -> str:
        if average_score >= 90:
            return "LOW"
        if average_score >= 80:
            return "MODERATE"
        return "HIGH"

    @staticmethod
    def _recommendations(results: list[CheckResult]) -> list[str]:
        if all(r.passed for r in results):
            return [
                "Maintain current behavior profile and session jitter strategy.",
                "Rotate warmup templates every 24 hours to preserve entropy.",
            ]
        return [
            "Increase warmup duration before account creation.",
            "Align locale-timezone-language fingerprints to network geolocation.",
            "Reduce actions-per-minute and insert random cool-down windows.",
        ]
