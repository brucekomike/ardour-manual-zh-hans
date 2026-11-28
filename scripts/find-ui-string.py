#!/usr/bin/env python3
"""Find Ardour UI gettext messages and show catalog/source/manual locations."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

import polib


ROOT = Path(__file__).resolve().parents[1]
CATALOGS = (
    "gtk2_ardour/po/zh.po",
    "gtk2_ardour/appdata/po/zh.po",
    "libs/ardour/po/zh.po",
    "libs/gtkmm2ext/po/zh.po",
    "libs/tk/ytk/po/zh.po",
)


def default_source() -> Path:
    configured = os.environ.get("ARDOUR_SOURCE_DIR")
    if configured:
        return Path(configured).expanduser().resolve()
    return (ROOT.parent / "ardour-custom-build-ci" / "ardour").resolve()


def matching(entry: polib.POEntry, query: str, exact: bool) -> bool:
    fields = [entry.msgid, entry.msgid_plural, entry.msgstr, *entry.msgstr_plural.values()]
    fields.extend((entry.msgctxt, entry.comment, entry.tcomment))
    needle = query.casefold()
    if exact:
        return any(value.casefold() == needle for value in fields if value)
    return any(needle in value.casefold() for value in fields if value)


def source_snippet(source: Path, package_root: str, filename: str, line_number: int) -> str | None:
    source_file = (source / package_root / filename).resolve()
    if not source_file.is_file():
        source_file = (source / filename).resolve()
    try:
        source_file.relative_to(source)
        lines = source_file.read_text(encoding="utf-8", errors="replace").splitlines()
    except (OSError, ValueError):
        return None
    if not 1 <= line_number <= len(lines):
        return None
    return lines[line_number - 1].strip()


def manual_matches(query: str, limit: int, exact: bool) -> list[tuple[str, int, str]]:
    found = []
    docs = ROOT / "docs" / "source"
    needle = query.casefold()
    word_match = re.compile(rf"(?<!\w){re.escape(query)}(?!\w)", re.IGNORECASE) if exact else None
    for path in sorted((*docs.rglob("*.md"), *docs.rglob("*.rst"))):
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        for line_number, line in enumerate(lines, 1):
            matched = word_match.search(line) if word_match else needle in line.casefold()
            if matched:
                found.append((path.relative_to(docs).as_posix(), line_number, line.strip()))
                if len(found) >= limit:
                    return found
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="English UI text or existing Chinese msgstr")
    parser.add_argument("--source", type=Path, default=default_source(), help="Ardour source checkout")
    parser.add_argument("--exact", action="store_true", help="require a whole-field match")
    parser.add_argument("--limit", type=int, default=30, help="maximum catalog results (default: 30)")
    parser.add_argument("--no-manual", action="store_true", help="skip searching manual Markdown/RST")
    args = parser.parse_args()

    source = args.source.expanduser().resolve()
    if args.limit < 1:
        parser.error("--limit must be positive")

    missing = [relative for relative in CATALOGS if not (source / relative).is_file()]
    if missing:
        parser.error(
            f"Ardour source/catalogs not found under {source}; missing: {', '.join(missing)}. "
            "Pass --source or set ARDOUR_SOURCE_DIR."
        )

    results = []
    for relative in CATALOGS:
        catalog = polib.pofile(str(source / relative), check_for_duplicates=False)
        package_root = str(Path(relative).parent.parent)
        for entry in catalog:
            if matching(entry, args.query, args.exact):
                results.append((relative, package_root, entry))
                if len(results) >= args.limit:
                    break
        if len(results) >= args.limit:
            break

    if results:
        print(f"UI catalog matches for {args.query!r} ({len(results)} shown):")
        for relative, package_root, entry in results:
            print(f"\n[{relative}] {entry.msgid!r}")
            if entry.msgctxt:
                print(f"  context: {entry.msgctxt}")
            translation = entry.msgstr or "(untranslated)"
            if entry.msgstr_plural:
                translation = " | ".join(entry.msgstr_plural.values())
            print(f"  zh_CN: {translation}")
            if entry.flags:
                print(f"  flags: {', '.join(entry.flags)}")
            if entry.comment:
                print(f"  translator note: {entry.comment}")
            if entry.tcomment:
                print(f"  extracted context: {entry.tcomment}")
            if not entry.occurrences:
                print("  source: no PO reference recorded")
            for filename, line_number in entry.occurrences:
                try:
                    line_number_int = int(line_number)
                except (TypeError, ValueError):
                    line_number_int = 0
                print(f"  source: {filename}:{line_number}")
                snippet = (
                    source_snippet(source, package_root, filename, line_number_int)
                    if line_number_int
                    else None
                )
                if snippet:
                    print(f"    {snippet}")
    else:
        print(f"No UI catalog matches for {args.query!r}.")

    if not args.no_manual:
        manual_map_path = ROOT / "docs" / "source" / "_static" / "ui-string-manual-map.json"
        manual_map = json.loads(manual_map_path.read_text(encoding="utf-8"))
        mapped = []
        for _, _, entry in results:
            mapped.extend(manual_map.get(entry.msgid, []))
        mapped = list(dict.fromkeys(mapped))
        if mapped:
            print("\nMaintained manual entry points:")
            for filename in mapped:
                print(f"  docs/source/{filename}")

        locations = manual_matches(args.query, min(args.limit, 20), args.exact)
        print("\nManual text matches:")
        if locations:
            for filename, line_number, line in locations:
                print(f"  docs/source/{filename}:{line_number}: {line}")
        else:
            print("  no literal match; see reference/ui-string-reference.md for curated entry points")

    return 0 if results else 1


if __name__ == "__main__":
    raise SystemExit(main())
