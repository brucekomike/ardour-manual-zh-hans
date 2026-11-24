#!/usr/bin/env python3
"""Add shared theme assets and reference material to converted manual pages."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <converted-docs-source>", file=sys.stderr)
        return 2

    source = Path(sys.argv[1]).resolve()
    repository = Path(__file__).resolve().parents[1]
    shared_source = repository / "docs" / "source"

    for name in ("_static", "_templates", "reference"):
        shutil.copytree(shared_source / name, source / name, dirs_exist_ok=True)

    index = source / "index.md"
    text = index.read_text(encoding="utf-8")
    marker = "reference/index.md"
    if marker not in text:
        text = text.rstrip() + (
            "\n\n## Pro Audio Reference and Translation Resources\n\n"
            "```{toctree}\n:maxdepth: 2\n\n"
            "/reference/index.md\n```\n"
        )
        index.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
