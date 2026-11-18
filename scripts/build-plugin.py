#!/usr/bin/env python3
"""Build a Linux-safe WordPress plugin ZIP.

The archive always uses POSIX separators, rejects unsafe paths, and nests every
entry under ``blaze-widgets-for-elementor/``. Templates are excluded from the
normal source scan because they are local authoring files, then explicitly
added here so the shipped carousel remains importable.
"""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path
from typing import Iterable

PLUGIN_SLUG = "blaze-widgets-for-elementor"
REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT = REPO_ROOT / "dist" / f"{PLUGIN_SLUG}.zip"

TOP_LEVEL_FILES = (
    "blaze-widgets-for-elementor.php",
    "uninstall.php",
    "README.md",
    "LICENSE",
    "RELEASE-NOTES.md",
)

REQUIRED_TOP_LEVEL_FILES = (
    "blaze-widgets-for-elementor.php",
    "uninstall.php",
    "README.md",
)

INCLUDED_DIRECTORIES = (
    "assets",
    "includes",
    "languages",
    "widgets",
)

# templates/ is ignored by Git and is not scanned wholesale. Each shipped
# template must be listed explicitly so local experiments never leak into a
# release package.
EXPLICIT_TEMPLATES = (
    "templates/blaze-image-carousel.json",
    "templates/blaze-flipbox.json",
)

EXCLUDED_NAMES = {
    ".DS_Store",
    "Thumbs.db",
    "__pycache__",
}

EXCLUDED_SUFFIXES = {
    ".log",
    ".pyc",
    ".pyo",
}


def validate_archive_name(name: str) -> None:
    """Raise when a ZIP entry is not a safe POSIX relative path."""
    if not name:
        raise ValueError("empty archive entry")
    if "\\" in name:
        raise ValueError(f"backslash in archive entry: {name!r}")
    if name.startswith("/"):
        raise ValueError(f"absolute archive entry: {name!r}")
    if re.match(r"^[A-Za-z]:", name):
        raise ValueError(f"drive-qualified archive entry: {name!r}")

    parts = name.split("/")
    if any(part in ("", ".", "..") for part in parts):
        raise ValueError(f"unsafe archive entry: {name!r}")
    if any(re.match(r"^[A-Za-z]:$", part) for part in parts):
        raise ValueError(f"drive component in archive entry: {name!r}")


def is_excluded(path: Path) -> bool:
    if path.name in EXCLUDED_NAMES:
        return True
    return path.suffix.lower() in EXCLUDED_SUFFIXES


def iter_directory_files(directory: Path) -> Iterable[Path]:
    if not directory.is_dir():
        return
    for path in sorted(directory.rglob("*")):
        if path.is_file() and not is_excluded(path):
            yield path


def collect_files() -> dict[str, Path]:
    """Return {posix_relative_path: absolute_path} for the release."""
    files: dict[str, Path] = {}

    def add(path: Path) -> None:
        relative = path.relative_to(REPO_ROOT).as_posix()
        validate_archive_name(relative)
        files.setdefault(relative, path)

    missing = []
    for name in TOP_LEVEL_FILES:
        path = REPO_ROOT / name
        if path.is_file():
            add(path)
        elif name in REQUIRED_TOP_LEVEL_FILES:
            missing.append(name)

    if missing:
        raise FileNotFoundError("Missing required plugin files: " + ", ".join(missing))

    for directory_name in INCLUDED_DIRECTORIES:
        for path in iter_directory_files(REPO_ROOT / directory_name):
            add(path)

    for template in EXPLICIT_TEMPLATES:
        path = REPO_ROOT / template
        if not path.is_file():
            raise FileNotFoundError(f"Missing explicit template: {template}")
        add(path)

    return files


def build_archive(output: Path, files: dict[str, Path]) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_suffix(output.suffix + ".tmp")

    try:
        with zipfile.ZipFile(
            temporary,
            "w",
            compression=zipfile.ZIP_DEFLATED,
            compresslevel=9,
        ) as archive:
            for relative in sorted(files):
                source = files[relative]
                archive_name = f"{PLUGIN_SLUG}/{relative}"
                validate_archive_name(archive_name)
                if not archive_name.startswith(f"{PLUGIN_SLUG}/"):
                    raise ValueError(f"archive entry is outside the plugin root: {archive_name!r}")

                info = zipfile.ZipInfo(archive_name, date_time=(2020, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.create_system = 3  # Unix, so unzip honours the file mode.
                info.external_attr = 0o644 << 16
                archive.writestr(info, source.read_bytes())

        with zipfile.ZipFile(temporary, "r") as archive:
            names = archive.namelist()
            if len(names) != len(files):
                raise ValueError("Archive entry count does not match source file count.")
            if len(names) != len(set(names)):
                raise ValueError("Archive contains duplicate entries.")
            for name in names:
                validate_archive_name(name)
                if not name.startswith(f"{PLUGIN_SLUG}/"):
                    raise ValueError(f"Archive entry is outside the plugin root: {name!r}")

        temporary.replace(output)
    finally:
        if temporary.exists():
            temporary.unlink()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build the Blaze Widgets plugin ZIP.")
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Output archive path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args(argv)

    files = collect_files()
    build_archive(args.output.resolve(), files)

    print(f"Built {args.output} with {len(files)} files.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (FileNotFoundError, ValueError) as error:
        print(f"Build failed: {error}", file=sys.stderr)
        raise SystemExit(1)
