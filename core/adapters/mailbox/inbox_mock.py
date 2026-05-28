from core.adapters.mailbox.base import MailboxAdapter


class InboxMockAdapter(MailboxAdapter):
    """Mock adapter for local tests and dry-runs."""

    def fetch_otp(self, email: str, timeout_seconds: int = 90) -> str:
        _ = (email, timeout_seconds)
        return "123456"
