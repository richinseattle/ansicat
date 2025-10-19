"""File loading helpers for ANSI art."""

from __future__ import annotations

from pathlib import Path

_FALLBACK_ENCODINGS = ("cp437", "utf-8")


def read_ansi_file(path: Path) -> str:
    """Load ANSI art, preferring CP437 encoding and normalising newlines."""
    data = path.read_bytes()
    for encoding in _FALLBACK_ENCODINGS:
        try:
            text = data.decode(encoding)
            break
        except UnicodeDecodeError:
            continue
    else:
        text = data.decode("utf-8", errors="replace")
    return text.replace("\r\n", "\n").replace("\r", "\n")
