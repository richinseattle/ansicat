"""Command-line interface helpers for ansicat."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable, Set

from .renderers import amiga, dos
from .utils import read_ansi_file


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ansicat",
        description="Render ANSI art within the terminal using DOS or Amiga palettes.",
    )
    parser.add_argument(
        "path",
        type=Path,
        nargs="?",
        help="Path to the ANSI art file to display",
    )
    parser.add_argument(
        "--palette",
        choices=sorted(_available_palettes()),
        default=dos.DEFAULT,
        help="Colour palette to use when mapping escape codes",
    )
    parser.add_argument(
        "--list-palettes",
        action="store_true",
        help="Show supported palettes and exit",
    )
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.list_palettes:
        for name in sorted(_available_palettes()):
            default_marker = " (default)" if name == dos.DEFAULT else ""
            print(f"{name}{default_marker}")
        return 0

    if args.path is None:
        parser.error("path is required unless --list-palettes is supplied")

    content = read_ansi_file(args.path)
    rendered = _render_text(content, palette=args.palette)
    print(rendered)
    return 0


def _available_palettes() -> Set[str]:
    return dos.available_palettes() | amiga.available_palettes()


def _render_text(content: str, palette: str) -> str:
    if palette in dos.available_palettes():
        return dos.render(content, palette=palette)
    if palette in amiga.available_palettes():
        return amiga.render(content, palette=palette)
    raise ValueError(f"Unknown palette '{palette}'")

