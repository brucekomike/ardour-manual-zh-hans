# UI String Reference / 界面字符串索引

Use the live Ardour gettext catalogs to identify an English UI string, its
current Simplified Chinese translation, and the source file/line where Ardour
marks it as translatable. Then inspect that source location and follow the
relevant manual entry point below. A catalog source reference is a locator, not
a complete description of the screen or interaction; verify it in the running
application before changing wording.

## Search the current catalogs

The finder searches the five catalogs used by the private translation overlay.
It matches the English `msgid`, existing `msgstr`, and translator context, and
prints catalog names, source references, and a nearby source-code line when
available.

```sh
../../.venv/bin/python scripts/find-ui-string.py \
  --source /path/to/ardour-custom-build-ci/ardour \
  "Audio/MIDI Setup"
```

If the checkout is at `~/Workspace/ardour/ardour-custom-build-ci/ardour`, the
`--source` option can be omitted. Add `--exact` to match a complete message,
`--limit 100` to show more results, or `--no-manual` to skip searching the
checked-in manual text for the phrase. The current UI wording is read directly
from the PO files, so the results stay in step with the working source checkout.

For a quick exact lookup, search the catalog as well:

```sh
rg -n -F 'msgid "Audio/MIDI Setup"' \
  /path/to/ardour/gtk2_ardour/po/zh.po
```

After the finder reports a `file.cc:line` reference:

1. Open that source location and inspect nearby code to understand whether the
   text is a menu item, dialog title, button, status label, or explanatory
   message. Search the file or related UI code for the surrounding widget.
2. Open the corresponding manual topic and check the visible label in context.
   Catalog references identify code locations; they do not prove which window
   is currently visible or which action produced it.
3. Check `ui-translation-glossary.md` and the shared
   [pro-audio glossary](https://github.com/brucekomike/pro-audio-reference/blob/main/docs/source/glossary/pro-audio.md).
4. Record useful manual cross-links in the maintained entry-point table below
   when a string has a stable, user-facing manual location.
5. Edit only the intended PO overlay. Keep `msgid`, references, placeholders,
   and markup intact, then run `msgfmt --check --check-format` and rebuild.

If the finder returns no catalog entry, the phrase may not be marked for
translation yet. Search the UI implementation directly before concluding it
does not exist:

```sh
rg -n -F 'Visible UI phrase' \
  /path/to/ardour/gtk2_ardour /path/to/ardour/libs
```

Strings that should be translated but are absent from the catalogs are source
issues to report upstream; do not silently add an AI-authored source change to
the Ardour checkout.

## Maintained manual entry points

These are maintained starting points for manual authors, not claims that a
phrase occurs only in one location. The machine-readable list is the
[`ui-string-manual-map.json`](https://github.com/brucekomike/ardour-manual-zh-hans/blob/main/docs/source/_static/ui-string-manual-map.json).
Use the finder for the exact current string and consult the surrounding source
and UI.

| UI area or common string | Manual starting point | Notes |
| --- | --- | --- |
| Audio/MIDI Setup, Audio Connections | [Audio/MIDI Setup](../audio-midi-setup.md) | Device and engine configuration dialogs |
| Preferences | [Preferences dialog](../preferences-and-session-properties/preferences-dialog.md) | Options are grouped by page and may require restart |
| Editor, Mixer | [Mixer and editor strips](../ardours-interface/audio-midi-mixer-strips.md) | Strip labels depend on selected view and route type |
| Track, Bus | [Tracks](../working-with-tracks/index.md) | Track and bus labels share some controls |
| Region | [Region list](../ardours-interface/editor-lists/region-list.md) | A region is not the same object as its source or playlist |
| Playlist | [Playlists](../working-with-playlists/index.md) | Track-associated ordered region collections |
| Source | [Sources list](../ardours-interface/editor-lists/sources-list.md) | Source labels refer to underlying media objects |
| Tempo | [Tempo](../tempo.md) | Check whether the UI means a tempo value, map, or operation |

When a translation choice is still uncertain, leave the catalog entry
untranslated and add a question/context note to the glossary rather than
guessing from the English string alone.
