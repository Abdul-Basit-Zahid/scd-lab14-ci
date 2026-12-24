# Campus notification system: CI demo

Sends one event to email, SMS, push and WhatsApp stand-in channels (nothing is really sent).

    python -m pip install -r requirements.txt
    python -m pytest
    python app.py

GitHub Actions runs the tests on every push, then builds the container and checks
that it does not run as root. `Dockerfile.draft` is an unedited AI draft kept for
comparison (it does not build: its Python 3.9 is too old for the pinned pytest).
Use `Dockerfile`.
