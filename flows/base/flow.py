from collections.abc import Callable
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any

from core.device.device import Device
from core.utils.retry import retry_call
from flows.state.store import FlowStateStore
from flows.exceptions import FatalFlowError, RecoverableFlowError


@dataclass(slots=True)
class FlowContext:
    account_id: str
    payload: dict[str, Any] = field(default_factory=dict)


class BaseFlow(ABC):
    def __init__(self, device: Device):
        self.device = device

    @abstractmethod
    def run(self, context: FlowContext) -> dict[str, Any]:
        ...

    def checkpoint(self, context: FlowContext, step: str, status: str, data: dict[str, Any] | None = None) -> None:
        store = FlowStateStore(flow_name=self.__class__.__name__, account_id=context.account_id)
        store.write(step=step, status=status, data=data or {})

    def execute_step(
        self,
        context: FlowContext,
        step: str,
        action: Callable[[], Any],
        retries: int = 2,
    ) -> Any:
        self.checkpoint(context, step=step, status="running")

        def guarded() -> Any:
            try:
                return action()
            except FatalFlowError:
                raise
            except Exception as exc:
                raise RecoverableFlowError(str(exc)) from exc

        try:
            result = retry_call(guarded, attempts=retries + 1, allowed_exceptions=(RecoverableFlowError,))
            self.checkpoint(context, step=step, status="completed")
            return result
        except FatalFlowError as exc:
            self.checkpoint(context, step=step, status="failed", data={"error": str(exc), "fatal": True})
            raise
        except RecoverableFlowError as exc:
            self.checkpoint(context, step=step, status="failed", data={"error": str(exc), "fatal": False})
            raise
