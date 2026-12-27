# 01_voltage_violations

本目录是配电网电压越限研究的示例稿件目录，对应 [算例结果目录](../../result/01_voltage_violations/README.md)。

## 写作目录与流程

中文草稿写作时同步确定英文章节标题，采用“中文标题（English Title）”形式，细化到正文二级标题；`#` 表示论文标题，`##`、`###` 分别表示正文一级、二级标题。模板预置二级标题填写位置，具体章节按研究内容组织。标题保持简练、准确，确定前查阅 TPWRS 或对应投稿期刊中对象、方法相近论文的标题用词、长度、层级及大小写习惯。作者稿的英文标题与草稿保持一致，标题修改时同步更新。

| 路径 | 内容 |
| --- | --- |
| `manuscript/paper_CN_draft.md` | AI 撰写的中文草稿，用于起步。作者稿出现后停止更新 |
| `manuscript/paper_CN_author.md`、`manuscript/paper_EN_author.md` | 作者稿，作者建立后出现。中英文逐段同时写作，各自使用原生表达，含义一致；是唯一的事实来源 |
| `manuscript/supplementary_CN.md`、`manuscript/supplementary_EN.md` | 支撑材料，作者稿出现后同步生成，只保留一个版本，作者直接修改。公式、图、表使用 S 编号 |
| `latex/main.tex` | LaTeX 正式稿入口，默认采用 IEEE PES Transactions 适用的 IEEEtran 模板 |
| `latex/Appendix.tex`、`latex/Supplementary.tex` | 附录和支撑材料，各自可独立编译 |
| `latex/latexmkrc` | Overleaf 跨文档引用所需的编译配置，保留在 `latex/` 根层 |
| `latex/references.bib` | 当前论文引用的 BibTeX 条目 |
| `latex/figures/` | 正式稿实际使用的图片 |
| `latex/` 下的 `.cls`、`.sty`、`.bst` 等文件 | 正式稿需要的期刊模板与排版文件 |
| `formatting_rules.md` | 默认模板来源、公式标点、段落衔接和常见排版规则 |
| `config/case_list.json` | 本论文的算例入口及运行顺序 |
| `config/`、`revision/` | 论文配置与返修材料 |

用户说“写论文”或“修改稿件”时，先撰写 `manuscript/paper_CN_draft.md`，AI 不单独生成英文草稿。作者主导写作后，中英文作者稿逐段同时推进：作者给出逻辑流由 AI 写段落，或 AI 先写、作者再调整，都可以。每次修改同步两份稿件的技术内容、公式、符号、图表编号、数值、引用键、成立条件和结论，两种语言各用专业表达。作者稿出现后同步生成中英文支撑材料。起草或修改某一章节前，先查看 `03_REFERENCE/corpus/<paper>/写作语料.md` 中对应章节的条目。

只有用户明确要求组织 LaTeX 稿件时，才依据 `manuscript/paper_EN_author.md` 撰写或修改 `latex/main.tex`，依据 `supplementary_EN.md` 撰写 `Supplementary.tex`，较长的推导放入 `Appendix.tex`。已有 LaTeX 文件、Overleaf 配置或 Markdown 稿件完成均不自动触发转稿。转稿后继续维护 Markdown 作者稿，LaTeX 正文的实质修改同步回中英文作者稿。重要模型、公式、符号和结论变化同步到研究笔记与 `01_IDEA/` 中的对应材料。

`latex/` 包含独立编译所需的正文、附录、支撑材料、参考文献、图片及模板文件，引用路径相对于该目录，避免依赖本机绝对路径或目录外文件。默认使用官方 `IEEEtran.cls` 的期刊模式及 `IEEEtran.bst` 文献样式，主文件为 `main.tex`，默认编译器为 pdfLaTeX。正文需要引用附录或支撑材料中的公式、图表时，取消 `main.tex` 中 `\externaldocument` 的注释，并使用同目录的 `latexmkrc`。模板来源及排版约定见 [formatting_rules.md](formatting_rules.md)，写作和转稿时一并读取。目标期刊有明确的其他要求时，采用其模板与编译设置。

Git 跟踪 Markdown、LaTeX、BibTeX、模板文件和稿件用图，忽略 LaTeX 编译中间文件。与 Overleaf 同步的文件范围为 `latex/` 内的稿件材料；`latex/` 对应 Overleaf 项目根目录。同步前获取对方最新修改并处理冲突，确认后再提交和推送。

正式用图从 `result/<paper>/<case>/<runId>/figures/` 导出后复制到 `latex/figures/`，保留可核查的文件名，并随稿件版本保留图件来源与稿件图片路径。更新图表时同时更新稿件副本。计算数据、FIG、manifest 和检查报告继续保存在结果目录。

`03_REFERENCE/` 保存文献原文、阅读记录和收集的引用信息；`latex/references.bib` 维护当前论文使用的条目。中英文 Markdown 稿件中的引用键与该文件一致，LaTeX 转稿时沿用英文作者稿的引用键。

## 材料分层

| 层级 | 文件或目录 | 用途 |
| --- | --- | --- |
| 研究论述（按需） | `ProjectName_note.md` | 当前工程缺口的需求、紧迫性、现有方法的后果、方法机理和结果 |
| 研究版本 | `ProjectName_changelog.md` | 研究内容的实质修改及版本依据 |
| 结论与推导 | `01_IDEA/<paper>/claims.md`、`derivation.md`、`symbols.md` | 结论编号、公式、假设、单位和代码映射 |
| 证据与边界 | `01_IDEA/evidence_map.md`、`research_trace.yaml`、`result/` | 登记结果、run manifest、失败路线和适用边界 |
| 文献材料 | `03_REFERENCE/Powerlit相关论文本地地址.md` | 至少 40 篇高水平非中文相关文献、完整书目信息、用途、全文位置及获取状态 |
| 专业术语 | `03_REFERENCE/专业术语表.md` | 中英文表达、定义、适用条件和来源 |
| 写作语料 | `03_REFERENCE/corpus/<paper>/写作语料.md` | 同类论文的专业表达、论证顺序和各章节写法 |
| 对外叙事参考（按需） | `ProjectName_blog.md` | 叙事顺序参考，不作为证据或论文现成措辞 |
| 论文档案 | `02_PAPER/<paper>/config/paper-profile.yaml` | 保存目标期刊、语言、读者层次和预备知识 |
| 返修工件 | `02_PAPER/<paper>/revision/` | 保存审稿意见、真实缺口、修改动作、证据需求与回复状态 |

Introduction 和 Contributions 从研究档案、结论、推导、登记结果和文献重新组织。`ProjectName_blog.md` 中的项目判断即使表达完整，也要再次核对适用范围、证据来源和证据状态，不轻量改写后直接进入稿件。作者经验、工程直觉和未登记观察作为 `尚未验证` 的研究问题。

正文、图注、审稿回复和作者侧说明遵守根目录 [AGENTS.md](../../AGENTS.md) 和 [02_PAPER/AGENTS.md](../AGENTS.md) 的表达、写作与返修规则。

正式数值结果图来自 `result/<paper>/<case>/<runId>/figures/` 或跨算例的 `result/<paper>/project/<runId>/figures/`，并由 `ProjectName_utils.plotting.save_figure` 导出 FIG、PNG、SVG、绘图数据、manifest 和检查报告。默认 IEEE 配置同时导出 PDF。正式导出时传入非空 `PlotData`。结果核对后在 `01_IDEA/evidence_map.md` 登记来源，再由本篇结论引用。

## 作者配置

仓库只跟踪示例文件：

```text
02_PAPER/<paper>/config/author-profile.example.yaml
```

本地使用时复制为 `02_PAPER/<paper>/config/author-profile.yaml`。真实文件可能含个人信息，由 `.gitignore` 排除。

## 论文档案

复制 `02_PAPER/<paper>/config/paper-profile.example.yaml` 为 `02_PAPER/<paper>/config/paper-profile.yaml` 并纳入项目版本控制。研究目的见[本篇主线](../../01_IDEA/01_voltage_violations/story.md)，适用条件和证据见[本篇结论](../../01_IDEA/01_voltage_violations/claims.md)。
