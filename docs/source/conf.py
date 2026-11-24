"""Sphinx configuration for versioned, multilingual Ardour manuals."""

import json
import os
from pathlib import Path

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "Ardour Manual"
copyright = "Ardour contributors"
author = "Ardour contributors"

DOCS_ROOT = Path(__file__).resolve().parents[2]
DOCS_VERSION = os.environ.get("ARDOUR_DOCS_VERSION", "latest")
DOCS_LANGUAGE = os.environ.get("ARDOUR_DOCS_LANGUAGE", "en")
DOCS_BASE_PATH = os.environ.get("ARDOUR_DOCS_BASE_PATH", "").rstrip("/")
DOCS_SITE_URL = os.environ.get(
    "ARDOUR_DOCS_SITE_URL", "https://brucekomike.github.io/ardour-manual-zh-hans/"
)

with (DOCS_ROOT / "versions.json").open(encoding="utf-8") as version_file:
    DOCS_VERSIONS = json.load(version_file)

_current_version = next(
    (item for item in DOCS_VERSIONS if item["slug"] == DOCS_VERSION),
    DOCS_VERSIONS[0],
)
release = _current_version["title"]
language = DOCS_LANGUAGE
_language_title = "简体中文" if DOCS_LANGUAGE == "zh_CN" else "English"

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx_immaterial",
    "sphinx_inline_tabs",
    "sphinxext.opengraph",
    "sphinx_copybutton",
    "myst_parser",
    "sphinx.ext.githubpages",
    "sphinx_design",
]

myst_enable_extensions = [
    "amsmath",
    "colon_fence",
    "deflist",
    "dollarmath",
    "fieldlist",
    "html_admonition",
    "html_image",
    "linkify",
    "replacements",
    "smartquotes",
    "strikethrough",
    "substitution",
    "tasklist",
]
source_suffix = {
    ".rst": "restructuredtext",
    ".txt": "markdown",
    ".md": "markdown",
    "": "markdown",
}

templates_path = ["_templates"]
locale_dirs = [str(DOCS_ROOT / "locale")]
gettext_compact = False
exclude_patterns = [
    "_build", "build", "Thumbs.db", ".gitignore", ".gitattributes", ".git",
    "Makefile", "*.py", "*.bat", "*.sh", "LICENSE", "requirements.txt",
    "*venv", ".DS_Store", "._*",
]

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "sphinx_immaterial"
html_static_path = ["_static"]
html_title = f"Ardour Manual — {_current_version['title']} — {_language_title}"
html_last_updated_fmt = ""
highlight_language = "text"
ogp_site_url = DOCS_SITE_URL
ogp_site_name = "Ardour Manual — 简体中文"
ogp_use_first_image = True

def _site_path(version_slug: str, locale: str) -> str:
    return f"{DOCS_BASE_PATH}/{version_slug}/{locale}/"


html_theme_options = {
    "site_url": DOCS_SITE_URL,
    "repo_url": "https://github.com/brucekomike/ardour-manual-zh-hans",
    "repo_name": "Ardour Manual i18n",
    "edit_uri": "blob/main/docs/source/",
    "features": [
        "navigation.expand",
        "navigation.sections",
        "navigation.footer",
        "navigation.top",
        "toc.follow",
        "content.code.copy",
    ],
    "palette": {"scheme": "default", "primary": "deep-orange", "accent": "amber"},
    "languages": [
        {"name": "English", "link": _site_path(DOCS_VERSION, "en"), "lang": "en"},
        {"name": "简体中文", "link": _site_path(DOCS_VERSION, "zh_CN"), "lang": "zh"},
    ],
    "version_dropdown": True,
    "version_info": [
        {
            "version": _site_path(item["slug"], DOCS_LANGUAGE),
            "title": item["title"],
            "aliases": item.get("aliases", []),
        }
        for item in DOCS_VERSIONS
    ],
}
