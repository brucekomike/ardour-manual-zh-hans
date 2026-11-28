# Ardour Project Translation Glossary

This structured glossary is maintained in the separate Furo manual repository
and also supplies terminology context to the AI batch workflow. The English
headings must match terms as they appear in gettext `msgid` values. Keep the
status and context explicit; catalog wording is evidence, not automatically an
approved project-wide term.

## `track`

- **Translation:** 音轨
- **Meaning:** A timeline lane and corresponding signal route for audio or MIDI.
- **Context:** Distinguish from a physical or magnetic track.
- **Status:** observed-in-catalog

## `region`

- **Translation:** 区域
- **Meaning:** An editable timeline object referencing a portion of a source.
- **Context:** Not a media file and not a playlist.
- **Status:** observed-in-catalog

## `source`

- **Translation:** 来源
- **Meaning:** Underlying audio or MIDI media referenced by a region.
- **Context:** The UI catalog uses “来源”; consider “源” or “源文件” only when the specific sentence warrants it.
- **Status:** observed; context-review-needed

## `route`

- **Translation:** 路由
- **Meaning:** A signal path represented by a track or bus.
- **Context:** Keep distinct from an audio port or physical cable connection.
- **Status:** proposed; confirm against current UI usage

## `tempo`

- **Translation:** 速度
- **Meaning:** Musical beat rate, usually measured in BPM.
- **Context:** The current catalog has “节奏” for one standalone Tempo label; review this discrepancy before normalizing.
- **Status:** terminology-review-needed
