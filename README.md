# Ardour Manual — 简体中文与多语言文档

Private work-in-progress for the Simplified Chinese Ardour manual, a
pro-audio terminology reference, and translation guidance. The site uses the
Furo Sphinx theme (based on `brucekomike/furo-embeded`) with a language/version
selector widget in the left sidebar.

## Language and version navigation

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
`docs/requirements.txt`. The Ardour documentation projects share
`~/Workspace/.venv`; create it and install both projects' dependencies once
from `~/Workspace/ardour`:

```sh
cd ~/Workspace/ardour
test -x ../.venv/bin/python || python3.12 -m venv ../.venv
../.venv/bin/python -m pip install \
  -r pro-audio-reference/requirements.txt \
  -r ardour-manual-zh-hans/docs/requirements.txt
```

Then from this repository's root, initialize the converter submodule and build
all configured versions in both languages with the shared environment:

```sh
git submodule update --init --recursive
../../.venv/bin/python scripts/build-multiversion.py --output build/site
```

The version/language selector is at the bottom of the left sidebar, after the
manual navigation, like ROS 2's version selector. Its links are relative, so
they work both when served from a web server and when opening
`build/site/<version>/<language>/index.html` directly with `file://`. The site
root `build/site/index.html` automatically opens the latest version (or the
first selected version in a partial build) in Simplified Chinese for supported
Chinese browser locales, and in English otherwise. A version/language chooser
remains available if JavaScript is disabled.

The GitHub Actions workflow runs the same build, writes `.nojekyll` and the
`furo-embeded` dark-theme `version-landing.html` root page, and deploys to
GitHub Pages via `actions/configure-pages`, `actions/upload-pages-artifact`,
and `actions/deploy-pages` (skipped on pull requests). To enable Pages in the
repository settings with `gh` CLI (modeled after `om/furo-embeded`):

```sh
bin/enable-gh-pages.sh --repo OWNER/REPO          # dry run
bin/enable-gh-pages.sh --repo OWNER/REPO --apply  # enable Pages (workflow mode)
```

## Licensing

The generated manual is derived from Ardour's upstream manual. Preserve its
copyright and licensing notices when publishing. The site template and theme
have their own licenses; see `LICENSE` and upstream notices. This repository is
not an official Ardour documentation project.
