"""Sphinx extension for Ardour keyboard notation."""

from __future__ import annotations

from pathlib import Path


_STATIC = Path(__file__).parent / "static"


def setup(app):
    """Register the extension's styles and platform-specific modifier labels."""
    app.config.html_static_path = [
        *app.config.html_static_path,
        str(_STATIC),
    ]
    app.add_css_file("ardour-keyboard.css")
    app.add_js_file("ardour-keyboard.js")
    return {
        "version": "0.1.0",
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
