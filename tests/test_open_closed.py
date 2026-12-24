"""Fails if any frozen file is edited, renamed or deleted.

app.py is deliberately NOT frozen: it is the composition root, where a new
channel has to be registered.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = json.loads((ROOT / "tests" / "frozen_files.json").read_text())


def digest(path: Path) -> str:
    # normalise line endings so a Windows checkout does not raise a false alarm
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def test_existing_files_were_not_touched():
    changed = [name for name, expected in BASELINE.items()
               if not (ROOT / name).is_file() or digest(ROOT / name) != expected]
    assert changed == [], f"Frozen files modified: {changed}"
