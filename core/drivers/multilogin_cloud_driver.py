from dataclasses import dataclass

from core.exceptions import ProviderBootstrapError
from core.sdk.multilogin_client import ConnectionBundle, MultiloginClient


@dataclass(slots=True)
class MultiloginBootstrap:
    bundle: ConnectionBundle


class MultiloginCloudDriver:
    """Provider bootstrap orchestrator, not an interaction driver."""

    def __init__(self, client: MultiloginClient):
        self.client = client

    def start(self, profile_id: str, session_id: str) -> MultiloginBootstrap:
        bundle = self.client.start_cloud_phone(profile_id=profile_id, session_id=session_id)
        if not bundle.appium_endpoint and not bundle.adb_serial:
            raise ProviderBootstrapError("No appium or adb connection returned by provider.")
        return MultiloginBootstrap(bundle=bundle)

    def stop(self, session_id: str) -> None:
        self.client.stop_cloud_phone(session_id=session_id)
