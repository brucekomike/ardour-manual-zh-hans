# Ardour 简体中文术语表

本术语表适用于仓库中的 `zh.po` 文件。界面文本使用简洁、自然的简体中文；代码名称、协议名称和格式名称保持原文大小写。除非上下文明确要求，否则不要翻译占位符（例如 `%1`、`%s`、`%n`）或 XML/HTML 标记。

## 翻译规则

1. **人名和专有名称保持原样。** About、致谢和版权信息中的人名不音译、不翻译。乐器、硬件、插件、发行版和厂商名称同样保持原文。
2. **保留键盘快捷键。** `Ctrl`、`Alt`、`Shift`、`Cmd`、`Win`、`Esc`、`Tab`、`Enter`、`Space`、`Backspace` 等按键名称保持原文；组合键使用原有顺序和 `+`，例如 `Ctrl+Alt+单击`。带 GTK 助记符的下划线标记和 `(_X)` 标记不得删除。
3. **单个字母保持原样。** 作为按钮、音符、声道或快捷键标签的单个英文字母（例如 `A`、`L`、`R`、`M`、`P`、`S`）直接显示原文。相关含义由鼠标悬停提示或周边说明提供，不要把字母翻译成单个汉字。
4. **处理背景|词汇格式。** `背景|词汇` 中竖线前的内容是给翻译者的背景提示，不是界面文字。`msgstr` 只能翻译或保留竖线后的词汇，不得保留 `|` 或前面的背景内容；例如 `Panner|L` 的 `msgstr` 应为 `L`，`MIDI|Ch:` 应为“声道：”。
5. **IO 缩写保持原文。** `IO`、`I/O` 以及 IO 标签中的 `In`、`Out`、`Pre`、`Post` 保持原文，不翻译成“输入输出”或其他中文。自然语言描述中可以翻译周围的文字，但缩写本身仍写作 `IO` 或 `I/O`。
6. **保护格式化占位符。** `%1`、`%2`、`%s`、`%d`、`%f`、`%n`、`%PRIu32` 等占位符必须逐字保留，不能翻译、重排、删除或添加空格。带 `c-format` 标记的条目尤其要检查占位符数量。
7. **保护标记和转义。** XML/HTML 标签（例如 `<span>`）、属性、实体（例如 `&gt;`）和反斜杠转义（例如 `\n`、`\t`）必须保留。翻译只修改标签之外的可见文本。
8. **保留技术名称和大小写。** `Ardour`、MIDI、JACK、VST、LV2、VAMP、Lua、DSP、CPU、XML、JSON、FLAC、WAV、AIFF、MP3、VCA、BBT、BPM 等不翻译。必要时在完整说明中补充中文释义，但按钮、菜单和短标签优先保持简洁。
9. **按界面语境选择词义。** `track` 统一译为“音轨”，`region` 统一译为“区域”，`monitor` 在音频语境中译为“监听”，`meter` 译为“电平表”，不要根据普通英语词典逐字翻译。
10. **保持界面动作的一致性。** 使用“启用/禁用”“显示/隐藏”“导入/导出”“保存/载入”“添加/删除”“打开/关闭”等固定动词。菜单项保留原有省略号语义，中文省略号统一使用 `…`。
11. **保持占位符周围的标点自然。** 中文句子使用全角标点；英文标识符、路径、URL、文件名和占位符内部的半角标点不得改动。不要在数字、单位、技术名称和占位符中插入不必要的空格。
12. **标签和缩写不添加句末标点。** 按钮、菜单项、状态标签和短缩写（例如 `Int.`）翻译成中文后不强行添加中文句号；只有完整句子才使用句末标点。`SyncSource|Int.` 使用“中断”，不用“中断。”。
13. **不要翻译仅用于程序匹配的字符串。** 仅作为枚举值、协议值、文件扩展名、命令名或脚本 API 名称使用的文本应保持原文；若条目同时用于用户界面，应以界面可读性为准并保留其程序标识部分。
14. **保持多行消息结构。** 多行 `msgid` 应作为一个完整内容理解和翻译，`msgstr` 使用 `msgstr ""` 加连续的带引号行重新排版；不要把多行消息保留为单行，也不要逐行割裂翻译。翻译完成后使用 `msgfmt --check --check-format` 检查语法、格式化字符串和引号。

## 核心音频术语

## 常用句式

| English pattern | 简体中文 pattern |
| --- | --- |
| `Could not ...` / `Cannot ...` | `无法……` |
| `Failed to ...` | `……失败` |
| `Unable to ...` | `无法……` |
| `... not found` | `找不到……` |
| `... is not available` | `……不可用` |
| `... is not supported` | `……不受支持` |
| `Please ...` | `请……` |
| `Select ...` | `选择……` |
| `Show/Hide ...` | `显示/隐藏……` |
| `Enable/Disable ...` | `启用/禁用……` |
| `Save ...` / `Load ...` | `保存……` / `载入……` |
| `Add ...` / `Remove ...` | `添加……` / `移除……` |
| `No ...` | `无……` or `没有……`，按界面语境选择 |

短句和菜单标签优先使用自然、简洁的中文；完整错误消息使用完整句子和句末标点。不要为了逐字对应英文而添加“一个”“被”“的”等不必要成分。

| English | 简体中文 | 用法说明 |
| --- | --- | --- |
| audio | 音频 | `audio track` 为“音频音轨” |
| MIDI | MIDI | 保持大写 |
| track | 音轨 | 不使用“轨道”表示 Ardour 音轨 |
| bus | 总线 | 复数仍为“总线” |
| VCA | VCA | 保持原文，不添加括号解释 |
| foldback | 监听 | `foldback bus` 为“监听总线” |
| channel | 声道 | `channel strip` 为“声道条” |
| port | 端口 | JACK/音频连接中的 port |
| input / output | 输入 / 输出 | 组合词写作“输入/输出” |
| send / return | 发送 / 返回 | 不译为“发送器/返回器” |
| fader | 推子 | 不使用“淡化器” |
| gain | 增益 | `gain trim` 为“增益微调” |
| pan | 声像 | `panner` 为“声像器” |
| mute / solo | 静音 / 独奏 | `cancel solo` 为“取消独奏” |
| monitor | 监听 | `monitor section` 为“监听区” |
| metering | 电平表 | 音频电平显示相关设置 |
| sample / sample rate | 采样 / 采样率 | 不使用“样本”表示音频采样 |
| latency | 延迟 | `latency compensation` 为“延迟补偿” |
| dropout | 掉音 | 不使用“音频崩溃” |

## 编辑与时间

| English | 简体中文 | 用法说明 |
| --- | --- | --- |
| session | 会话 | Ardour 工程的工作会话 |
| region | 区域 | 不使用“片段”作为统一术语 |
| clip | 剪辑 | Clip Library 为“剪辑库” |
| playlist | 播放列表 | |
| waveform | 波形 | |
| transient | 瞬态 | transient detection 为“瞬态检测” |
| crossfade | 交叉淡化 | 不重复添加“淡入淡出” |
| automation | 自动化 | automation lane 为“自动化通道” |
| marker | 标记 | 不使用“标记点”除非上下文需要 |
| cue / cues | 乐段 | Ardour 中可触发、可循环的音乐内容；`Cue Page` 为“乐段页”，`Cue Marker` 为“乐段标记” |
| playhead | 播放头 | |
| timeline | 时间线 | |
| tempo | 速度 | 音乐速度设置；BPM 保持不变 |
| timecode | 时间码 | |
| beat / bar | 拍 / 小节 | |
| snap | 吸附 | `snap mode` 为“吸附模式” |
| grid | 网格 | `snap/grid` 为“吸附/网格” |
| edit | 编辑 | `Editor` 为“编辑器” |

## 工程与界面

| English | 简体中文 | 用法说明 |
| --- | --- | --- |
| mixer | 混音器 | |
| editor | 编辑器 | |
| recorder | 录音器 | |
| plugin | 插件 | 不使用“外挂” |
| processor | 处理器 | effect processor 为“效果处理器” |
| backend | 后端 | |
| engine | 引擎 | audio engine 为“音频引擎” |
| device | 设备 | |
| preferences | 首选项 | |
| configuration / config | 配置 | |
| metadata | 元数据 | |
| template | 模板 | 不使用“模版” |
| snapshot | 快照 | |
| archive | 归档 | |
| import / export | 导入 / 导出 | |
| bounce | 并轨 | 音频语境中指将处理结果渲染并合成为新的音频内容；与 `export`（导出）区分 |
| save / load | 保存 / 载入 | 统一使用“载入”，不用“加载” |
| enable / disable | 启用 / 禁用 | |
| show / hide | 显示 / 隐藏 | |
| preferences | 首选项 | |
| shortcut | 快捷键 | |
| dialog | 对话框 | |
| control surface | 控制界面 | 硬件控制器集成 |

## 保留原文

`Ardour`、`MIDI`、`JACK`、`VST`、`LV2`、`VAMP`、`Lua`、`DSP`、`CPU`、`XML`、`JSON`、`FLAC`、`WAV`、`AIFF`、`MP3`、`VCA`、`BBT`、`BPM` 以及插件和硬件名称保持原文。快捷键中的 `<Primary>`、`%1`、`%2`、`%s`、`%d`、`%n` 等格式化标记不得翻译、删除或改动。
