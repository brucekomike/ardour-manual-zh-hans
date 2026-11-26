#!/usr/bin/env python3
"""Run the manual converter against the checked-out upstream branch."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import html5lib


def main() -> int:
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <converterv2.py> <manual-branch>", file=sys.stderr)
        return 2

    # Avoid mutating the tracked converter submodule's __pycache__ entry.
    sys.dont_write_bytecode = True
    converter_path = Path(sys.argv[1]).resolve()
    branch = sys.argv[2]
    spec = importlib.util.spec_from_file_location("ardour_manual_converter", converter_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load converter: {converter_path}")
    converter = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(converter)
    converter.RAW_IMAGE_BASE_URL = (
        f"https://raw.githubusercontent.com/Ardour/manual/refs/heads/{branch}/source/images/"
    )

    # Some older upstream pages have malformed nested lists or unclosed tags.
    # Normalize HTML fragments before Pandoc parses them.
    original_sanitizer = converter.sanitize_html_for_pandoc

    def normalize_html_fragment(text: str) -> str:
        fragment = html5lib.parseFragment(
            original_sanitizer(text), namespaceHTMLElements=False
        )
        return html5lib.serialize(
            fragment, tree="etree", omit_optional_tags=False, quote_attr_values="always"
        )

    converter.sanitize_html_for_pandoc = normalize_html_fragment
    converter.main()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
