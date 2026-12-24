from .channel import NotificationChannel


class SMSChannel(NotificationChannel):
    """Stand-in SMS channel: returns a receipt, sends nothing."""

    def send(self, recipient: str, message: str) -> str:
        return f"SMS to {recipient}: {message}"
