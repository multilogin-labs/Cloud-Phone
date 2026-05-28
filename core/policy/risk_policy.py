from dataclasses import dataclass


@dataclass(slots=True)
class RiskDecision:
    risk_level: str
    actions_per_minute: int


class RiskPolicyEngine:
    """Converts validator scores to runtime throttling policies."""

    def __init__(self, baseline_actions_per_minute: int = 42):
        self.baseline = baseline_actions_per_minute

    def decide(self, average_score: int) -> RiskDecision:
        if average_score >= 90:
            return RiskDecision(risk_level="LOW", actions_per_minute=self.baseline)
        if average_score >= 80:
            return RiskDecision(risk_level="MODERATE", actions_per_minute=max(8, int(self.baseline * 0.8)))
        return RiskDecision(risk_level="HIGH", actions_per_minute=max(6, int(self.baseline * 0.6)))
