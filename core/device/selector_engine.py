from core.device.selectors import Selector


class SelectorEngine:
    """Builds fallback chain from a compound selector."""

    @staticmethod
    def fallback_chain(selector: Selector) -> list[Selector]:
        chain: list[Selector] = []
        if selector.id:
            chain.append(Selector(id=selector.id))
        if selector.accessibility_id:
            chain.append(Selector(accessibility_id=selector.accessibility_id))
        if selector.text:
            chain.append(Selector(text=selector.text))
        if selector.xpath:
            chain.append(Selector(xpath=selector.xpath))
        return chain or [selector]
