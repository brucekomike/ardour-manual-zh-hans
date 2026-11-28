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
    "ardour_sphinx_keyboard",
    "sphinx_copybutton",
    "sphinx_design",
    "sphinx_inline_tabs",
    "sphinxext.opengraph",
    "myst_parser",
    "sphinx.ext.githubpages",
]

myst_enable_extensions = [
    "amsmath",
    "attrs_inline",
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

html_theme = "furo"
html_static_path = ["_static"]
html_css_files = ["sidebar-switcher.css"]
html_title = f"Ardour Manual — {_current_version['title']} — {_language_title}"
html_last_updated_fmt = ""
highlight_language = "text"
ogp_site_url = DOCS_SITE_URL
ogp_site_name = "Ardour Manual — 简体中文"
ogp_use_first_image = True

html_context = {
    "docs_language_code": DOCS_LANGUAGE,
    "docs_language_links": [
        {
            "name": "English",
            "code": "en",
            "current": DOCS_LANGUAGE == "en",
        },
        {
            "name": "简体中文",
            "code": "zh_CN",
            "current": DOCS_LANGUAGE == "zh_CN",
        },
    ],
    "docs_version_links": [
        {
            "slug": item["slug"],
            "name": item["title"],
            "current": item["slug"] == DOCS_VERSION,
        }
        for item in DOCS_VERSIONS
    ],
    "docs_source_url": f"https://github.com/Ardour/manual/tree/{_current_version['branch']}",
}

html_theme_options = {
    "navigation_with_keys": True,
}

html_sidebars = {
    "**": [
        "sidebar/brand.html",
        "sidebar/search.html",
        "sidebar/scroll-start.html",
        "sidebar/navigation.html",
        "sidebar/ethical-ads.html",
        "sidebar/scroll-end.html",
        "sidebar/manual-switcher.html",
    ]
}
