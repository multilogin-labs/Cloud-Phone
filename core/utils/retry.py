import time
from collections.abc import Callable
from typing import TypeVar

T = TypeVar("T")


def retry_call(
    fn: Callable[[], T],
    attempts: int = 3,
    backoff_seconds: float = 0.4,
    allowed_exceptions: tuple[type[Exception], ...] = (Exception,),
) -> T:
    last_error: Exception | None = None
    for attempt in range(1, attempts + 1):
        try:
            return fn()
        except allowed_exceptions as exc:
            last_error = exc
            if attempt == attempts:
                break
            time.sleep(backoff_seconds * attempt)
    if last_error is None:
        raise RuntimeError("retry_call failed without an exception")
    raise last_error
