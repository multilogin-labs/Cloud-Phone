from core.device.selector_engine import SelectorEngine
from core.device.selectors import Selector


def test_selector_fallback_chain_order():
    selector = Selector(id="a", accessibility_id="b", text="c", xpath="//x")
    chain = SelectorEngine.fallback_chain(selector)
    assert [list(s.ordered())[0][0] for s in chain] == ["id", "accessibility_id", "text", "xpath"]
