"""Composition root: the only place that knows which channels exist."""
from notifications.dispatcher import NotificationDispatcher
from notifications.email_channel import EmailChannel
from notifications.push_channel import PushChannel
from notifications.sms_channel import SMSChannel
from notifications.whatsapp_channel import WhatsAppChannel


def build_dispatcher() -> NotificationDispatcher:
    """Create a dispatcher with the four channels this application uses.

    Returns:
        A NotificationDispatcher that tries email, SMS, push and WhatsApp.
    """
    return NotificationDispatcher([EmailChannel(), SMSChannel(), PushChannel(),
                                   WhatsAppChannel()])


if __name__ == "__main__":
    dispatcher = build_dispatcher()
    for result in dispatcher.notify("student@campus.example",
                                    "Tech Fest starts at 10:00"):
        print(result)
