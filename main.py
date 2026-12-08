"""Emit one office-life joke into /output/entry.txt for the judge."""

import os
from pathlib import Path

LINE = (
    "Our daily standup has run so long that the intern hired to take "
    "notes now leads it — and her first item was asking whatever "
    "happened to the project we were standing up for."
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    emit()
