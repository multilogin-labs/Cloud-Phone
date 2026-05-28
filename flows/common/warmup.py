from random import choice

from core.device.selectors import Selector
from flows.base.flow import BaseFlow, FlowContext


class WarmupFlow(BaseFlow):
    """Generic warmup: 5 post views, 2 comments, 1 keyword search."""

    def run(self, context: FlowContext) -> dict:
        self.checkpoint(context, step="warmup_start", status="running")
        keywords = context.payload.get("keywords", ["lifestyle", "music", "travel"])
        selected_keyword = choice(keywords)

        self.execute_step(
            context,
            step="warmup_feed_scroll",
            action=lambda: self._view_posts(5),
            retries=1,
        )

        self.execute_step(
            context,
            step="warmup_comments",
            action=lambda: self._leave_comments(2),
            retries=1,
        )

        self.execute_step(
            context,
            step="warmup_search",
            action=lambda: self._search_keyword(selected_keyword),
            retries=1,
        )
        result = {"status": "ok", "selected_keyword": selected_keyword}
        self.checkpoint(context, step="warmup_done", status="completed", data=result)
        return result

    def _view_posts(self, count: int) -> None:
        for _ in range(count):
            self.device.scroll_feed(direction="down")

    def _leave_comments(self, count: int) -> None:
        for idx in range(count):
            self.device.tap(Selector(accessibility_id="comment_button"))
            self.device.type_text(Selector(id="comment_input"), f"Great post #{idx + 1}")
            self.device.tap(Selector(accessibility_id="send_comment"))

    def _search_keyword(self, keyword: str) -> None:
        self.device.tap(Selector(accessibility_id="search_tab"))
        self.device.type_text(Selector(id="search_input"), keyword)
        self.device.tap(Selector(accessibility_id="submit_search"))
