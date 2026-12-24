from app import build_dispatcher
from notifications.channel import NotificationChannel
from notifications.dispatcher import NotificationDispatcher


class Recorder(NotificationChannel):
    def __init__(self):
        self.calls = []

    def send(self, recipient, message):
        self.calls.append((recipient, message))
        return "ok"


class Broken(NotificationChannel):
    def send(self, recipient, message):
        raise ConnectionError("provider down")


def test_every_registered_channel_receives_the_event():
    channels = [Recorder(), Recorder(), Recorder()]
    NotificationDispatcher(channels).notify("a@x.test", "hello")
    assert all(c.calls == [("a@x.test", "hello")] for c in channels)


def test_one_failing_channel_does_not_stop_the_others():
    last = Recorder()
    results = NotificationDispatcher([Broken(), last]).notify("a@x.test", "hello")
    assert [r.ok for r in results] == [False, True]
    assert results[0].detail == "provider down"
    assert last.calls


def test_no_channels_means_no_deliveries():
    assert NotificationDispatcher([]).notify("a@x.test", "hello") == []


def test_default_wiring_includes_the_three_required_channels():
    names = [r.channel for r in build_dispatcher().notify("a@x.test", "hi")]
    assert {"EmailChannel", "SMSChannel", "PushChannel"} <= set(names)
