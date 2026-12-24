from .channel import NotificationChannel


class WhatsAppChannel(NotificationChannel):
    """Stand-in WhatsApp message channel: returns a receipt, sends nothing."""

    def send(self, recipient: str, message: str) -> str:
        return f"WHATSAPP to {recipient}: {message}"
