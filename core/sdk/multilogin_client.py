from dataclasses import dataclass


@dataclass(slots=True)
class ConnectionBundle:
    appium_endpoint: str | None
    adb_serial: str | None
    capabilities: dict


class MultiloginClient:
    """Minimal SDK wrapper abstraction for Multilogin API."""

    def __init__(self, api_base_url: str, api_token: str):
        self.api_base_url = api_base_url
        self.api_token = api_token

    def start_cloud_phone(self, profile_id: str, session_id: str) -> ConnectionBundle:
        _ = (profile_id, session_id)
        return ConnectionBundle(
            appium_endpoint="http://127.0.0.1:4723/wd/hub",
            adb_serial="127.0.0.1:5555",
            capabilities={"platformName": "Android", "deviceName": "CloudPhone"},
        )

    def stop_cloud_phone(self, session_id: str) -> None:
        _ = session_id
