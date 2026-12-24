"""Sphinx configuration for versioned, multilingual Ardour manuals."""

import json
import os
import sys
from pathlib import Path

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "Ardour Manual"
copyright = "Ardour contributors"
author = "Ardour contributors"

DOCS_ROOT = Path(__file__).resolve().parents[2]
_KEYBOARD_SRC = DOCS_ROOT / "tools" / "sphinx-ardour-keyboard" / "src"
if _KEYBOARD_SRC.is_dir() and str(_KEYBOARD_SRC) not in sys.path:
    sys.path.insert(0, str(_KEYBOARD_SRC))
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
    "Makefile", "*.py", "*.pyc", "*.bat", "*.sh", "LICENSE", "requirements.txt",
    "*venv", ".DS_Store", "._*", "__pycache__", "_static/**", "_templates/**",
]

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "furo"
html_static_path = ["_static"]
html_css_files = [
    "footer.css",
    "sidebar-switcher.css",
    "print-expand.css",
]
html_js_files = [
    "print-expand.js",
]
html_title = f"Ardour Manual — {_current_version['title']} — {_language_title}"
html_last_updated_fmt = ""
highlight_language = "text"
ogp_site_url = DOCS_SITE_URL
ogp_site_name = "Ardour Manual — 简体中文"
ogp_use_first_image = True

_enabled_slugs_raw = os.environ.get("ARDOUR_DOCS_VERSIONS", DOCS_VERSION)
_enabled_slugs = {
    slug.strip() for slug in _enabled_slugs_raw.split(",") if slug.strip()
} or {DOCS_VERSION}
_visible_versions = [
    item for item in DOCS_VERSIONS if item["slug"] in _enabled_slugs
] or [_current_version]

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
        for item in _visible_versions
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

# -- Options for EPUB / LaTeX output (synced with om/furo-embeded 497f69c) ---
# Exclude web search page and HTML-only CSS/JS, and expand interactive widgets
epub_exclude_files = ["search.html"]


def _make_admonition(title_nodes, body_nodes):
    """Build a static admonition node from title and body nodes."""
    from docutils import nodes

    admonition = nodes.admonition("", classes=["admonition", "note"])
    admonition += nodes.title("", "", *title_nodes)
    admonition.extend(body_nodes)
    return admonition


def setup(app):
    """Strip HTML-only assets from EPUB and expand interactive widgets for EPUB/LaTeX."""
    from docutils import nodes
    from sphinx.transforms.post_transforms import SphinxPostTransform

    class ExpandInteractiveWidgetsTransform(SphinxPostTransform):
        """Convert dropdowns, tabs, and carousels into expanded static blocks for EPUB/LaTeX."""

        default_priority = 10

        def run(self, **kwargs):
            if self.app.builder.name not in ("epub", "latex"):
                return

            try:
                from sphinx_inline_tabs._impl import TabContainer
            except ImportError:
                TabContainer = ()

            if TabContainer:
                for node in list(self.document.findall(TabContainer)):
                    children = list(node.children)
                    label_nodes = list(children[0].children) if children else [nodes.Text("Tab")]
                    body_nodes = list(children[1].children) if len(children) > 1 else []
                    node.replace_self(_make_admonition(label_nodes, body_nodes))

            for node in list(self.document.findall(nodes.container)):
                comp = node.get("design_component")
                if comp == "dropdown":
                    children = list(node.children)
                    if node.get("has_title") and children and isinstance(children[0], nodes.rubric):
                        title_nodes = list(children[0].children)
                        body_nodes = [c for c in children[1:] if not isinstance(c, nodes.system_message)]
                    else:
                        title_nodes = [nodes.Text("Details")]
                        body_nodes = children
                    node.replace_self(_make_admonition(title_nodes, body_nodes))

                elif comp == "tab-set":
                    expanded = nodes.container("")
                    for item in list(node.children):
                        if item.get("design_component") == "tab-item":
                            item_children = list(item.children)
                            label_nodes = (
                                list(item_children[0].children)
                                if item_children and isinstance(item_children[0], nodes.rubric)
                                else [nodes.Text("Tab")]
                            )
                            body_nodes = list(item_children[1].children) if len(item_children) > 1 else []
                            expanded += _make_admonition(label_nodes, body_nodes)
                        else:
                            expanded += item
                    node.replace_self(expanded)

                elif comp == "card-carousel":
                    plain = nodes.container("", *node.children)
                    node.replace_self(plain)

    def _configure_non_html_builders(app):
        if app.builder.name == "epub":
            html_only_assets = (
                "footer.css",
                "sidebar-switcher.css",
                "print-expand.css",
                "print-expand.js",
            )
            app.builder._css_files[:] = [
                css for css in app.builder._css_files
                if not str(css.filename).endswith(html_only_assets)
            ]
            app.builder._js_files[:] = [
                js for js in app.builder._js_files
                if not str(js.filename).endswith(html_only_assets)
            ]

    app.add_post_transform(ExpandInteractiveWidgetsTransform)
    app.connect("builder-inited", _configure_non_html_builders)
