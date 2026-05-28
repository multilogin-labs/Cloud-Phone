from random import choice

from core.device.selectors import Selector
from flows.base.flow import BaseFlow, FlowContext


class WarmupFlow(BaseFlow):
    """Generic warmup: 5 post views, 2 comments, 1 keyword search."""

    def run(self, context: FlowContext) -> dict:
        self.checkpoint(context, step="warmup_start", status="running")
        keywords = context.payload.get("keywords", ["lifestyle", "music", "travel"])
        selected_keyword = choice(keywords)

        for _ in range(5):
            self.device.scroll_feed(direction="down")

        for idx in range(2):
            self.device.tap(Selector(accessibility_id="comment_button"))
            self.device.type_text(Selector(id="comment_input"), f"Great post #{idx + 1}")
            self.device.tap(Selector(accessibility_id="send_comment"))

        self.device.tap(Selector(accessibility_id="search_tab"))
        self.device.type_text(Selector(id="search_input"), selected_keyword)
        self.device.tap(Selector(accessibility_id="submit_search"))
        result = {"status": "ok", "selected_keyword": selected_keyword}
        self.checkpoint(context, step="warmup_done", status="completed", data=result)
        return result
