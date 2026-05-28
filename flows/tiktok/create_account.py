import random
import string
import time

from core.adapters.mailbox.base import MailboxAdapter
from core.adapters.mailbox.inbox_mock import InboxMockAdapter
from core.device.selectors import Selector
from flows.base.flow import BaseFlow, FlowContext
from flows.exceptions import FatalFlowError


class TikTokCreateAccountFlow(BaseFlow):
    def __init__(self, device, mailbox_adapter: MailboxAdapter | None = None):
        super().__init__(device)
        self.mailbox_adapter = mailbox_adapter or InboxMockAdapter()

    def run(self, context: FlowContext) -> dict:
        self.checkpoint(context, step="create_account_start", status="running")
        email = context.payload["email"]
        password = context.payload["password"]

        self.execute_step(
            context,
            step="open_signup",
            action=lambda: self._open_signup_form(),
            retries=2,
        )
        self.execute_step(
            context,
            step="submit_credentials",
            action=lambda: self._submit_credentials(email=email, password=password),
            retries=2,
        )
        otp = self.execute_step(
            context,
            step="resolve_otp",
            action=lambda: self._resolve_email_otp(context, email=email),
            retries=3,
        )
        self.execute_step(
            context,
            step="verify_otp",
            action=lambda: self._verify_otp(otp),
            retries=2,
        )
        bio = self.execute_step(
            context,
            step="set_profile_bio",
            action=lambda: self._set_profile_bio(context),
            retries=2,
        )

        result = {
            "status": "created",
            "email": email,
            "bio": bio,
            "otp_source": context.payload.get("otp_source", "inbox_api"),
        }
        self.checkpoint(context, step="create_account_done", status="completed", data=result)
        return result

    def _human_pre_interaction_scroll(self, seconds: int) -> None:
        end_at = time.time() + seconds
        while time.time() < end_at:
            self.device.scroll_feed(direction="down", total_ms=random.randint(900, 1400))

    def _resolve_email_otp(self, context: FlowContext, email: str) -> str:
        if "otp_code" in context.payload:
            return str(context.payload["otp_code"])
        otp = self.mailbox_adapter.fetch_otp(email=email, timeout_seconds=90)
        if not otp:
            raise FatalFlowError("OTP resolution returned empty code.")
        return otp

    def _generate_bio(self, context: FlowContext) -> str:
        niche = random.choice(context.payload.get("niches", ["fitness", "fashion", "tech", "food"]))
        suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=4))
        return f"{niche} daily drops | {suffix}"

    def _open_signup_form(self) -> None:
        self.device.tap(Selector(accessibility_id="tiktok_signup_entry"))
        self._human_pre_interaction_scroll(seconds=10)
        self.device.tap(Selector(accessibility_id="signup_with_email"))

    def _submit_credentials(self, email: str, password: str) -> None:
        self.device.type_text(Selector(id="email_input"), email)
        self.device.type_text(Selector(id="password_input"), password)
        self.device.tap(Selector(accessibility_id="submit_signup"))

    def _verify_otp(self, otp: str) -> None:
        self.device.type_text(Selector(id="otp_input"), otp)
        self.device.tap(Selector(accessibility_id="verify_otp"))

    def _set_profile_bio(self, context: FlowContext) -> str:
        bio = self._generate_bio(context)
        self.device.tap(Selector(accessibility_id="edit_profile"))
        self.device.type_text(Selector(id="bio_input"), bio)
        self.device.tap(Selector(accessibility_id="save_profile"))
        return bio
