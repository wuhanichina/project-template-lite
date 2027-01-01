# +ProjectName_utils

Non-core utilities for the project template.

Keep this package for implementation support that should not define the paper's core contribution:

- `+mc/`: Monte Carlo seeds, sampling helpers, empirical validation drivers, and cache keys.
- `+io/`: directory creation, result export, summary writing, table IO, and cache IO helpers.
- `+workflow/`: case-run preparation, terminal step tracking, and run finalization helpers.
- `+ui/`: local task progress UI for long-running package functions such as Monte Carlo or batch scenario evaluation.
- `+plotting/`: paper figure style and export helpers. Formal figures should use
  `figure_profile`, `create_figure`, `methodStyle`, `plot_method_line`,
  `place_legend`, and `save_figure`, and should be written to
  `result/<paper>/<case>/<runId>/figures/`.
  Default `methodStyle` labels are Chinese placeholders with explicit physical
  meaning; translate them only after the manuscript language is fixed.

Add new utilities by support process, not as generic loose helpers. Good
subpackage names describe the workflow support they provide, such as `+cache/`,
`+logging/`, `+validation/`, or `+tables/`. File names should describe the
actual IO, export, plotting, sampling, or validation step they perform.

`save_figure` records traceability and does not decide the case-study story.
Formal exports must record the reader question, engineering object, visible
result, compared methods, story contribution, claim id, figure plan id,
scientific question, named metric, data files, field/unit/dimension
description, visual encoding, target layout, command, key parameters, and
random seed/status. Optional fields from older projects (`contractVersion`,
`evidenceRole`, `physicsReproduction`) are accepted and stored without
validation. Pass nonempty `PlotData` for formal numerical figures. Only diagnostics may omit it.
Plan the reader-facing engineering story in the paper’s `story.md` or optional `figure_plan.md`
and follow `+ProjectName_utils/+plotting/AGENTS.md`. Keep data transformations,
excluded points, and log-axis zero handling explicit in the manifest and check
report.

The default figure profile is `ieee`. `create_figure()` starts at one-column
width and opens visibly for manual adjustment. The author may select `half-column`, `single-column`, or
`double-column`, then adjust the aspect ratio, axes, legend, and spacing
manually. `save_figure` preserves the current figure dimensions by default and
records the actual width and height in the manifest; set
`ApplyProfileSize=true` only when an explicit reset to the selected layout is
wanted. Batch jobs may create figures with `Visible="off"`. `save_figure`
closes the source figure by default. Set `CloseFigure=false` to retain it with
its original visibility. Every saved `.fig` must store its
figure `Visible` property as `'on'`, explicitly set before `savefig`.
All figure text, including legends, normally uses 10 pt in two-column
manuscripts. The minimum is 8 pt at the final publication size. English text,
numbers, and units use Times New Roman; Chinese text uses `profile.chineseFont` (PingFang SC on macOS, Microsoft YaHei on Windows).
Set the font explicitly for Chinese objects and wrap mixed-language text in
TeX font groups with the appropriate interpreter. Required fonts must be
installed. The exporter preserves the selected Chinese font and checks font
availability for mixed-language labels.

Line plots use the same x- and y-axis grid setting throughout a project.
Both grids are off by default, with minor grids off. Record the project choice
in the project style table below and update `figure_profile.lineGrid` consistently.
Legends have transparent backgrounds and no borders. Prefer space inside the
axes, adjusting position and column count to avoid covering results; use the
space above or below the axes when necessary.

Template maintenance uses static checks. Create or run image tests, plotting
demos, and sample exports only when explicitly requested by the author.
The IEEE profile also exports PDF by default and records preview resolution,
accepted submission formats, and the requirement to distinguish methods by
color, line style, and markers.

Prefer adding shared helpers to this package instead of creating a separate
`scripts/`, `tools/`, or parallel utility folder. Create a new folder only when
the project author explicitly chooses that organization.

Do not put model formulation, solver logic, contribution-defining algorithms, or SOTA baseline implementations here. Those belong in `+ProjectName_core/` and `+ProjectName_sota/`.

## 项目配色、线型与标记

推荐参考 [EasyPlot](https://github.com/Rimagination/easyplot) 及其[色带目录与来源说明](https://github.com/Rimagination/easyplot/blob/main/references/palette-library.md)选择配色和区分方式。每个项目选定方案后在此记录，并同步到 `ProjectName_utils.plotting.methodStyle` 和实际绘图调用。相关图件使用固定的组别顺序及对象映射。

| 项目 | 选定内容 |
| --- | --- |
| 方案状态与选定日期 | 本文方法沿用模板默认中国红。各项目在此记录选定方案及日期 |
| 参考来源及版本或查阅日期 | 模板于 2026-11-01 采用作者指定的中国红 `#C3272B`。其他配色可参考 [EasyPlot 色带记录](https://github.com/Rimagination/easyplot/blob/main/assets/palettes.json) |
| 色带名称及准确 ID | 本文方法采用项目自定义中国红 `#C3272B`；其他方法按项目需求选定 |
| 适用图型与图件 | 【折线图、柱状图、网络图、热图及相关图号】 |
| 方法或类别的固定顺序 | 【填写与图例一致的顺序】 |
| 连续色带的范围、归一化与中心值 | 【适用时填写数值范围、线性或对数尺度及中心值】 |
| 折线图 x、y 轴网格线 | 默认同时关闭，`figure_profile.lineGrid="off"`；项目如选择开启，统一改为 `"on"` 并更新全部折线图；次网格线关闭 |
| 图中文字字体 | 英文、数字和单位使用 Times New Roman，中文使用 `profile.chineseFont`；混排文字使用 TeX 字体分组包裹 |

| 方法或类别 | `methodStyle` 键 | 图例名称 | HEX 与 MATLAB RGB | 线型 `LineStyle` | 标记 `Marker` | 标记间隔或 `MarkerIndices` | 灰度或填充图案 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 本文方法 | `proposed` | 本文方法 / Proposed method | `#C3272B`，`[195 39 43]/255` | `-` | `s` | 最多 30 个等间隔位置，由 `plot_method_line` 设置 | 灰度 `0.20`，填充图案 `/` |
| 本文原始方法 | `proposed_original` | 本文原始方法 | `#C3272B`，`[195 39 43]/255` | `-` | `s` | 最多 30 个等间隔位置，由 `plot_method_line` 设置 | 灰度 `0.20`，填充图案 `/` |
| 去掉网络约束的变体 | `proposed_without_network_constraints` | 去掉网络约束 | `#C3272B`，`[195 39 43]/255` | `--` | `v` | 最多 30 个等间隔位置，由 `plot_method_line` 设置 | 灰度 `0.55`，填充图案 `.` |
| 去掉源荷不确定性建模的变体 | `proposed_without_uncertainty_model` | 去掉源荷不确定性建模 | `#C3272B`，`[195 39 43]/255` | `-.` | `x` | 最多 30 个等间隔位置，由 `plot_method_line` 设置 | 灰度 `0.75`，填充图案 `+` |
| 【待选定】 | 【待填写】 | 【待填写】 | 【待填写】 | 【待填写】 | 【待填写】 | 【待填写】 | 【适用时填写】 |

首次正式出图前完成记录，按最终版面尺寸检查曲线、图例及标记是否清楚。同一对象在不同算例和图件中保持一致；调整方案时同步更新文档、代码和受影响的图件。
