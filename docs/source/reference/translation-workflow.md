# Translation Workflow / 翻译工作流

## Content and catalogs

The English manual is imported from the corresponding branch of
[`Ardour/manual`](https://github.com/Ardour/manual) and converted to Markdown
with the checked-out `ardour-manual-converter` submodule. The build produces
English and Simplified Chinese sites for each configured manual branch.

Chinese translations use Sphinx gettext catalogs under
`locale/zh_CN/LC_MESSAGES/`. Regenerate the templates when the source manual
changes:

```sh
scripts/update-zh-catalogs.sh
```

Edit the resulting `.po` files with a gettext-aware editor. Keep messages
untranslated when context is unclear, and leave the source `msgid` untouched.
The rendered Chinese version falls back to English for untranslated messages.

## Translation tips

1. Use the glossary before introducing a new term; record the context for any
   new pro-audio vocabulary.
2. Preserve product names, protocol names, file names, command names, keyboard
   shortcuts, markup, and placeholders exactly.
3. Prefer short, natural Simplified Chinese for controls and headings. Use full
   sentences for explanatory prose.
4. Check the surrounding procedure and screenshots before translating a label;
   many audio terms have different meanings in signal flow, editing, and music
   theory.
5. Run the translation catalog checks and build both language variants before
   proposing changes.

The detailed Ardour UI terminology and placeholder rules are in
[`ui-translation-glossary.md`](ui-translation-glossary.md). Manual-specific
terms belong in [`glossary.md`](glossary.md). To locate a UI message in Ardour
source and jump from the source reference into the user manual, use the
[UI string reference](ui-string-reference.md) and its catalog search tool.

For example, from this repository root:

```sh
../../.venv/bin/python scripts/find-ui-string.py --exact "Audio/MIDI Setup"
```

The finder reads the current overlay catalogs from the sibling Ardour checkout
at `../ardour-custom-build-ci/ardour` by default. Override it with
`ARDOUR_SOURCE_DIR` or `--source` when using another checkout.
If a phrase does not occur in a PO catalog, search `gtk2_ardour/` and `libs/`
with `rg` to determine whether it is an untranslated UI literal or is not
actually user-facing.
