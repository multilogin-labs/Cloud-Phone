from core.policy.risk_policy import RiskPolicyEngine


def test_risk_policy_reduces_limits_when_score_drops():
    engine = RiskPolicyEngine(baseline_actions_per_minute=40)
    low = engine.decide(average_score=93)
    moderate = engine.decide(average_score=84)
    high = engine.decide(average_score=70)
    assert low.actions_per_minute == 40
    assert moderate.actions_per_minute < low.actions_per_minute
    assert high.actions_per_minute < moderate.actions_per_minute
