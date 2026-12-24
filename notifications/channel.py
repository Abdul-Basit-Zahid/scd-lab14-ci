from abc import ABC, abstractmethod


class NotificationChannel(ABC):
    """Base class for one way of delivering a message (email, SMS and so on).

    A new channel subclasses this and implements send(). Nothing else in the
    package has to change; it only has to be added to app.build_dispatcher().
    """

    @property
    def name(self) -> str:
        """The class name, used to label this channel in delivery results."""
        return type(self).__name__

    @abstractmethod
    def send(self, recipient: str, message: str) -> str:
        """Deliver the message and return a short delivery receipt.

        Args:
            recipient: Address of the person to notify. It is passed through
                unchanged; the channel decides what a valid address looks like.
            message: Text to deliver.

        Returns:
            A short human-readable receipt.

        Raises:
            Exception: if delivery fails. Raise, do not return an error
                string: the dispatcher marks a channel as failed only when
                send() raises.
        """
