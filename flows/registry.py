from core.adapters.mailbox.base import MailboxAdapter
from core.device.device import Device
from flows.base.flow import BaseFlow
from flows.common.warmup import WarmupFlow
from flows.tiktok.create_account import TikTokCreateAccountFlow


class FlowRegistry:
    _registry: dict[str, type[BaseFlow]] = {
        "common.warmup": WarmupFlow,
        "tiktok.create_account": TikTokCreateAccountFlow,
    }

    @classmethod
    def create(
        cls,
        flow_key: str,
        device: Device,
        mailbox_adapter: MailboxAdapter | None = None,
    ) -> BaseFlow:
        if flow_key not in cls._registry:
            supported = ", ".join(sorted(cls._registry))
            raise ValueError(f"Unknown flow '{flow_key}'. Supported: {supported}")
        flow_cls = cls._registry[flow_key]
        if flow_key == "tiktok.create_account":
            return flow_cls(device=device, mailbox_adapter=mailbox_adapter)
        return flow_cls(device=device)
