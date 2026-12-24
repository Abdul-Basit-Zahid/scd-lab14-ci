"""Composition root: the only place that knows which channels exist."""
import os

from notifications.dispatcher import NotificationDispatcher
from notifications.email_channel import EmailChannel
from notifications.push_channel import PushChannel
from notifications.sms_channel import SMSChannel
from notifications.whatsapp_channel import WhatsAppChannel


def build_dispatcher() -> NotificationDispatcher:
    return NotificationDispatcher([EmailChannel(), SMSChannel(), PushChannel(),
                                   WhatsAppChannel()])


def sender_name() -> str:
    return os.environ.get("CAMPUS_SENDER") or "Campus Events"


if __name__ == "__main__":
    dispatcher = build_dispatcher()
    message = f"{sender_name()}: Tech Fest starts at 10:00"
    for result in dispatcher.notify("student@campus.example", message):
        print(result)
