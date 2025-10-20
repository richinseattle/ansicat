"""DOS palette renderer."""

from __future__ import annotations

from typing import Mapping, Sequence

from ansicat.utils import ansi

_DOS_VGA: Mapping[int, Sequence[int]] = {
    0: (0, 0, 0),            # black
    1: (170, 0, 0),          # red
    2: (0, 170, 0),          # green
    3: (170, 85, 0),         # yellow/brown
    4: (0, 0, 170),          # blue
    5: (170, 0, 170),        # magenta
    6: (0, 170, 170),        # cyan
    7: (192, 192, 192),      # light gray
    8: (128, 128, 128),      # dark gray
    9: (255, 85, 85),        # bright red
    10: (85, 255, 85),       # bright green
    11: (255, 255, 85),      # bright yellow
    12: (85, 85, 255),       # bright blue
    13: (255, 85, 255),      # bright magenta
    14: (85, 255, 255),      # bright cyan
    15: (255, 255, 255),     # white
}

_PALETTES: dict[str, Mapping[int, Sequence[int]]] = {
    "dos-vga": _DOS_VGA,
}

DEFAULT = "dos-vga"
PALETTES = frozenset(_PALETTES.keys())


def render(content: str, palette: str | None = None) -> str:
    """Apply the requested DOS palette to the ANSI content."""
    palette_name = palette or DEFAULT
    mapping = _PALETTES.get(palette_name)
    if mapping is None:
        raise ValueError(f"Unknown DOS palette '{palette_name}'")
    return ansi.apply_palette(content, mapping)


def available_palettes() -> set[str]:
    return set(PALETTES)

