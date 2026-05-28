from dataclasses import dataclass

from flows.registry import FlowRegistry


@dataclass
class _DummyDriver:
    pass


@dataclass
class _DummyHuman:
    pass


def _dummy_device():
    @dataclass
    class DummyDevice:
        driver: object
        human: object

    return DummyDevice(driver=_DummyDriver(), human=_DummyHuman())


def test_registry_creates_warmup_flow():
    flow = FlowRegistry.create("common.warmup", device=_dummy_device())
    assert flow.__class__.__name__ == "WarmupFlow"
