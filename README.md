# Ardour Manual — 简体中文与多语言文档

Private work-in-progress for the Simplified Chinese Ardour manual, a
pro-audio terminology reference, and translation guidance. The site uses
Sphinx-Immaterial's built-in language and version selectors, following the
toolbar pattern used by Blender and Krita documentation.

## Language and version toolbar

The language selector offers English and 简体中文. The version selector is based
on the current branches in [`Ardour/manual`](https://github.com/Ardour/manual):

| Site label | Upstream manual branch |
| --- | --- |
| Latest | `master` |
| Ardour 9.0 | `ardour_9_0` |
| Ardour 8.7 | `ardour_8_7` |

The upstream manual currently has branches rather than release tags. Update
[`versions.json`](versions.json) when the source branches change. Each language
and branch is built into a matching URL, so the selectors switch both the
manual version and language.

## Source and translation

The checked-in Sphinx preview is in `docs/source/`. CI re-fetches each configured
branch from upstream and converts it with the
[`ardour-manual-converter`](tools/ardour-manual-converter) submodule. Chinese
translations use Sphinx gettext catalogs under `locale/zh_CN/LC_MESSAGES/`.
Catalogs have not been populated yet; until translated, the Chinese build falls
back to English source text.

Generate/update catalogs with:

```sh
scripts/update-zh-catalogs.sh
```

The pro-audio glossary and translation guidance are under
[`docs/source/reference/`](docs/source/reference/). The UI translation glossary
is kept there separately from manual-specific terminology.

## Build locally

Prerequisites: Python 3, Pandoc, Git, and the Python packages in
`docs/requirements.txt`. Initialize the converter submodule, then build all
configured versions in both languages:

```sh
git submodule update --init --recursive
python3 -m pip install -r docs/requirements.txt
python3 scripts/build-multiversion.py --output build/site
```

The GitHub Actions workflow runs the same build and uploads the static site as
an artifact. It does not deploy Pages yet.

## Licensing

The generated manual is derived from Ardour's upstream manual. Preserve its
copyright and licensing notices when publishing. The site template and theme
have their own licenses; see `LICENSE` and upstream notices. This repository is
not an official Ardour documentation project.
