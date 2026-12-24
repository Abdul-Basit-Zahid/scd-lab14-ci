from app import sender_name


def test_messages_have_a_sender():
    assert sender_name()
