"""Every behaviour the new docstrings claim is checked here."""
import pytest

from notifications.channel import NotificationChannel
from notifications.dispatcher import NotificationDispatcher
from notifications.email_channel import EmailChannel
from notifications.sms_channel import SMSChannel


class Raises(NotificationChannel):
    def __init__(self, error):
        self.error = error

    def send(self, recipient, message):
        raise self.error


class ReturnsErrorText(NotificationChannel):
    def send(self, recipient, message):
        return "ERROR: provider down"


def test_only_raising_marks_a_channel_as_failed():
    result, = NotificationDispatcher([ReturnsErrorText()]).notify("a", "m")
    assert result.ok is True


def test_channel_exception_does_not_reach_the_caller():
    dispatcher = NotificationDispatcher([Raises(ValueError("bad number"))])
    result, = dispatcher.notify("a", "m")
    assert (result.ok, result.detail) == (False, "bad number")


@pytest.mark.parametrize("error", [KeyboardInterrupt, SystemExit])
def test_interrupts_are_not_swallowed(error):
    with pytest.raises(error):
        NotificationDispatcher([Raises(error())]).notify("a", "m")


def test_a_non_channel_is_rejected_before_anything_is_sent():
    with pytest.raises(TypeError):
        NotificationDispatcher([EmailChannel(), object()])


def test_a_generator_of_channels_still_works_the_second_time():
    dispatcher = NotificationDispatcher(c for c in [EmailChannel(), SMSChannel()])
    assert len(dispatcher.notify("a", "m")) == 2
    assert len(dispatcher.notify("a", "m")) == 2


def test_results_keep_channel_order():
    results = NotificationDispatcher([SMSChannel(), EmailChannel()]).notify("a", "m")
    assert [r.channel for r in results] == ["SMSChannel", "EmailChannel"]
