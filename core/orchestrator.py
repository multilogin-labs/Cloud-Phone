import os
from pathlib import Path
from typing import Any

import yaml

from core.device.device import Device
from core.device.factory import DriverFactory
from core.drivers.multilogin_cloud_driver import MultiloginCloudDriver
from core.human_driver import HumanDriver
from core.sdk.multilogin_client import MultiloginClient
from core.session_context import SessionContext
from core.telemetry.logger import SessionLogger
from core.utils.throttle import ActionThrottle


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
        human = HumanDriver()
        logger = SessionLogger(session_id=session_id)
        actions_per_minute = int(self.config.get("safety", {}).get("actions_per_minute", 42))
        throttle = ActionThrottle(actions_per_minute=actions_per_minute)
        device = Device(driver=driver, human=human, logger=logger, throttle=throttle)
        device.connect()
        return device

    def _build_client(self, provider_cfg: dict[str, Any]) -> MultiloginClient:
        token = os.getenv(provider_cfg["api_token_env"], "")
        return MultiloginClient(
            api_base_url=provider_cfg["api_base_url"],
            api_token=token,
        )

    def _load_config(self) -> dict[str, Any]:
        with self.config_path.open("r", encoding="utf-8") as f:
            return yaml.safe_load(f)
