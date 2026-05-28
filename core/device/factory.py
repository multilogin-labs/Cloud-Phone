from dataclasses import dataclass

from core.drivers.adb_driver import ADBDriver
from core.drivers.appium_driver import AppiumDriver
from core.drivers.base import AbstractDriver
from core.drivers.multilogin_cloud_driver import MultiloginCloudDriver
from core.exceptions import DriverResolutionError
from core.session_context import SessionContext


@dataclass(slots=True)
class DriverFactory:
    provider_bootstrap: MultiloginCloudDriver
    profile_id: str

    def create(self, ctx: SessionContext) -> AbstractDriver:
        bootstrap = self.provider_bootstrap.start(profile_id=self.profile_id, session_id=ctx.session_id)
        bundle = bootstrap.bundle
        mode = ctx.driver_mode.lower()

        if mode == "appium":
            if not bundle.appium_endpoint:
                raise DriverResolutionError("Appium mode requested but endpoint missing.")
            return AppiumDriver(bundle.appium_endpoint, bundle.capabilities)

        if mode == "adb":
            if not bundle.adb_serial:
                raise DriverResolutionError("ADB mode requested but serial missing.")
            return ADBDriver(bundle.adb_serial)

        if mode == "auto":
            if bundle.appium_endpoint:
                return AppiumDriver(bundle.appium_endpoint, bundle.capabilities)
            if bundle.adb_serial:
                return ADBDriver(bundle.adb_serial)
            raise DriverResolutionError("Auto mode failed to find a compatible driver.")

        raise DriverResolutionError(f"Unsupported driver_mode='{ctx.driver_mode}'.")
