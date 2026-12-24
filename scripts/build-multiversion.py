#!/usr/bin/env python3
"""Convert upstream manual branches and build the multilingual Sphinx site."""

from __future__ import annotations

import argparse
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
        env["ARDOUR_DOCS_VERSIONS"] = env.get("ARDOUR_DOCS_VERSIONS", slug)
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
    """Render the root landing page using the furo-embeded version-landing template."""
    from jinja2 import Environment, FileSystemLoader, select_autoescape

    output.mkdir(parents=True, exist_ok=True)
    default_version = next(
        (item for item in versions if item["slug"] == "latest"), versions[0]
    )
    landing_config = {
        "title": "Ardour Manual",
        "description": (
            "Select the manual version and language to open. "
            "This page lists the versions included in this build."
        ),
        "fallback_language": "en",
        "redirect_seconds": 5,
        "languages": [
            {"code": "en", "name": "English", "browser_tags": ["en"]},
            {
                "code": "zh_CN",
                "name": "简体中文",
                "browser_tags": ["zh-CN", "zh-Hans", "zh-Hans-CN", "zh-SG", "zh-MY"],
            },
        ],
        "default_title": default_version["title"],
        "default_urls": {
            "en": f"{default_version['slug']}/en/index.html",
            "zh_CN": f"{default_version['slug']}/zh_CN/index.html",
        },
        "versions": [
            {
                "name": item["title"],
                "ref": item["branch"],
                "url": f"{item['slug']}/en/index.html",
                "language_urls": {
                    "en": f"{item['slug']}/en/index.html",
                    "zh_CN": f"{item['slug']}/zh_CN/index.html",
                },
            }
            for item in versions
        ],
    }

    template_dir = CONF_DIRECTORY / "_templates"
    env = Environment(
        loader=FileSystemLoader(str(template_dir)),
        autoescape=select_autoescape(["html", "xml"]),
    )
    template = env.get_template("version-landing.html")
    landing_page = template.render(version_landing=landing_config)
    (output / "index.html").write_text(landing_page, encoding="utf-8")
    # Prevent GitHub Pages Jekyll from ignoring _static/ and _sources/.
    (output / ".nojekyll").write_text("", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "build" / "site")
    parser.add_argument(
        "--version",
        action="append",
        help="version slug; may be repeated (defaults to latest only)",
    )
    parser.add_argument(
        "--all-versions",
        action="store_true",
        help="build all version branches listed in versions.json instead of only latest",
    )
    parser.add_argument("--gettext-only", action="store_true", help="emit POT catalogs for selected version(s)")
    parser.add_argument(
        "--base-path", default=os.environ.get("ARDOUR_DOCS_BASE_PATH", ""),
        help="site path prefix, e.g. /ardour-manual-zh-hans for GitHub Pages",
    )
    args = parser.parse_args()

    if not CONVERTER.is_file():
        parser.error("manual converter submodule missing; run git submodule update --init --recursive")

    versions = load_versions()
    if args.version and args.all_versions:
        parser.error("--version and --all-versions cannot be combined")
    if args.version:
        requested = set(args.version)
        versions = [item for item in versions if item["slug"] in requested]
        missing = requested - {item["slug"] for item in versions}
        if missing:
            parser.error(f"unknown version slug(s): {', '.join(sorted(missing))}")
    elif not args.all_versions:
        default_version = next(
            (item for item in versions if item["slug"] == "latest"), versions[0]
        )
        versions = [default_version]

    os.environ["ARDOUR_DOCS_VERSIONS"] = ",".join(item["slug"] for item in versions)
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
