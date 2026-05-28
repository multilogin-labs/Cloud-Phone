from core.device.factory import DriverFactory
from core.drivers.multilogin_cloud_driver import MultiloginCloudDriver
from core.sdk.multilogin_client import MultiloginClient
from core.session_context import SessionContext


def test_factory_auto_selects_appium():
    client = MultiloginClient("https://api.multilogin.com", "token")
    provider = MultiloginCloudDriver(client)
    factory = DriverFactory(provider_bootstrap=provider, profile_id="profile-1")
    ctx = SessionContext(session_id="s1", driver_mode="auto")
    driver = factory.create(ctx)
    assert driver.__class__.__name__ == "AppiumDriver"
