"""ANSI parsing and palette utilities."""

from __future__ import annotations

import re
from typing import Iterable, Mapping, Sequence

ESCAPE = "\u001b"
SGR_PATTERN = re.compile(r"\x1b\[([0-9;]*)m")
CONTROL_PATTERN = re.compile(r"\x1b\[[0-9;?]*[@A-Za-z]")

Palette = Mapping[int, Sequence[int]]


def strip_control_sequences(lines: Iterable[str]) -> list[str]:
    """Strip ANSI control codes from the provided lines."""
    return [CONTROL_PATTERN.sub("", line) for line in lines]


def apply_palette(text: str, palette: Palette) -> str:
    """Rewrite SGR colour codes to use 24-bit colours from the palette."""

    def repl(match: re.Match[str]) -> str:
        codes = match.group(1)
        if not codes:
            values = [0]
        else:
            values = [int(part) if part else 0 for part in codes.split(";")]

        translated: list[str] = []
        for code in values:
            if code in {0, 1, 2, 3, 4, 5, 7, 22, 23, 24, 25, 27}:
                translated.append(str(code))
                continue
            if 30 <= code <= 37:
                rgb = palette.get(code - 30)
                if rgb is not None:
                    translated.append(_to_24bit(rgb, foreground=True))
                continue
            if 90 <= code <= 97:
                rgb = palette.get(8 + code - 90)
                if rgb is not None:
                    translated.append(_to_24bit(rgb, foreground=True))
                continue
            if 40 <= code <= 47:
                rgb = palette.get(code - 40)
                if rgb is not None:
                    translated.append(_to_24bit(rgb, foreground=False))
                continue
            if 100 <= code <= 107:
                rgb = palette.get(8 + code - 100)
                if rgb is not None:
                    translated.append(_to_24bit(rgb, foreground=False))
                continue
            translated.append(str(code))

        if not translated:
            return "\x1b[0m"
        return "\x1b[" + ";".join(translated) + "m"

    return SGR_PATTERN.sub(repl, text)


def _to_24bit(rgb: Sequence[int], *, foreground: bool) -> str:
    r, g, b = rgb
    channel = "38" if foreground else "48"
    return f"{channel};2;{r};{g};{b}"

