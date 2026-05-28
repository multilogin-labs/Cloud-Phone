class CloudPhoneError(Exception):
    """Base exception for cloud-phone orchestration errors."""


class DriverResolutionError(CloudPhoneError):
    """Raised when a valid driver cannot be selected."""


class ProviderBootstrapError(CloudPhoneError):
    """Raised when cloud provider bootstrap fails."""
