# UI String Locator / 界面字符串定位

Use the workflow toolkit to search Ardour's current PO overlay, see the C++
source references/snippet, and find the corresponding manual context:

```sh
../../.venv/bin/python /path/to/ai-translation-workflow/scripts/translation_workflow.py \
  find --project /path/to/ardour-custom-build-ci/ardour \
  --config /path/to/ardour-translation-config.toml \
  --exact "Apply region gain envelope to waveforms"
```

The source checkout provides gettext references such as `rc_option_editor.cc:3006`;
the maintained UI entry below adds the screen and manual location. Verify these
against the running application when changing labels.

## Maintained UI entries

### `Apply region gain envelope to waveforms`

- **Context:** Preference checkbox controlling whether region gain envelopes are drawn on waveforms.
- **UI area:** Preferences → Appearance → Waveform.
- **Manual page:** `docs/source/region-gain.md`
- **Source locations:** `gtk2_ardour/rc_option_editor.cc:3006`
- **Status:** verified in Ardour source revision `51dec6e3a7`
- **Notes:** Keep “region” consistent with the project glossary; do not infer wording from a code symbol alone.
