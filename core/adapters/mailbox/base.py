from abc import ABC, abstractmethod


class MailboxAdapter(ABC):
    @abstractmethod
    def fetch_otp(self, email: str, timeout_seconds: int = 90) -> str:
        ...
