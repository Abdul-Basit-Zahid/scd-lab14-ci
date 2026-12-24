from app import sender_name


def test_default_sender_when_variable_is_missing(monkeypatch):
    monkeypatch.delenv("CAMPUS_SENDER", raising=False)
    assert sender_name() == "Campus Events"


def test_variable_overrides_the_default(monkeypatch):
    monkeypatch.setenv("CAMPUS_SENDER", "SE Society")
    assert sender_name() == "SE Society"
