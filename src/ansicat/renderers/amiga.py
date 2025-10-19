"""Amiga palette renderer."""

from __future__ import annotations

from typing import Mapping, Sequence

from ansicat.utils import ansi

_AMIGA_TOPAZ: Mapping[int, Sequence[int]] = {
    0: (0, 0, 0),
    1: (51, 102, 204),
    2: (0, 187, 85),
    3: (102, 204, 204),
    4: (221, 68, 68),
    5: (204, 102, 204),
    6: (221, 153, 68),
    7: (221, 221, 221),
    8: (68, 68, 68),
    9: (119, 153, 238),
    10: (102, 238, 136),
    11: (153, 238, 238),
    12: (238, 136, 136),
    13: (238, 153, 238),
    14: (238, 221, 153),
    15: (255, 255, 255),
}

_PALETTES: dict[str, Mapping[int, Sequence[int]]] = {
    "amiga-topaz": _AMIGA_TOPAZ,
}

DEFAULT = "amiga-topaz"
PALETTES = frozenset(_PALETTES.keys())


def render(content: str, palette: str | None = None) -> str:
    """Apply the requested Amiga palette to the ANSI content."""
    palette_name = palette or DEFAULT
    mapping = _PALETTES.get(palette_name)
    if mapping is None:
        raise ValueError(f"Unknown Amiga palette '{palette_name}'")
    return ansi.apply_palette(content, mapping)


def available_palettes() -> set[str]:
    return set(PALETTES)

