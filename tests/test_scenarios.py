"""Positive, negative and boundary scenarios for notify() (Lab 13)."""
import pytest

from app import build_dispatcher

SENT = [
    ("P1", "student@campus.example", "Tech Fest starts at 10:00"),
    ("P2", "+923001234567", "Seminar moved to Hall B"),
    ("B1", "a", "x"),
    ("B2", "student@campus.example", "x" * 10_000),
    ("B3", "not-an-address", "Format is left to each channel"),
]
REJECTED = [
    ("N1", "", "hello", "recipient"),
    ("N2", "student@campus.example", "", "message"),
    ("N3", None, "hello", "recipient"),
    ("N4", "student@campus.example", 42, "message"),
    ("B4", "   ", "hello", "recipient"),
    ("B5", "student@campus.example", "\n\t", "message"),
]


@pytest.mark.parametrize("case, recipient, message", SENT, ids=[c[0] for c in SENT])
def test_sent_on_every_channel(case, recipient, message):
    results = build_dispatcher().notify(recipient, message)
    assert [r.ok for r in results] == [True] * 4


@pytest.mark.parametrize("case, recipient, message, field", REJECTED,
                         ids=[c[0] for c in REJECTED])
def test_rejected_before_sending(case, recipient, message, field):
    with pytest.raises(ValueError, match=field):
        build_dispatcher().notify(recipient, message)
