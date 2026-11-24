# Pro Audio Glossary / 专业音频术语表

Use this glossary to record the intended meaning of Ardour-specific and
pro-audio terms. Prefer the established UI translation in the linked
[`zh.po` glossary](ui-translation-glossary.md) when a term appears in both the
manual and application.

| English term | 简体中文译法 | Domain meaning / context | Notes / status |
| --- | --- | --- | --- |
| track | 音轨 | A timeline lane and mixer route for audio or MIDI. | UI term; keep consistent. |
| region | 区域 | A timeline object referring to a portion of a source. | Do not conflate with source. |
| source |  | An underlying media file or recorded data. | Distinguish from region. |
| playlist | 播放列表 | An ordered arrangement of regions for a track. |  |
| bus | 总线 | A route used to combine or process signals. | Not the generic vehicle meaning. |
| route |  | A signal path represented by a track or bus. | Keep distinct from track. |
| gain | 增益 | Signal level change, distinct from the fader position. |  |
| fader | 推子 | A control that adjusts a channel level. |  |
| pan | 声像 | Placement of a signal in the stereo field. |  |
| send | 发送 | A signal path from a route to another route or bus. |  |
| return | 返回 | The route receiving a send or effect signal. |  |
| latency | 延迟 | Time taken for audio to pass through a system or process. |  |
| latency compensation | 延迟补偿 | Alignment adjustment for processing or I/O delay. |  |
| foldback | 监听 | A performer’s monitor mix. | Usually “监听” in UI compounds. |
| cue | 乐段 | A triggerable or loopable musical item in Ardour’s Cue system. | Do not confuse with a marker. |
| transient | 瞬态 | A short, high-energy event in an audio signal. |  |

Add entries with enough context to disambiguate homonyms. If a translation is
uncertain, leave it blank and set the status to `Needs discussion` rather than
inventing a term.
