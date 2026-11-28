#!/usr/bin/env python3
"""Convert upstream manual branches and build the multilingual Sphinx site."""

from __future__ import annotations

import argparse
import html
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANUAL_REPOSITORY = "https://github.com/Ardour/manual.git"
CONVERTER = ROOT / "tools" / "ardour-manual-converter" / "converterv2.py"
RUN_CONVERTER = ROOT / "scripts" / "run-converter.py"
PREPARE_SOURCE = ROOT / "scripts" / "prepare-source.py"
CONF_DIRECTORY = ROOT / "docs" / "source"
LANGUAGES = ("en", "zh_CN")


def run(command: list[str], *, cwd: Path | None = None, env: dict[str, str] | None = None) -> None:
    print("+", " ".join(command), flush=True)
    subprocess.run(command, cwd=cwd, env=env, check=True)


def load_versions() -> list[dict[str, str]]:
    with (ROOT / "versions.json").open(encoding="utf-8") as stream:
        return json.load(stream)


def render_source(
    version: dict[str, str],
    source: Path,
    output: Path,
    base_path: str,
    languages: tuple[str, ...],
    gettext_only: bool,
) -> None:
    slug = version["slug"]
    selected_languages = ("en",) if gettext_only else languages
    for language in selected_languages:
        builder = "gettext" if gettext_only else "html"
        if gettext_only:
            destination = output / "gettext" / slug
        else:
            destination = output / slug / language

        env = os.environ.copy()
        env["ARDOUR_DOCS_VERSION"] = slug
        env["ARDOUR_DOCS_LANGUAGE"] = language
        env["ARDOUR_DOCS_BASE_PATH"] = base_path
        command = [
            sys.executable, "-m", "sphinx", "-E", "-a", "-b", builder, "-c", str(CONF_DIRECTORY),
            "-D", f"language={language}", str(source), str(destination),
        ]
        run(command, env=env)


def build_version(
    version: dict[str, str],
    output: Path,
    base_path: str,
    languages: tuple[str, ...],
    gettext_only: bool,
) -> None:
    branch = version["branch"]
    with tempfile.TemporaryDirectory(prefix=f"ardour-manual-{version['slug']}-") as temp:
        work = Path(temp)
        manual_checkout = work / "manual"
        run(
            [
                "git", "clone", "--depth", "1", "--single-branch", "--branch", branch,
                MANUAL_REPOSITORY, str(manual_checkout),
            ]
        )
        run([sys.executable, str(RUN_CONVERTER), str(CONVERTER), branch], cwd=work)
        source = work / "docs" / "source"
        run([sys.executable, str(PREPARE_SOURCE), str(source)])
        render_source(version, source, output, base_path, languages, gettext_only)


def write_landing_page(output: Path, versions: list[dict[str, str]]) -> None:
    output.mkdir(parents=True, exist_ok=True)
    default_version = next(
        (item for item in versions if item["slug"] == "latest"), versions[0]
    )
    redirect_prefix = json.dumps(f"{default_version['slug']}/").replace("<", "\\u003c")
    version_rows = []
    for version in versions:
        slug = html.escape(version["slug"], quote=True)
        title = html.escape(version["title"])
        language_links = " ".join(
            f'<a href="{slug}/{locale}/index.html">{label}</a>'
            for locale, label in (("en", "English"), ("zh_CN", "简体中文"))
        )
        version_rows.append(
            f"<tr><th scope=\"row\">{title}</th><td>{language_links}</td></tr>"
        )

    landing_page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Ardour Manual — choose a version</title>
  <style>
    body {{ font: 16px/1.5 system-ui, sans-serif; margin: 3rem auto; max-width: 52rem; padding: 0 1.25rem; }}
    table {{ border-collapse: collapse; width: 100%; }}
    th, td {{ border-bottom: 1px solid #bbb; padding: .8rem; text-align: left; }}
    td a {{ margin-right: 1.25rem; }}
  </style>
</head>
<body>
  <h1>Ardour Manual</h1>
  <p>Select the manual version and language to open. This page lists the versions included in this build.</p>
  <table>
    <thead><tr><th scope="col">Version</th><th scope="col">Language</th></tr></thead>
    <tbody>{''.join(version_rows)}</tbody>
  </table>
  <script>
    (() => {{
      const languages = navigator.languages?.length
        ? navigator.languages
        : [navigator.language || ""];
      let destinationLanguage = "en";

      for (const language of languages) {{
        const parts = language.replaceAll("_", "-").toLowerCase().split("-");
        if (parts[0] === "en") {{
          destinationLanguage = "en";
          break;
        }}
        if (parts[0] !== "zh") continue;

        const script = parts.find((part) => part === "hans" || part === "hant");
        const region = parts.slice(1).find((part) => /^[a-z]{{2}}$/.test(part));
        if (script === "hant" || (!script && ["tw", "hk", "mo"].includes(region))) {{
          continue;
        }}
        if (script === "hans" || !region || ["cn", "sg", "my"].includes(region)) {{
          destinationLanguage = "zh_CN";
          break;
        }}
      }}

      window.location.replace({redirect_prefix} + destinationLanguage + "/index.html");
    }})();
  </script>
</body>
</html>
"""
    (output / "index.html").write_text(landing_page, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "build" / "site")
    parser.add_argument("--version", action="append", help="version slug; may be repeated")
    parser.add_argument("--gettext-only", action="store_true", help="emit POT catalogs for selected version(s)")
    parser.add_argument(
        "--base-path", default=os.environ.get("ARDOUR_DOCS_BASE_PATH", ""),
        help="site path prefix, e.g. /ardour-manual-zh-hans for GitHub Pages",
    )
    args = parser.parse_args()

    if not CONVERTER.is_file():
        parser.error("manual converter submodule missing; run git submodule update --init --recursive")

    versions = load_versions()
    if args.version:
        requested = set(args.version)
        versions = [item for item in versions if item["slug"] in requested]
        missing = requested - {item["slug"] for item in versions}
        if missing:
            parser.error(f"unknown version slug(s): {', '.join(sorted(missing))}")

    output = args.output.resolve()
    for version in versions:
        build_version(
            version,
            output,
            args.base_path.rstrip("/"),
            LANGUAGES,
            args.gettext_only,
        )

    if not args.gettext_only:
        write_landing_page(output, versions)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
