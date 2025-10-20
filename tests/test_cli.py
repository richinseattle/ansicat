"""Minimal CLI coverage for ansicat."""

from pathlib import Path

from ansicat import cli


def test_list_palettes(capsys):
    exit_code = cli.main(["--list-palettes"])

    assert exit_code == 0
    output = capsys.readouterr().out.splitlines()
    assert "dos-vga (default)" in output
    assert "amiga-topaz" in output


def test_render_dos_palette(tmp_path, capsys):
    ansi_path = tmp_path / "sample.ans"
    ansi_path.write_text("\x1b[31mhi\x1b[0m", encoding="utf-8")

    exit_code = cli.main([str(ansi_path), "--palette", "dos-vga"])

    assert exit_code == 0
    out = capsys.readouterr().out
    assert "38;2;170;0;0" in out
    assert out.endswith("hi\x1b[0m\n")


def test_render_dark_gray(tmp_path, capsys):
    ansi_path = tmp_path / "dark.ans"
    ansi_path.write_text("\x1b[90mhi\x1b[0m", encoding="utf-8")

    exit_code = cli.main([str(ansi_path), "--palette", "dos-vga"])

    assert exit_code == 0
    out = capsys.readouterr().out
    assert "38;2;128;128;128" in out


def test_render_bold_black_as_bright(tmp_path, capsys):
    ansi_path = tmp_path / "bold.ans"
    ansi_path.write_text("\x1b[1;30mhi\x1b[0m", encoding="utf-8")

    exit_code = cli.main([str(ansi_path), "--palette", "dos-vga"])

    assert exit_code == 0
    out = capsys.readouterr().out
    assert "38;2;128;128;128" in out


def test_render_amiga_palette(tmp_path, capsys):
    ansi_path = tmp_path / "sample.ans"
    ansi_path.write_text("\x1b[34mhi\x1b[0m", encoding="utf-8")

    exit_code = cli.main([str(ansi_path), "--palette", "amiga-topaz"])

    assert exit_code == 0
    out = capsys.readouterr().out
    assert "38;2;51;102;204" in out
    assert out.endswith("hi\x1b[0m\n")


def test_read_cp437_file(tmp_path, capsys):
    ansi_path = tmp_path / "octo.ans"
    ansi_path.write_bytes(b"\x1b[36m\xb3\x1b[0m\r\n")

    exit_code = cli.main([str(ansi_path), "--palette", "dos-vga"])

    assert exit_code == 0
    out = capsys.readouterr().out
    assert "\u2502" in out  # CP437 0xB3 -> BOX DRAWINGS LIGHT VERTICAL
    assert "38;2;0;170;170" in out
