from dataclasses import dataclass

import pytest

from flows.base.flow import BaseFlow, FlowContext
from flows.exceptions import FatalFlowError, RecoverableFlowError


@dataclass
class _DummyFlow(BaseFlow):
    device: object = None

    def run(self, context: FlowContext) -> dict:
        return {"ok": True}


def test_execute_step_retries_recoverable():
    flow = _DummyFlow(device=None)
    context = FlowContext(account_id="acc1")
    state = {"count": 0}

    def flaky():
        state["count"] += 1
        if state["count"] < 2:
            raise RuntimeError("temp")
        return "ok"

    result = flow.execute_step(context, step="flaky", action=flaky, retries=2)
    assert result == "ok"


def test_execute_step_raises_fatal():
    flow = _DummyFlow(device=None)
    context = FlowContext(account_id="acc2")

    with pytest.raises(FatalFlowError):
        flow.execute_step(context, step="fatal", action=lambda: (_ for _ in ()).throw(FatalFlowError("stop")))


def test_execute_step_raises_recoverable_after_retries():
    flow = _DummyFlow(device=None)
    context = FlowContext(account_id="acc3")

    with pytest.raises(RecoverableFlowError):
        flow.execute_step(context, step="recoverable", action=lambda: (_ for _ in ()).throw(RuntimeError("nope")), retries=1)
