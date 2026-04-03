#!/usr/bin/env python3

from __future__ import annotations

from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
ASSETS_ROOT = ROOT / "docs" / "iocoder-docs" / "assets"


def decode_relative_path(path: Path) -> Path:
    parts = [unquote(part) for part in path.parts]
    return Path(*parts)


def main() -> int:
    files = sorted([p for p in ASSETS_ROOT.rglob("*") if p.is_file()], key=lambda p: len(p.parts))
    moved = 0
    for src in files:
        rel = src.relative_to(ASSETS_ROOT)
        decoded_rel = decode_relative_path(rel)
        dst = ASSETS_ROOT / decoded_rel
        if dst == src:
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            src.unlink()
        else:
            src.rename(dst)
        moved += 1

    # Clean up empty encoded directories after moving files.
    dirs = sorted([p for p in ASSETS_ROOT.rglob("*") if p.is_dir()], key=lambda p: len(p.parts), reverse=True)
    for directory in dirs:
        try:
            directory.rmdir()
        except OSError:
            pass

    print(f"Decoded asset paths for {moved} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
