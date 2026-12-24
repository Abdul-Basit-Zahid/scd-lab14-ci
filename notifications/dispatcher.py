import logging
from collections.abc import Iterable
from dataclasses import dataclass

from .channel import NotificationChannel

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class DeliveryResult:
    """What happened when one channel was asked to send.

    Attributes:
        channel: Name of the channel.
        ok: True if send() returned, False if it raised.
        detail: The receipt on success, or the error message on failure.
    """

    channel: str
    ok: bool
    detail: str


class NotificationDispatcher:
    """Sends one event to every channel it was given.

    It never names a concrete channel. A failure in one channel is recorded
    and the remaining channels still receive the notification.
    """

    def __init__(self, channels: Iterable[NotificationChannel]):
        """Remember the channels to send through.

        Args:
            channels: The channels, in the order they should be tried.

        Raises:
            TypeError: if an item is not a NotificationChannel.
        """
        # Copy now: a generator would be used up by the first notify() call
        # and every later call would silently send nothing.
        self._channels = list(channels)
        # Fail before anything is sent, not halfway through a notify() call.
        for channel in self._channels:
            if not isinstance(channel, NotificationChannel):
                raise TypeError(f"not a NotificationChannel: {channel!r}")

    def notify(self, recipient: str, message: str) -> list[DeliveryResult]:
        """Send one message through every channel, one after another.

        Args:
            recipient: Non-blank text, passed unchanged to each channel.
            message: Non-blank text, passed unchanged to each channel.

        Returns:
            One DeliveryResult per channel, in the order the channels were
            given. An empty list if there are no channels.

        Raises:
            ValueError: if recipient or message is not a string or is blank.
                Nothing is sent in that case.

        An Exception raised by a channel is not passed on to the caller. It
        is logged and becomes a result with ok=False, so check ok on every
        result. Failures are not retried. KeyboardInterrupt and SystemExit
        are not caught.
        """
        for field, value in (("recipient", recipient), ("message", message)):
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field} must be a non-blank string")
        results = []
        for channel in self._channels:
            try:
                receipt = channel.send(recipient, message)
                results.append(DeliveryResult(channel.name, True, receipt))
            except Exception as error:  # isolate one provider from the others
                # The recipient and message are left out of the log on purpose.
                reason = type(error).__name__
                logger.warning("%s failed: %s", channel.name, reason)
                detail = str(error) or reason
                results.append(DeliveryResult(channel.name, False, detail))
        return results
