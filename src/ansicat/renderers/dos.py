"""DOS palette renderer."""

from __future__ import annotations

from typing import Mapping, Sequence

from ansicat.utils import ansi

_DOS_VGA: Mapping[int, Sequence[int]] = {
    0: (0, 0, 0),
    1: (0, 0, 170),
    2: (0, 170, 0),
    3: (0, 170, 170),
    4: (170, 0, 0),
    5: (170, 0, 170),
    6: (170, 85, 0),
    7: (170, 170, 170),
    8: (85, 85, 85),
    9: (85, 85, 255),
    10: (85, 255, 85),
    11: (85, 255, 255),
    12: (255, 85, 85),
    13: (255, 85, 255),
    14: (255, 255, 85),
    15: (255, 255, 255),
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

