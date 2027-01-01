# MATLAB 算例与求解器

- 项目根目录是 MATLAB 代码根目录。`ProjectName.m` 读取指定论文 `02_PAPER/<paper>/config/case_list.json` 中的算例入口，按清单顺序运行，并将汇总和跨算例图件保存到 `result/<paper>/`。`ProjectName_case*.m` 展示算例步骤并调用包函数，保持入口简洁。
- `+ProjectName_core/` 保存物理模型、数学模型、核心算法、求解和论文指标；`+ProjectName_utils/` 保存 MC、IO、绘图、缓存、日志和进度工具；`+ProjectName_sota/` 保存对比方法。
- 共享实现进入按物理对象、数学内容、方法族或求解阶段命名的子包。包根目录仅放 README、简短分发函数或注册表。
- 清单条目填写项目根目录的函数名，省略 `.m`。函数接收项目根目录和论文目录名，返回算例汇总。
- 绘图时另读 [MATLAB 绘图规范](../+ProjectName_utils/+plotting/AGENTS.md)。

## Mac 设置

在 Apple Silicon 上安装原生 MATLAB R2025a 或更新版本及其支持的 Java。用 `computer('arch')` 核对架构，用 `which` 核对本项目实际调用的求解器接口。项目路径使用与磁盘一致的大小写，同一目录的文件名避免仅以大小写区分。

中文字体默认使用 Mac 的 PingFang SC 或 Windows 的 Microsoft YaHei。默认配置与显式指定的微软雅黑、苹方均按 `listfonts` 识别同一字体的中文或英文名称。项目需要统一字体时，在创建图窗前用 `setenv("PAPER_CHINESE_FONT", "字体名称")` 指定已安装字体，随后按下文示例读取配置。英文、数字和单位采用 Times New Roman。重新打开 FIG 后执行 `ProjectName_utils.plotting.apply_figure_profile(gcf)`，恢复导出时记录的中文标签字体。缺少原字体时先安装该字体，或从绘图脚本重新生成。跨平台复用脚本时，将图例、轴标签和混排命令中的固定中文字体改为 `profile.chineseFont`。

跨机打开可信 FIG 时，若原中文字体不可用，可明确指定需要替换的字体。以下命令在内存副本中把 Noto Sans SC 换成本机配置的中文字体，保留英文字体和绘图数据。

```matlab
fig = ProjectName_utils.plotting.open_figure_copy("mac_font.fig", "Noto Sans SC");
fig.Visible = "on";
```

核对轴标签、图例和单位后，用 `save_figure` 导出到新批次。图件清单的 `fontMapping` 记录原字体与目标字体。

## MATLAB 编码与平台

本节适用于全项目所有 `.m` 文件及其 MATLAB 调用的求解器接口。

- 最低支持 MATLAB R2025a，并考虑 Windows 与 Apple Silicon macOS。使用 `fullfile`、`filesep`、`ispc`、`ismac` 或 `computer`；机器路径集中在入口顶部配置，平台限定接口作为明确的可选适配。
- 使用 `projectRoot = fileparts(mfilename('fullpath'))` 构建绝对路径。外部命令中的路径显式引用；包含空格或中文的路径优先通过简短 `.m` 入口调用，避免很长的内联命令。
- 将算例名、入口、数据源、求解器、随机种子、输出目录、缓存、迭代次数和容差集中在入口顶部的 `config` 或 `caseConfig` 中。模型实现使用有名称的参数。
- 新增函数名采用有对象或操作含义的 lower snake case，结构字段采用 lower camel case；`methodStyle` 等已有公开接口保留其拼写。避免 helper、utils、misc、temp、test1、new_method 等含义不明的实现名称。
- 稳定的可复用函数接口使用 `arguments`，物理、维度和求解前提使用 `assert`。错误信息写明失败对象、原因及应检查的变量或路径。
- 核心模型函数标明对应推导位置，数学变量与 `01_IDEA/symbols.md` 保持一致；算例入口说明所计算的电气量和运行条件。
- 求解失败、依赖缺失和不可行如实报错，保留真实求解状态和足够的错误上下文，不用静默异常处理掩盖。必要依赖直接加载，采用成熟接口和文件格式解析库。
- 算例整体进度写入终端；局部长耗时函数使用 `ProjectName_utils.ui.create_task_waitbar`。
- 所有 MATLAB 图窗、坐标区和导出背景固定为白色，文字保持可读，图例采用无边框、透明背景。图例优先放在图内，选择合适的位置和行列数，避免大范围遮挡结果曲线、峰值及不确定性区间；图内无法合理放置时可放在图上方或下方。通过 `create_figure`、`apply_white_background` 和 `save_figure` 实施，显式将图窗 `Theme` 设置为 `"light"`。
- 所有保存的 `.fig` 文件，其图窗 `Visible` 属性必须为 `'on'`。每次保存前显式设置该属性，批处理创建的隐藏图窗也遵守此要求。

## 求解器

- SDP、SOCP 和清晰的凸模型优先使用 `CVX + MOSEK`；LP、QP、MILP、MIQP 及可写成 LP/QP/QCP 的 SCA 子问题直接使用 `Gurobi`。
- 标准锥形式适合直接接口时使用 `MOSEK`；MATLAB 内置求解器用于小规模诊断或明确的对比。遗留复现和确有需要的非凸模型可采用单独的 GAMS 适配。
- 通过 MATLAB 路径上的实际接口确认依赖，不能仅依据安装目录判断。检查 `cvx_begin`、`mosekopt` 和 `gurobi` 的可见性；CVX 启动后再次确认接口。
- 不同模型类别先确认数学形式及求解器能力，再选择接口。记录求解器族、版本、容差、实际状态和 MATLAB 接口可见性。
- 正式流程避免强制依赖 Windows 专属可执行文件、x86 专属构建、本机许可路径或 GAMS。

作者选择运行算例后，可在项目根目录的 MATLAB 中使用：

```matlab
ProjectName
ProjectName_case33bw
ProjectName_case123
```

## 关键目录职责

每次调用算例入口都新建一个运行目录。单个算例返回的 `runSummary` 和成功、失败清单均含 `paperId` 与 `runId`。跨算例汇总另有自己的运行编号，并列出各算例的运行编号和清单路径。旧结果可原位引用。切换到新版后，读取运行摘要的脚本应使用返回的 `runManifestFile` 和 `resultDir`，用 `paperId` 和 `runId` 定位本次运行。旧版的 `claim` 与 `evidenceId` 由论文结论和项目证据索引接管。

`ProjectName_case33bw.m` 和 `ProjectName_case123.m` 分别给出 33 节点和 123 节点配电网算例的入口结构，涵盖配置、输入检查、进度跟踪、本文方法、对比方法、指标汇总和图表导出。`data/` 当前只有目录说明。实际项目需要放入网络和运行数据，并在对应 MATLAB 包中补齐模型计算、对比方法、指标和绘图实现。

在 `02_PAPER/<paper>/config/case_list.json` 中按运行顺序填写算例函数名，格式为 JSON 字符串数组，函数名无需附加 `.m`。增加论文或调整算例时，编辑该论文的清单。 [示例算例清单](../02_PAPER/01_main_study/config/case_list.json)

在 MATLAB 项目根目录调用 `ProjectName("01_main_study")`。入口先核对所选论文的清单，再依次运行其中登记的算例，将汇总写入 `result/<paper>/project/<runId>/project_summary.txt`。`ProjectName` 不带参数时使用模板示例论文。需要单独运行一个算例时，可调用 `ProjectName_case33bw(pwd, "01_main_study")`。

`ProjectName.m` 还为跨算例图表预留 `result/<paper>/project/<runId>/figures/`。当前示例入口生成流程状态和输出路径，运行状态为 `scaffold`。摘要和运行记录的布局见[示例结果目录](../result/01_main_study/README.md)。

`+ProjectName_core/` 放定义本文贡献的核心代码，例如物理模型、数学模型、核心算法、求解器封装和论文主指标。

`+ProjectName_utils/` 放支撑代码，例如目录创建、summary 输出、随机种子、缓存读写、流程跟踪、局部长耗时进度条和绘图导出。绘图工具放在 `+ProjectName_utils/+plotting/`。

`+ProjectName_sota/` 放对比算法和基线实现。对比方法应和本文方法共用同一数据、指标和约束条件。

正式可复用代码按“核心代码、支撑代码、对比算法”三类进入对应 MATLAB 包目录，并继续放入有语义的子包。包目录根部只保留 README、短调度入口或注册表。

- 核心代码进入 `+ProjectName_core/+<物理对象或流程阶段>/`，例如网络模型、潮流模型、优化建模、风险指标、收敛诊断。
- 支撑代码进入 `+ProjectName_utils/+<支撑流程>/`，例如 `+io/`、`+mc/`、`+plotting/`、`+cache/`、`+logging/`。
- 对比算法进入 `+ProjectName_sota/+<算法族或基线名称>/`，每个基线保留自己的实现、参数说明和适配入口。

子包名和新增 `.m` 文件名应表达实际工程对象、数学操作或流程步骤，例如 `build_power_flow_model.m`、`solve_dispatch_subproblem.m`、`evaluate_voltage_risk.m`、`export_case_summary.m`；`methodStyle` 等已有公开接口保持拼写。正式代码中应避免 `helper.m`、`utils.m`、`misc.m`、`temp.m`、`test1.m`、`new_method.m` 这类职责不清的名称。

## 图表证据包

所有 `.fig` 文件中保存的图窗 `Visible` 属性必须为 `'on'`。统一导出函数在 `savefig` 前显式设置该属性，确保保存的图窗可直接打开查看。

MATLAB 绘图统一使用白色背景，坐标轴和文字使用黑色。新图通过 `ProjectName_utils.plotting.create_figure` 创建，已有图可调用 `ProjectName_utils.plotting.apply_white_background(fig)`；正式图和诊断图导出前均重新设置白底，PNG、SVG、PDF、TIFF 和 FIG 保持一致。MATLAB R2025a 及后续版本显式将图窗 `Theme` 设置为 `"light"`，背景和文字使用明确的对象颜色设置。

正式数值结果图由 MATLAB 导出源图、预览图、矢量图、绘图数据、追溯记录和检查报告。默认同时导出 `.pdf`，期刊需要 `.eps` 或 `.tiff` 时可通过同一导出函数指定。

出图规则的优先级固定为：

```text
数据真实性 > 可追溯性 > 黑白可辨识 > 字号可读性 > 排版尺寸 > 美观
```

图中如有数据筛选、变换、对数轴零值替代或异常点剔除，在绘图数据、追溯记录和检查报告中说明处理方法。

每个算例都有自己的图表目录：

```text
result/<paper>/<case>/<runId>/figures/
```

正式图统一通过：

```matlab
ProjectName_utils.plotting.save_figure(...)
```

默认图表配置为 `ProjectName_utils.plotting.figure_profile("ieee")`。`create_figure()` 默认以 `8.89 cm` 单栏宽度打开可见图窗，也可显式选择 `half-column`、`single-column` 或 `double-column`。选定初始布局后，由作者手动调整长宽比、坐标区、图例和留白。批处理可以设置 `Visible="off"`，保存的 `.fig` 打开时图窗可见。`save_figure` 导出后默认关闭源图窗，指定 `CloseFigure=false` 可保留源图窗及其原有的可见状态。导出默认保留当前尺寸，并在 manifest 中记录实际宽高。设置 `ApplyProfileSize=true` 时按 `targetLayout` 重置尺寸。双栏论文中的单栏图和跨栏图正常使用 10 pt，包括坐标轴刻度、轴标签、图内标注、色条及图例。所有图中文字在最终排版尺寸下最小为 8 pt。确需缩小字号时显式设置 `FontSizePt` 并记录，插图缩放后同步核对实际字号。目标期刊给出更具体要求时，以目标期刊为准。

同一项目内折线图的 x、y 轴网格线统一同时开启或关闭，默认关闭，次网格线关闭。在 `+ProjectName_utils/README.md` 记录选择，并同步 `figure_profile.m` 中的 `lineGrid`，创建与导出时使用同一设置。英文、数字及单位使用 Times New Roman，中文使用 `profile.chineseFont`；纯中文对象显式指定字体，中英文混排用 TeX 字体分组分别包裹。所需字体须已安装，导出时保留中文字体设置。

```matlab
profile = ProjectName_utils.plotting.figure_profile();
ylabel(ax, "{\fontname{" + profile.chineseFont + "}有功功率}{\fontname{Times New Roman} (MW)}", ...
    'Interpreter', 'tex', 'FontSize', 10);
% 图例标签采用相同的字体包裹方式。
ProjectName_utils.plotting.place_legend(ax, Interpreter="tex");
```

字体包裹方式采用 [MATLAB TeX 文字标记](https://www.mathworks.com/help/matlab/ref/text.html)中的 `\fontname` 分组。刻度标签混排时设置 `TickLabelInterpreter="tex"`。

绘图接口按 MathWorks 官方的[名称值参数验证](https://www.mathworks.com/help/matlab/matlab_prog/validate-name-value-arguments.html)、[图形默认属性](https://www.mathworks.com/help/matlab/creating_plots/default-property-values.html)、[图例属性](https://www.mathworks.com/help/matlab/ref/matlab.graphics.illustration.legend-properties.html)和[图窗属性](https://www.mathworks.com/help/matlab/ref/matlab.ui.figure.html)维护。图例与色条的 `FontSize` 直接使用 point 单位；图窗采用 `Theme="light"` 和明确的白色背景，导出时指定相应背景颜色。

每张正式图至少生成：

- `.fig`：MATLAB 源图。
- `.png`：预览图，正式图不低于 300 dpi，诊断图不低于 200 dpi。
- `.svg`：矢量图。
- `*_plot_data.csv`：折线图、柱状图、散点图等同步导出绘图数据；概率密度图还要导出 histogram bin 和叠加 PDF 曲线采样点。
- `figure_manifest.jsonl`：每张图一行的追溯信息。
- `figure_check_report.md`：自动检查和人工复核项。

正式图导出前必须明确：

- 读者看图后能够直接回答的工程问题。
- 图中展示的工程对象、物理量、控制动作或工程决策。
- 图中可以直接看到的问题、方法作用、方法差异或工程效果。
- 代表性对比方法及其相同输入、约束、信息和运行条件。
- 这张图在完整算例故事中承担的作用。
- 本图回答的科学问题。
- 数据文件、字段含义、单位、维度和预处理状态。
- 全局视觉编码。
- 目标排版尺寸，默认使用 `single-column`，即 IEEE 双栏论文中的一栏宽度。
- 运行命令、关键参数和随机种子，或明确写 `not_applicable`。

正式数值结果图向 `save_figure` 传入非空 `PlotData`。诊断图可省略。无数值数据的机理示意图和流程图单独制作并保留源文件。简单图的 `claimId` 和 `figurePlanId` 可直接写在[本篇主线](../01_IDEA/01_main_study/story.md)中，研究者核对结果后才登记 E 编号。

`ProjectName_utils.plotting.save_figure` 会检查图表元信息。缺少 `readerQuestion`、`engineeringObject`、`visibleResult`、`comparedMethods`、`storyContribution`、`claimId`、`figurePlanId`、`sciQuestion`、`metric`、`dataFiles`、`dataDescription`、`visualEncoding`、`targetLayout`、`command`、`keyParams` 或 `randomSeed` 时，不允许导出正式图。旧项目遗留的 `contractVersion`、`evidenceRole`、`physicsReproduction` 字段由导出器接收并原样保存，不再检查。

规划主要算例图时，先明确读者需要判断的工程问题，再按[绘图规范](plotting.md#从高水平期刊学习科研绘图)查阅同类高水平论文的原图、图注和结果分析。比较同行如何选择电气量、安排子图和展示工况差异，在本篇主线或[图表计划](../01_IDEA/01_main_study/figure_plan.md#原文图件参考与绘图设计依据)中记录参考论文、图号、采用的表达方式及理由。图件难以读懂时，先检查展示变量和比较方式，再调整视觉样式。

先写完整算例故事，再生成图清单。按本文主张选取物理复现、灵敏度、约束作用、方法组成、运行时间或边界分析图。查阅原图时留意对比方法的分组、方法组成是否单独成图、坐标轴与图例写法，以及跨算例或运行时间的比较条件。

绘制参数变化分析图或灵敏度分析图前，先查同类期刊论文比较的参数、参数范围、步长、归一化方式、默认值和横轴组织方式。参数选择应回应具体工程问题；本文采用不同设置时，在研究笔记、manifest 或图注草稿中说明技术原因。

减少低信息量、低密度直方图和折线图。每张图应提供新的定量比较或工程判断；少量数值、重复趋势或正文已经完整说明的结果优先写入表格、正文或图注。折线图用于展示有意义的时序、变化关系或空间差异，直方图用于展示与结论相关的分布特征。根据内容选择便于读取结果的尺寸和布局，保持数据的实际含义。

同一方法或类别的颜色、线型、marker、灰度和 hatch 在 `ProjectName_utils.plotting.methodStyle` 中统一登记。主图和 SOTA 对比图中，本文方法默认图例写成 `本文方法`，外部方法默认只写论文来源名，例如 `Pappu2017`。本文方法组成或约束作用对比图中，完整方法写成 `本文原始方法`，变体写成 `去掉网络约束`、`去掉源荷不确定性建模` 这类短标签。折线图优先使用 `ProjectName_utils.plotting.plot_method_line`，通过稀疏 marker 避免节点或时间点过密。图例优先放在图内空白区域，可调用 `ProjectName_utils.plotting.place_legend(ax)` 使用自动 `best` 位置；根据条目数量、标签长度和曲线分布调整位置、行列数及排列方向，避免大范围遮挡结果曲线、柱形、峰值和不确定性区间。图内无法合理放置时，可使用 `Location="northoutside"` 放在图上方，或使用 `Location="southoutside"` 放在图下方，并设置合适的 `NumColumns`。图例采用 `Box="off"`、`Color="none"`，创建和导出时均保持无边框、透明背景。方法区分同时使用颜色、线型和 marker，方便彩色与黑白出版。

### 图组叙事和方法标注

模板的正式出图默认服务于论文的算例分析或实验结果部分，不默认生成原理说明图、方法结构图或算法流程图。算例介绍需要的测试系统、源荷时序、概率分布、场景集和样本特征图，可以先于结果图出现。

正式结果图围绕本文的工程问题组织。交代结果对应的条件，显示电气量、运行约束或决策的变化。评价方法优劣时在同一条件下直接比较。已有图表足以支持判断时，结束该项分析。

主图展示能检验论文结论的电气量、运行约束或决策结果。流程检查和完成度统计留在运行记录中。研究模型精度时，给出同一工况下的参照值和误差。灵敏度、计算时间和极端工况分析按研究问题选用。

外部 SOTA 或 baseline 对比应直接展示电压、功率、电流、能量、备用、成本、风险、越限、设备动作或工程决策等具体结果。图例和 caption 使用论文来源命名，例如 `Pappu2017` 或 `AuthorYear`，并在 manifest、caption 或 `01_IDEA/evidence_map.md` 中登记来源。

本文方法组成或约束作用对比图比较本文方法的完整形式及对应变体。完整方法写成 `本文原始方法`，变体写明去掉或改变的约束、模型或处理，并解释其工程影响。英文稿中，主图和 SOTA 对比中的 `本文方法` 使用 `Proposed method`。外部方法对比与本文方法组成对比分别组织。

组合展示先分别输出独立子图，例如 `Fig05a`、`Fig05b`、`Fig05c`，再进入论文排版。

常见图型遵循以下约定：

- 结果值对比图：同时显示基准解和待比较方法。
- 误差图：聚焦待比较方法的误差。
- 跨数量级误差：使用对数纵轴，并在追溯记录中记录零值或负值处理阈值。
- 分布距离指标：按节点或逐点绘制，不只给平均值柱状图；带物理量纲的指标必须标单位。
- 概率密度对比图：以基准 histogram 为底，叠加各方法 PDF 曲线；每个代表点单独出图。
- 参数图：先查 SOTA 论文常比较的参数、范围、默认值和横轴组织；本文参数选择不同于 SOTA 常用设置时写明原因。

每张图生成后检查 `.fig/.png/.svg` 是否齐全、PNG 是否非空白、SVG 是否可读、CSV 是否与图中曲线一致、图例是否遮挡关键曲线、横轴标签是否过密、黑白显示是否可辨、结构化标签是否采用领域可读写法，以及异常点和对数轴处理是否已声明。

---

配色、线型和标记的区分推荐参考 [EasyPlot](https://github.com/Rimagination/easyplot)。本文方法默认使用项目选定的中国红 `#C3272B`，MATLAB RGB 为 `[195 39 43]/255`，按项目自定义颜色登记；本文原始方法及同族变体沿用该颜色，通过线型、标记和灰度区分。每个项目选定方案后，在 `+ProjectName_utils/README.md` 的“项目配色、线型与标记”一节记录参考来源、色带 ID、颜色值、方法与图例对应关系、线型、标记及其间隔；与 `methodStyle` 和实际图件同步维护。
