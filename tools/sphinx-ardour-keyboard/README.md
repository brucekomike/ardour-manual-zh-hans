# sphinx-ardour-keyboard

A small Sphinx extension for rendering Ardour manual keyboard notation such as
`[x]{.kbd .mod1}` as a styled keycap. The manual enables MyST's `attrs_inline`
extension so the notation is parsed as an inline span.

Install the package and list `ardour_sphinx_keyboard` in the Sphinx
`extensions`. The extension adds its bundled CSS and a small platform detector
that changes the primary modifier label from **Ctrl** to **Cmd** on macOS.

Modifier classes follow the upstream Ardour manual stylesheet:

| Class | Default | macOS |
| --- | --- | --- |
| `.mod1` | Ctrl | Cmd |
| `.mod2` | Alt | Ctrl |
| `.mod3` | Shift | Shift |
| `.mod4` | Win | Opt |
| `.mod12` | Ctrl + Alt | Cmd + Ctrl |
| `.mod13` | Ctrl + Shift | Cmd + Shift |
| `.mod14` | Ctrl + Win | Cmd + Opt |
| `.mod23` | Alt + Shift | Ctrl + Shift |
| `.mod123` | Ctrl + Alt + Shift | Cmd + Ctrl + Shift |

The `n` variants omit the trailing space for empty modifier spans, for example
`[]{.kbd .mod1n}[]{.kbd .mod3n}`. `.kp` labels a keypad key.
