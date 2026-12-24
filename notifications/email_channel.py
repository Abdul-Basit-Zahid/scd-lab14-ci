from .channel import NotificationChannel


class EmailChannel(NotificationChannel):
    """Stand-in email channel: returns a receipt, sends nothing."""

    def send(self, recipient: str, message: str) -> str:
        return f"EMAIL to {recipient}: {message}"
