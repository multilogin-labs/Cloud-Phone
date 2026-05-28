from pathlib import Path

from validator.checks import DeviceIntegrityCheck, PixelScanCheck, SafetyNetCheck
from validator.checks.base_check import CheckResult
from validator.report.stealth_report_builder import StealthReportBuilder


class ValidationRunner:
    def __init__(self, report_builder: StealthReportBuilder | None = None):
        self.report_builder = report_builder or StealthReportBuilder()
        self.checks = [PixelScanCheck(), SafetyNetCheck(), DeviceIntegrityCheck()]

    def run_session(self, session_id: str) -> tuple[list[CheckResult], Path]:
        results = [check.run() for check in self.checks]
        report = self.report_builder.build(session_id=session_id, results=results)
        return results, report

    @staticmethod
    def average_score(results: list[CheckResult]) -> int:
        return int(sum(result.score for result in results) / max(1, len(results)))
