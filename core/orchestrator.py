import os
from pathlib import Path
from typing import Any

from core.config_loader import deep_merge, load_yaml
from core.device.device import Device
from core.device.factory import DriverFactory
from core.drivers.multilogin_cloud_driver import MultiloginCloudDriver
from core.human_driver import HumanDriver
from core.policy.risk_policy import RiskPolicyEngine
from core.sdk.multilogin_client import MultiloginClient
from core.session_context import SessionContext
from core.telemetry.logger import SessionLogger
from core.utils.throttle import ActionThrottle
from validator.runner import ValidationRunner


class Orchestrator:
    """Bootstraps a polymorphic device session from yaml config."""

    def __init__(self, config_path: str = "config/default.yml"):
        self.config_path = Path(config_path)
        self.config = self._load_config()

    def create_device(self, session_id: str) -> Device:
        ctx = SessionContext(
            session_id=session_id,
            provider=self.config.get("provider", "multilogin"),
            driver_mode=self.config.get("driver_mode", "auto"),
            behavior_profile=self.config.get("behavior_profile", "balanced"),
            capabilities=self.config.get("multilogin", {}),
        )
        client = self._build_client(self.config["multilogin"])
        provider_bootstrap = MultiloginCloudDriver(client=client)
        factory = DriverFactory(provider_bootstrap=provider_bootstrap, profile_id=self.config["multilogin"]["profile_id"])
        driver = factory.create(ctx)
        human = self._build_human_driver()
        logger = SessionLogger(session_id=session_id)
        actions_per_minute = int(self.config.get("safety", {}).get("actions_per_minute", 42))
        throttle = ActionThrottle(actions_per_minute=actions_per_minute)
        device = Device(driver=driver, human=human, logger=logger, throttle=throttle)
        device.connect()
        return device

    def create_adaptive_device(self, session_id: str) -> Device:
        device = self.create_device(session_id=session_id)
        baseline = int(self.config.get("safety", {}).get("actions_per_minute", 42))
        policy = RiskPolicyEngine(baseline_actions_per_minute=baseline)
        runner = ValidationRunner()
        results, _ = runner.run_session(session_id=f"{session_id}_preflight")
        decision = policy.decide(average_score=runner.average_score(results))
        device.throttle.update_limit(decision.actions_per_minute)
        if device.logger:
            device.logger.event(
                name="risk_policy_applied",
                payload={"risk_level": decision.risk_level, "actions_per_minute": decision.actions_per_minute},
            )
        return device

    def _build_client(self, provider_cfg: dict[str, Any]) -> MultiloginClient:
        token = os.getenv(provider_cfg["api_token_env"], "")
        return MultiloginClient(
            api_base_url=provider_cfg["api_base_url"],
            api_token=token,
        )

    def _load_config(self) -> dict[str, Any]:
        base = load_yaml(self.config_path)
        env_name = os.getenv("CLOUD_PHONE_ENV", "dev")
        env_overlay = load_yaml(Path("config/environments") / f"{env_name}.yml")
        merged = deep_merge(base, env_overlay)

        behavior_name = merged.get("behavior_profile", "balanced")
        behavior_overlay = load_yaml(Path("config/behavior_profiles") / f"{behavior_name}.yml")
        return deep_merge(merged, {"behavior": behavior_overlay})

    def _build_human_driver(self) -> HumanDriver:
        behavior = self.config.get("behavior", {})
        typing_cfg = behavior.get("typing", {})
        scroll_cfg = behavior.get("scroll", {})
        touch_cfg = behavior.get("touch", {})
        return HumanDriver(
            typing_min_interval=float(typing_cfg.get("min_interval", 0.04)),
            typing_max_interval=float(typing_cfg.get("max_interval", 0.12)),
            scroll_min_duration_ms=int(scroll_cfg.get("min_duration_ms", 900)),
            scroll_max_duration_ms=int(scroll_cfg.get("max_duration_ms", 1400)),
            touch_center_bias=float(touch_cfg.get("center_bias", 0.6)),
        )
