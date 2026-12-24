from .channel import NotificationChannel


class PushChannel(NotificationChannel):
    """Stand-in push notification channel: returns a receipt, sends nothing."""

    def send(self, recipient: str, message: str) -> str:
        return f"PUSH to {recipient}: {message}"
