# Repository Guidelines

## Project Structure & Module Organization
- Keep runtime code inside `src/ansicat/` using the src-layout; expose the CLI entry point through `src/ansicat/__main__.py`.
- Group platform-specific renderers under `src/ansicat/renderers/` (e.g., `dos.py`, `amiga.py`) and share decoding helpers via `src/ansicat/utils/`.
- Store sample ANSI art and palettes in `assets/`, and avoid committing binaries larger than 1 MB.
- Mirror package structure in `tests/` so each module has a matching `test_*.py` file and fixtures live in `tests/fixtures/`.

## Build, Test, and Development Commands
- `source .venv/bin/activate` — activate the Python 3.13 virtualenv shipped with the repo.
- `pip install -e .[dev]` — install the package and development tooling once `pyproject.toml` is updated; keep extras synced with tooling changes.
- `python -m ansicat examples/cat.ans` — run the CLI locally against sample art to verify rendering.
- `pytest -q` — execute the unit and regression suite; ensure the run stays under a minute.

## Coding Style & Naming Conventions
- Follow PEP 8 with 4-space indentation; prefer descriptive, lowercase module names (`ansi_reader.py`).
- Use snake_case for functions and variables, PascalCase for classes, and ALL_CAPS for constants; reserve CLI flags for kebab-case (`--font-path`).
- Run `ruff check src tests` and `ruff format` before pushing; adjust configuration in `pyproject.toml` when style exceptions are needed.
- Document public APIs with concise docstrings that state decoding assumptions (palette, code page, animation timing).

## Testing Guidelines
- Write pytest-based tests in `tests/` with filenames `test_<module>.py` and function names `test_<behavior>`.
- Keep golden ANSI samples in `tests/fixtures/` and trim them below 20 KB; note source and expected palette in fixture docstrings.
- Maintain ≥90% branch coverage for parsers and renderers; add integration cases for new CLI flags.
- Run `pytest --maxfail=1 --cov=ansicat --cov-report=term-missing` before requesting review and include coverage deltas in the PR body.

## Commit & Pull Request Guidelines
- Adopt Conventional Commit prefixes (`feat:`, `fix:`, `refactor:`) with imperative summaries; append issue IDs or `Refs #123` when relevant.
- Rebase branches onto `main` before opening a PR and squash noisy work-in-progress commits.
- PR descriptions should outline the change, attach ASCII/ANSI screenshots when rendering output shifts, and paste the latest `pytest`/`ruff` results.
- Request review only after the CLI help text (`python -m ansicat --help`) reflects new flags and documentation is updated.
