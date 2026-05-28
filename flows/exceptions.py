class FlowError(Exception):
    """Base flow-level exception."""


class RecoverableFlowError(FlowError):
    """A retriable failure for a single step."""


class FatalFlowError(FlowError):
    """A non-retriable failure requiring flow halt."""
