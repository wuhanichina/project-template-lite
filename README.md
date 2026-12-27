# project-template-lite

**简体中文** · [English](README.en.md)

**面向电力系统研究的轻量级 MATLAB 项目模板**

*A lightweight MATLAB template for reproducible power systems research.*

Version: 2026.12.27

[![Use this template](https://img.shields.io/badge/Use_this_template-2da44e?style=for-the-badge&logo=github&logoColor=white)](https://github.com/wuhanichina/project-template-lite/generate) · [MIT License](LICENSE)

> 让每张图表都能追溯到生成它的代码和数据，让每个研究结论都有据可查。

从研究构思到论文投稿，这套模板帮助你和合作者整理代码、数据、算例和稿件，也方便 AI 助手参与研究。

- **复现实验**：区分原始输入、可重建的缓存和正式结果，记录运行环境与参数。
- **追溯结论**：从论文中的关键结论找到对应的算例、运行脚本和结果文件。
- **协作交接**：记下方法取舍、修订原因和待解决的问题，方便后来者接手。

[📝 版本更新记录](#版本更新记录) · [📌 使用场景](#使用场景) · [🚀 三分钟上手](#三分钟上手) · [🧩 模板管理哪些材料](#模板管理哪些材料) · [🛠️ 常见任务怎么做](#常见任务怎么做) · [🔁 推荐使用流程](#推荐使用流程) · [📂 目录结构](#目录结构) · [🤖 AI 助手兼容](#ai-助手兼容) · [🧪 运行环境与验证](#运行环境与验证) · [✅ 提交前检查清单](#提交前检查清单) · [冷数据归档](#冷数据归档) · [🔒 使用约定](#使用约定)

---

## 版本更新记录

页首标明当前模板版本。此处保留最近 10 个日期版本，同一天的修改合并记录。各项目在自己的 `README.md` 中记录同步到的模板版本，下次同步时核对两个版本之间的差异。

- 2026-12-27　项目用一份总体构想维护长期方向，每篇独立记录研究问题和结论。算例按运行批次保存，项目证据索引供各篇引用。精简论文配置，按需维护推导、符号、图表计划和研究笔记。新增可选的 [AI Roundtable 多 AI 讨论与 PowerLit MCP 原文查证](tools/discuss.md)，明确各系列的型号和推理强度要求。区分日常归档和投稿归档，续传时核对分卷大小和摘要。统一改名检查和正式数值图的数据要求。
- 2026-12-23　新增 [GitHub 推送与核验指南](github-import/README.md)和离线准备脚本。区分常规推送、连接器提交及私有空仓的一次性历史导入，补充标签核验与失败恢复。
- 2026-12-21　新增英文快速入门和语言切换，明确双语同步规则，补充项目改名检查与论文配置说明。补充 GitHub 模板创建入口和软件工程模板链接，说明本地复制、已有项目同步和 MIT 许可范围。
- 2026-12-17　补充[从高水平期刊学习科研绘图](+ProjectName_utils/+plotting/AGENTS.md#从高水平期刊学习科研绘图)的要求，在[图表计划](01_IDEA/01_voltage_violations/figure_plan.md#原文图件参考与绘图设计依据)中增加原图对照表和机组启停示例。
- 2026-12-16　新增可选的[冷数据归档工具](tools/README.md)。支持按论文和算例编制清单、去重分卷、上传 Google Drive、按原路径恢复及独立校验。保留本地文件，正式计算沿用原有输入目录。
- 2026-12-08：在 `03_REFERENCE/项目禁用词表.md` 末尾单设频次上限表，对常识渲染、切口偏窄与术语堆砌三类高频表达设定位置与频次上限；以对照表细化 `readership` 三档在开篇、术语交代、公式位置与结果落点上的具体写法（以 `specialist` 专业底盘逐层扩展至 *Applied Energy* 等能源综合刊与 *Nature* 系列）；同步更新 `AGENTS.md` 与 `README.md` 的引用说明、禁用词自检修正和表格排版。
- 2026-12-04：补齐近期版本记录，校正示例算例的编号和结果路径、证据状态、文献计数及绘图参数说明；明确只读审阅或要求暂不改文件时先逐项报告、不直接修改；区分中英文期刊引言末尾章节安排的写法（英文期刊及面向英文期刊的中文初稿必须写出，中文期刊不写）。
- 2026-12-03：明确摘要和结论需交代核心科学发现及其对系统运行或规划的意义，规定论文使用公开的专业名称并将内部代号留在研究档案，要求及时修正稿件中的错字、编号和排版问题。
- 2026-12-02：细化写作前的语料查阅与术语检索、摘要和引言的内容取舍、算例分析的重点及图组与子图编号顺序；明确避用电力系统歧义词与生造词，禁止节外生枝、喧宾夺主及渲染常识和琐碎建模细节。
- 2026-12-01：补充信息顺序、术语复现、指代和段落衔接要求，明确中英文分别采用各自的科技论文表达习惯。

---

## 使用场景

本模板适合刚开始成形、需要持续推进的 MATLAB 论文项目：

- 研究主要用 MATLAB 完成，包含建模、仿真、优化、数据分析或算例验证。
- 项目会反复修改，需要把代码、数据、结果、图表和论文材料放在同一套目录中维护。
- 研究结论需要有明确来源，读者能看到它由哪个脚本、哪份结果和哪条记录支撑。
- 项目需要交给师弟师妹、合作者或 AI 助手继续推进。

---

## 三分钟上手

1. **选择起点**。推荐点击 [Use this template](https://github.com/wuhanichina/project-template-lite/generate) 创建仓库，再克隆到本地。
   - **本地复制**：保留隐藏配置文件，排除 `.git/`，独立初始化 Git。
   - **已有项目**：对照模板版本按需同步，保留原仓库和项目约定。
   - **已有本地 Git 历史**：按[推送与核验指南](github-import/README.md)保留原提交和标签。首次导入请创建空仓，跳过 GitHub 模板初始化。
2. 把 `ProjectName` 替换为项目简称。研究笔记与博客是可选示例，按需保留或移除。
   - `ProjectName.m`
   - `ProjectName_case33bw.m`
   - `ProjectName_case123.m`
   - `ProjectName_note.md`
   - `ProjectName_blog.md`
   - `ProjectName_changelog.md`
   - `+ProjectName_core/`
   - `+ProjectName_utils/`
   - `+ProjectName_sota/`
3. 明确研究对象与当前工程缺口后，按 `03_REFERENCE/AGENTS.md` 检索目标期刊和相关高水平期刊（有 PowerLit 时先读取 PowerLit，再联网补充），核对工程动机及中英文表达；在 `03_REFERENCE/` 维护参考文献目录和专业术语表。具体项目至少收录 40 篇高水平非中文相关文献。在[总体构想](01_IDEA/vision.md)确认长期目标和论文分工。
   首批相关论文全文可读后，同步整理当前稿件的[写作语料](03_REFERENCE/corpus/README.md)，随全文增加更新。写作和返修时查阅对应章节的实例。已连接 PowerLit MCP 时可直接查库。参见[本机配置与讨论示例](tools/discuss.md)和[原文核对方法](03_REFERENCE/AGENTS.md#powerlit-与联网检索)。
4. 复制 `02_PAPER/<paper>/config/paper-profile.example.yaml` 为受版本控制的
   `paper-profile.yaml`，填写目标期刊、语言、读者层次和预备知识。
5. 在[本篇研究主线](01_IDEA/01_voltage_violations/story.md)确认研究目的、工程对象、范围和关键关系。
6. 在[本篇结论](01_IDEA/01_voltage_violations/claims.md)记录待检验问题和判断标准，取得证据后再引用编号。
7. 在推导中定义符号和单位。共用符号较多时使用 `01_IDEA/symbols.md`。
8. 把完整复现输入放入 `data/`，包括原始数据、算例文件、参数表和必要外部输入。
9. 在本篇主线中说明图表用途。复杂图组可单独使用[图表计划](01_IDEA/01_voltage_violations/figure_plan.md)。
10. 把正式计算写进根目录的 `ProjectName_case*.m`，把可复用函数放入对应 MATLAB 包目录。
11. 作者明确选择运行算例后，在 MATLAB 中进入项目根目录，执行对应入口，例如：

```matlab
ProjectName_case33bw
```

12. 核对结果后在项目证据索引登记来源，在本篇结论中引用证据。研究内容实质变化时写一句版本摘要。
13. 提交前执行作者选定的验证；执行冷启动验证时，临时移走或清空 `cache/`，确认
     `ProjectName` 或正式 `ProjectName_case*.m` 能只依赖代码和 `data/` 重新开始。

如果需要作者信息配置，复制 `02_PAPER/<paper>/config/author-profile.example.yaml` 为本地的 `author-profile.yaml` 后填写个人信息。真实 `author-profile.yaml` 保留在本地，不进入 Git。

### 批量替换项目名前缀

`ProjectName` 前缀出现在文件名、包目录名和每个函数体内的包限定调用（如 `ProjectName_utils.io.ensure_dir`）中，手工替换容易漏改并导致包调用报错。建议用下面的脚本一次性替换文件内容和文件/目录名。请在干净的新模板工作区执行，替换后按下方统一步骤检查。项目简称需是合法 MATLAB 名称：字母开头，只含字母、数字和下划线。

Windows PowerShell（在项目根目录运行）：

```powershell
$New = "Abc"   # 改成你的项目简称
$TextExtensions = @(".m", ".md", ".txt", ".tex", ".bib", ".yaml", ".yml", ".json")
$Utf8Strict = New-Object System.Text.UTF8Encoding($false, $true)
$Utf8NoBom = New-Object System.Text.UTF8Encoding($false)

if ($New -cnotmatch '^[A-Za-z][A-Za-z0-9_]*$') {
  throw "项目简称必须以字母开头，且只能包含字母、数字和下划线。"
}

# 1. 按 UTF-8 读取和写回文本；显式编码可兼容 Windows PowerShell 5.1
Get-ChildItem -LiteralPath . -Recurse -File -Force |
  Where-Object {
    $_.FullName -notmatch '[\\/]\.git[\\/]' -and
    $TextExtensions -contains $_.Extension.ToLowerInvariant()
  } |
  ForEach-Object {
    $Text = [System.IO.File]::ReadAllText($_.FullName, $Utf8Strict)
    $Text = $Text.Replace("ProjectName", $New)
    [System.IO.File]::WriteAllText($_.FullName, $Text, $Utf8NoBom)
  }

# 2. 重命名含 ProjectName 的文件和目录（自底向上，先深后浅）
$RenameTargets = @(Get-ChildItem -LiteralPath . -Recurse -Force |
  Where-Object {
    $_.FullName -notmatch '[\\/]\.git[\\/]' -and
    $_.Name -match 'ProjectName'
  } |
  Sort-Object { $_.FullName.Length } -Descending |
  Select-Object -ExpandProperty FullName)
$RenameTargets | ForEach-Object {
  $OldPath = $_
  $NewName = [System.IO.Path]::GetFileName($OldPath).Replace("ProjectName", $New)
  Rename-Item -LiteralPath $OldPath -NewName $NewName
}
```

macOS（在项目根目录用 Bash 运行）：

```bash
NEW=Abc   # 改成你的项目简称
[[ "$NEW" =~ ^[A-Za-z][A-Za-z0-9_]*$ ]] || { echo "项目简称格式无效"; exit 1; }

# 1. 替换文本内容；BSD sed 的 -i 需要空备份后缀
find . -type f \( -name '*.m' -o -name '*.md' -o -name '*.txt' -o \
  -name '*.tex' -o -name '*.bib' -o \
  -name '*.yaml' -o -name '*.yml' -o -name '*.json' \) \
  -not -path './.git/*' -exec sed -i '' "s/ProjectName/${NEW}/g" {} +

# 2. 重命名含 ProjectName 的文件和目录（自底向上）
find . -depth -name '*ProjectName*' -not -path './.git/*' -print0 | \
while IFS= read -r -d '' p; do
  mv "$p" "$(dirname "$p")/$(basename "$p" | sed 's/ProjectName/'"$NEW"'/g')"
done
```

Linux（在项目根目录用 Bash 运行）：

```bash
NEW=Abc   # 改成你的项目简称
[[ "$NEW" =~ ^[A-Za-z][A-Za-z0-9_]*$ ]] || { echo "项目简称格式无效"; exit 1; }

# 1. 替换文本内容；GNU sed 直接使用 -i
find . -type f \( -name '*.m' -o -name '*.md' -o -name '*.txt' -o \
  -name '*.tex' -o -name '*.bib' -o \
  -name '*.yaml' -o -name '*.yml' -o -name '*.json' \) \
  -not -path './.git/*' -exec sed -i "s/ProjectName/${NEW}/g" {} +

# 2. 重命名含 ProjectName 的文件和目录（自底向上）
find . -depth -name '*ProjectName*' -not -path './.git/*' -print0 | \
while IFS= read -r -d '' p; do
  mv "$p" "$(dirname "$p")/$(basename "$p" | sed 's/ProjectName/'"$NEW"'/g')"
done
```

### 核对改名结果

先检查 `git status --short`，暂存本次改名涉及的新旧路径和文本修改。以下命令适用于三个平台。第一条列出文件名残留，后两条分别检查暂存内容和工作区文本。方括号使检索表达式在替换后仍匹配原前缀。三条命令均应无匹配。另行核对尚未暂存的新文件。

```sh
git ls-files '*Project[N]ame*'
git grep --cached -n -I 'Project[N]ame'
git grep -n -I --untracked 'Project[N]ame'
```

算例名（如 `case33bw`、`case123`）按项目实际网络单独重命名。更新对应的 `<简称>_case*.m` 文件名、`local_case_config` 中的 `name` 和 `network`，并同步相关论文的 `config/case_list.json`、`result/<paper>/<case>/<runId>/` 和 `01_IDEA/` 中的引用。

---

## 模板管理哪些材料

| 对象 | 放置位置 | 交付要求 |
| --- | --- | --- |
| 总体构想 | `01_IDEA/vision.md` | 作者维护长期目标、核心判断、研究路线和各篇分工。 |
| 单篇研究主线 | `01_IDEA/<paper>/story.md` | 确认研究问题、最接近工作、关键关系与范围。 |
| 待验证结论 | `01_IDEA/<paper>/claims.md` | 用正向技术句记录结论编号、工程场景、证据编号、验证标准和当前状态 |
| 数学推导 | `01_IDEA/derivation.md` | 记录变量、假设、公式、近似、建模前提和输入数据 |
| 符号和单位 | `01_IDEA/symbols.md` | 统一论文符号、单位、维度和代码变量名 |
| 对外叙事参考 | `ProjectName_blog.md` | 用“起、承、转、合、升”讲清一个工程故事，证据约束留在研究档案和简短边界说明中，不作为证据索引或论文正文模板 |
| 研究笔记 | `ProjectName_note.md` | 解释当前工程缺口的现实需求、紧迫性、现有方法的后果、本文方法机理和结果的工程含义 |
| 研究版本 | `ProjectName_changelog.md` | 按日期倒序记录研究内容的实质修改和追溯入口 |
| 正式算例 | `ProjectName_case*.m` | 编排配置、输入检查、本文方法、对比方法、指标、结果和出图 |
| 核心代码 | `+ProjectName_core/` | 放贡献定义相关的模型、算法、求解和指标函数 |
| 支撑代码 | `+ProjectName_utils/` | 放 IO、MC、绘图、缓存、日志和流程跟踪工具 |
| 对比算法 | `+ProjectName_sota/` | 放基线方法和对比算法实现 |
| 复现输入 | `data/` | 保存正式计算从零开始运行所需的输入 |
| 中间缓存 | `cache/` | 保存可由 `data/` 和代码再生成的派生结果 |
| 结果证据 | `result/<paper>/<case>/<runId>/` | 保存正式结果、表格、日志、`run_manifest.json` 和图表证据包 |
| 论文材料 | `02_PAPER/<paper>/manuscript/`、`02_PAPER/<paper>/latex/`、`03_REFERENCE/` | 保存 Markdown 草稿和作者稿、支撑材料、LaTeX 正式稿、稿件用图、参考文献和阅读记录 |
| AI 助手规范 | 根目录及相关子目录的 `AGENTS.md` | 按目录维护全局编码、论文、文献和绘图规范 |

---

## 常见任务怎么做

| 任务 | 先看哪里 | 应修改哪里 | 完成信号 |
| --- | --- | --- | --- |
| 开一个新项目 | `README.md`、`01_IDEA/README.md` | `ProjectName*` 文件和三个 `+ProjectName_*` 包目录 | 项目简称、文件名、包名和调用引用一致 |
| 作者确认新论文后 | `01_IDEA/vision.md` | 对应论文的 `story.md`、`claims.md` | 确认目的、范围及与其他论文的关系。 |
| 增加正式算例 | 现有 `ProjectName_case*.m` | 新算例入口、所属论文的 `config/case_list.json`、`result/<paper>/<case>/<runId>/`、`evidence_map.md` | 算例可从 `data/` 从零开始运行并写出 `run_manifest.json` |
| 增加核心方法 | `01_IDEA/derivation.md` | `+ProjectName_core/+<对象或阶段>/` | 函数名表达物理对象、数学操作或求解阶段 |
| 增加对比算法 | `+ProjectName_sota/README.md` | `+ProjectName_sota/+<算法族>/` | 与本文方法共用数据、指标和约束条件 |
| 生成正式图 | `+ProjectName_utils/+plotting/AGENTS.md` | `+ProjectName_utils/+plotting/`、算例出图调用 | FIG、PNG、SVG、所选投稿格式、绘图数据、追溯记录和检查报告齐全 |
| 写论文或修改稿件 | `ProjectName_note.md`、`02_PAPER/AGENTS.md`、中英文 Markdown 稿件 | 先写 `02_PAPER/<paper>/manuscript/paper_CN_draft.md`；作者主导阶段在 `paper_CN_author.md` 和 `paper_EN_author.md` 中同时推进，并生成 `supplementary_CN.md`、`supplementary_EN.md`；只有明确要求组织 LaTeX 稿件时才依据英文作者稿转稿 | 中英文技术内容一致，重要结论能追到结论记录、公式、结果和证据状态 |
| 写对外介绍 | `ProjectName_blog.md`、`ProjectName_note.md` | `ProjectName_blog.md`，必要时同步 `story.md`、`claims.md` 或 `ProjectName_changelog.md` | blog 围绕一个工程问题连续推进，减少定位卡、路线标签和写作过程说明；项目判断仍可追到范围、证据来源和证据状态 |
| 投稿前复核 | `01_IDEA/evidence_map.md` | `ProjectName_note.md`、`ProjectName_changelog.md`、结果目录、稿件材料 | 证据、模型、指标、工程场景和结论表述一致 |
| 交接项目 | `ProjectName_note.md` | README、研究笔记、研究版本、想法文件、结果索引 | 合作者能从根入口复现或定位待补项 |

---

## 推荐使用流程

### 从已有项目迁移到本模板

把已有 MATLAB 论文项目整理到本模板时，可以直接使用这句提示词：

```text
请严格按照 project-template-lite 模板改造当前项目。
```

已有项目可沿用原目录。优先核对[研究材料的归属与迁移规则](01_IDEA/README.md#已有项目)，按作者确认的论文范围整理，保留历史材料和编号。已有综合规划承担总体构想时只保留一份。

### 从研究想法到待验证结论

1. 从 `01_IDEA/vision.md` 了解项目分工，按作者确认的 `01_IDEA/<paper>/story.md` 确定当前论文要回答的问题。
2. 在本篇 `claims.md` 中记录待验证判断、假设和判据。
3. 在 `01_IDEA/research_trace.yaml` 记录关键决策、分叉探索、失败路径、路线转向和未解决问题。
4. 需要综合解释多篇论文时，再编写 `ProjectName_note.md`。
5. 在 `ProjectName_changelog.md` 用当前日期写一句话版本摘要，并保持最新记录在最前。

### 从待验证结论到正式算例

1. 按本篇待检验问题选择工况、比较条件和指标。运行前无需分配证据编号。
2. 在 `ProjectName_case*.m` 编排正式算例流程。
3. 在 `data/` 放入从零开始运行所需的输入。
4. 在 MATLAB 包目录中实现核心方法、支撑流程和对比算法。
5. 运行算例后写入 `result/<paper>/<case>/<runId>/summary.txt` 和 `result/<paper>/<case>/<runId>/run_manifest.json`。

### 从正式算例到图表证据

1. 算例入口生成正式结果表、日志和图表输入数据。
2. 正式图通过 `ProjectName_utils.plotting.save_figure(...)` 导出。
3. 每张正式数值结果图写入源图、预览图、矢量图、绘图数据、追溯记录和检查报告。
4. 在项目索引登记采用的结果。在本篇 `claims.md` 中说明它支持或反驳哪一项判断。

### 从图表证据到论文文字

1. 在本篇 `claims.md` 登记判断、适用条件和证据状态。
2. `ProjectName_changelog.md` 记录本次研究内容变化的一句话版本摘要。
3. 论文草稿根据已登记的推导、结果和图表论证结论，尚未验证的问题保留在研究材料中。
4. 图题、结果段和结论说明具体指标、算例范围和已观察到的结果。
5. 返修时只更新受影响的结论与材料，保留此前的投稿版本。

### 从研究档案到对外介绍

1. 按本篇 `story.md` 和 `claims.md` 确认研究对象、叙事中心与结论适用范围。
2. 在 `ProjectName_blog.md` 用“起、承、转、合、升”讲清一个工程故事：从真实问题进入，经由对象解释、困境与关键转折，落到本文处理、结果闭合和有范围的工程含义。开篇先区分研究对象、应用场景和证据场景，不能让主要算例反向限定通用方法；叙事中心只在写作准备中控制重心，不作为正文标签。
3. 项目特有判断必须能追到 `claims.md`、`derivation.md`、`evidence_map.md`、登记结果或已核查文献。作者经验和工程直觉只能形成 `尚未验证` 的问题，不能单独支撑强结论。
4. blog 只提供对外叙事顺序，不提供论文证据或可直接粘贴的正文。Introduction 和 Contributions 必须从研究笔记、结论、推导、登记结果与参考文献重新提炼和改写。
5. 对外介绍按需撰写，注明所依据的论文版本。

---

## 目录结构

```text
.
├── ProjectName_note.md       # 按需使用的综合研究笔记示例
├── ProjectName_blog.md       # 按需使用的对外介绍示例
├── ProjectName_changelog.md  # 研究内容版本：按日期倒序记录实质修改
├── ProjectName.m             # 项目级入口：串联登记算例并生成跨算例汇总
├── ProjectName_case33bw.m    # case33bw 正式流程入口
├── ProjectName_case123.m     # case123 正式流程入口
├── +ProjectName_core/        # 核心模型、算法、求解和指标函数
├── +ProjectName_utils/       # IO、MC、绘图、缓存、日志和流程工具
├── +ProjectName_sota/        # 对比方法和基线实现
├── data/                     # 完整复现输入：原始数据、算例、参数表和必要外部输入
├── cache/                    # 可删除中间缓存，不作为从零开始运行的必需输入
├── result/                   # 各篇论文的结果
│   └── 01_voltage_violations/
│       ├── case33bw/<runId>/
│       ├── case123/<runId>/
│       └── project/<runId>/
├── tools/                    # 可选的冷数据归档与恢复工具
├── tests/                    # 调参、局部验证和临时检查
├── 01_IDEA/
│   ├── vision.md               # 总体构想与论文分工
│   ├── evidence_map.md         # 共用证据索引
│   ├── research_trace.yaml     # 探索与决策
│   ├── derivation.md           # 可选的共用推导
│   ├── symbols.md              # 可选的共用符号表
│   └── 01_voltage_violations/
│       ├── story.md
│       ├── claims.md
│       └── figure_plan.md      # 复杂图组按需使用
├── 02_PAPER/                 # 论文写作规则和各篇论文的稿件目录
│   ├── AGENTS.md
│   └── 01_voltage_violations/ # Markdown 稿件、支撑材料、LaTeX 正式稿、配置与返修材料
├── 03_REFERENCE/             # 文献目录、原文和专业术语表
│   └── corpus/               # 各篇稿件的写作语料
└── AGENTS.md                 # 全局表达、MATLAB、求解器和验证规则

```

GitHub 不保存空目录，所以模板用少量 README 文件保留关键目录。目录 README 只说明放置规则；结果证据以 `result/`、`01_IDEA/evidence_map.md` 和正式图证据包为准。

同一论文在 `01_IDEA/`、`02_PAPER/` 和 `result/` 使用相同的目录名。名称由至少两位数字序号与小写英文组成，以 `_` 分隔，例如 `01_voltage_violations`。已有编号保持稳定，阅读顺序和主稿选择由总体构想说明。

作者确认研究问题后，新建同名论文目录。研究材料先写 `story.md` 和 `claims.md`，按需增加专用推导、符号表或图表计划。配置和稿件沿用示例结构。复用已有证据时引用原编号，输入或约束改变时另行计算。

每篇论文目录内的文件如下。

| 路径 | 用途 |
| --- | --- |
| `manuscript/paper_CN_draft.md` | AI 撰写的中文草稿，作者稿出现后停止更新 |
| `manuscript/paper_CN_author.md`、`manuscript/paper_EN_author.md` | 作者稿。中英文逐段同时写作，各自使用原生表达，含义一致；作者稿出现后是唯一的事实来源 |
| `manuscript/supplementary_CN.md`、`manuscript/supplementary_EN.md` | 支撑材料。作者稿出现后同步生成，中英文各自使用原生表达，只保留一个版本，作者直接修改 |
| `latex/main.tex` | LaTeX 主文件，默认使用 IEEEtran 双栏期刊模板 |
| `latex/Appendix.tex`、`latex/Supplementary.tex` | 附录和支撑材料，各自可独立编译 |
| `latex/latexmkrc` | Overleaf 编译跨文档引用时使用，来自 Overleaf 官方说明 |
| `latex/references.bib` | 当前论文引用的 BibTeX 文献 |
| `latex/figures/` | 正式稿使用的图片 |
| `formatting_rules.md` | 默认模板来源与公式、段落、图表、文献排版规则 |
| `config/case_list.json` | 当前论文的算例入口及运行顺序 |
| `config/`、`revision/` | 论文配置和返修材料 |

“写论文”和“修改稿件”先撰写 `02_PAPER/<paper>/manuscript/paper_CN_draft.md`，AI 不单独生成英文草稿。作者主导写作后，中英文作者稿逐段同时推进，技术内容、公式、符号、图表编号、数值、引用键、成立条件和结论保持一致，两种语言各用原生表达。作者稿出现后同步生成中英文支撑材料。只有用户明确要求组织 LaTeX 稿件时，才依据 `paper_EN_author.md` 转稿或修改 LaTeX 正文；已有 LaTeX 文件、Overleaf 配置或 Markdown 稿件完成均不自动触发转稿。转稿后继续维护 Markdown 作者稿，LaTeX 正文的实质修改同步回中英文作者稿，模型、公式和结论的重要变化同步到研究笔记和 `01_IDEA/`。具体约定见 [02_PAPER/AGENTS.md](02_PAPER/AGENTS.md) 和 [02_PAPER/01_voltage_violations/README.md](02_PAPER/01_voltage_violations/README.md)。

`latex/` 包含独立编译所需的正文、附录、支撑材料、文献、图片、`latexmkrc` 和期刊模板文件，使用相对路径引用。稿件图片从 `result/<paper>/<case>/<runId>/figures/` 的正式导出文件中选取，随稿件版本保存所用图件的来源。建立 Overleaf Git 同步时，明确本地 `latex/` 与 Overleaf 项目根目录的对应关系及同步范围。

---

## 关键目录职责

每次调用算例入口都新建一个运行目录。单个算例返回的 `runSummary` 和成功、失败清单均含 `paperId` 与 `runId`。跨算例汇总另有自己的运行编号，并列出各算例的运行编号和清单路径。旧结果可原位引用。切换到新版后，读取运行摘要的脚本应使用返回的 `runManifestFile` 和 `resultDir`，用 `paperId` 和 `runId` 定位本次运行。旧版的 `claim` 与 `evidenceId` 由论文结论和项目证据索引接管。

例如，复核一个算例后在项目索引登记 `E07`。两篇论文可以分别在各自的 `claims.md` 中引用 `[E07]`，写明它对本篇判断的作用。更正输入后重新计算，采用新结果时分配新编号，并在旧条目说明更正关系。单纯迁移文件时只更新归档位置。

`ProjectName_note.md` 面向电力系统资深工程师和高级研究员，直接说明当前运行或规划任务、现实需求与紧迫性、现有方法的不足及工程后果、本文方法的动机、作用机理和已有结果的工程含义。

`ProjectName_blog.md` 是证据约束的故事型对外叙事参考。它用“起、承、转、合、升”从一个真实工程问题进入，逐步解释对象、参照、困境、关键关系、思路转换、项目处理和更大的工程含义。正文不以定位卡、路线标签或审计表打断叙述。它不是证据索引，也不是论文正文模板；每项项目判断仍要能追到适用范围、证据来源和证据状态。

`ProjectName_changelog.md` 记录研究内容版本。它使用 `YYYY-MM-DD` 作为版本号，最新记录放在最前，每条先用一句话说明该版本修改了什么。它不记录模板本身的发布历史，模板历史仍放在 README 的“版本更新记录”。

[研究材料说明](01_IDEA/README.md)列出项目和单篇材料的分工、迁移办法及投稿时需要保存的版本。

`ProjectName_case33bw.m` 和 `ProjectName_case123.m` 分别给出 33 节点和 123 节点配电网算例的入口结构，涵盖配置、输入检查、进度跟踪、本文方法、对比方法、指标汇总和图表导出。`data/` 当前只有目录说明。实际项目需要放入网络和运行数据，并在对应 MATLAB 包中补齐模型计算、对比方法、指标和绘图实现。

在 `02_PAPER/<paper>/config/case_list.json` 中按运行顺序填写算例函数名，格式为 JSON 字符串数组，函数名无需附加 `.m`。增加论文或调整算例时，编辑该论文的清单。 [示例算例清单](02_PAPER/01_voltage_violations/config/case_list.json)

在 MATLAB 项目根目录调用 `ProjectName("01_voltage_violations")`。入口先核对所选论文的清单，再依次运行其中登记的算例，将汇总写入 `result/<paper>/project/<runId>/project_summary.txt`。`ProjectName` 不带参数时使用模板示例论文。需要单独运行一个算例时，可调用 `ProjectName_case33bw(pwd, "01_voltage_violations")`。

`ProjectName.m` 还为跨算例图表预留 `result/<paper>/project/<runId>/figures/`。当前示例入口生成流程状态和输出路径，运行状态为 `scaffold`。摘要和运行记录的布局见[示例结果目录](result/01_voltage_violations/README.md)。

`+ProjectName_core/` 放定义本文贡献的核心代码，例如物理模型、数学模型、核心算法、求解器封装和论文主指标。

`+ProjectName_utils/` 放支撑代码，例如目录创建、summary 输出、随机种子、缓存读写、流程跟踪、局部长耗时进度条和绘图导出。绘图工具放在 `+ProjectName_utils/+plotting/`。

`+ProjectName_sota/` 放对比算法和基线实现。对比方法应和本文方法共用同一数据、指标和约束条件。

正式可复用代码按“核心代码、支撑代码、对比算法”三类进入对应 MATLAB 包目录，并继续放入有语义的子包。包目录根部只保留 README、短调度入口或注册表。

- 核心代码进入 `+ProjectName_core/+<物理对象或流程阶段>/`，例如网络模型、潮流模型、优化建模、风险指标、收敛诊断。
- 支撑代码进入 `+ProjectName_utils/+<支撑流程>/`，例如 `+io/`、`+mc/`、`+plotting/`、`+cache/`、`+logging/`。
- 对比算法进入 `+ProjectName_sota/+<算法族或基线名称>/`，每个基线保留自己的实现、参数说明和适配入口。

子包名和新增 `.m` 文件名应表达实际工程对象、数学操作或流程步骤，例如 `build_power_flow_model.m`、`solve_dispatch_subproblem.m`、`evaluate_voltage_risk.m`、`export_case_summary.m`；`methodStyle` 等已有公开接口保持拼写。正式代码中应避免 `helper.m`、`utils.m`、`misc.m`、`temp.m`、`test1.m`、`new_method.m` 这类职责不清的名称。

`data/` 放完整复现项目代码所需的输入文件，包括原始数据、算例文件、参数表、外部基线输入和必要说明。提交或交接前，正式入口应能在不读取既有 `cache/` 文件的情况下，从 `data/` 重新开始计算。

`cache/` 只放由代码从 `data/`、配置和随机种子派生出来的中间结果。缓存可以加速复跑，但不能作为正式计算的启动条件。代码需要某个缓存文件才能启动时，应把该文件上溯为 `data/` 输入，或让代码从 `data/` 自动生成。

`result/<paper>/<case>/<runId>/` 放这个算例的正式结果、表格、日志和 `run_manifest.json`。`run_manifest.json` 记录入口命令、Git、MATLAB/平台、求解器可见性、输入文件、缓存文件清单、输出文件、图表证据路径和证据登记提示。正式图统一放在 `result/<paper>/<case>/<runId>/figures/`。

---

## 文档分层

本模板区分给人看的研究材料和给 AI 助手执行的规则：

| 类型 | 文件 | 作用 |
| --- | --- | --- |
| 证据承载材料 | `ProjectName_note.md`、`ProjectName_changelog.md`、`01_IDEA/`、登记结果 | 记录问题、结论、推导、证据、版本摘要和路线演化，支撑复核与论文提炼 |
| 对外叙事参考 | `ProjectName_blog.md` | 在证据边界内组织外部说明，不替代结论、推导、结果、文献或论文正文 |
| 论文材料 | `02_PAPER/`、`03_REFERENCE/` | 沉淀论文草稿、作者配置示例、参考文献和阅读材料 |
| 全局规范 | `AGENTS.md` | 全局表达、目录职责、MATLAB 编码、求解器、结果同步和验证 |
| 论文与文献规范 | `02_PAPER/AGENTS.md`、`03_REFERENCE/AGENTS.md` | 工程动机、稿件协作、排版、文献检索、中英文术语和返修 |
| 图表规范 | `+ProjectName_utils/+plotting/AGENTS.md` | 算例图表计划、指标、白底绘图、视觉编码和导出文件 |
| 代码质量门 | `+ProjectName_utils/+plotting/save_figure.m` | 在正式出图时检查图表元信息、导出包和检查报告 |
| 运行记录 | `result/<paper>/<case>/<runId>/run_manifest.json` | 记录算例入口、环境、配置、输入、缓存、输出和图表证据路径 |

`01_IDEA/` 不承担 AI 助手规则说明的职责。它像研究白板一样呈现故事线、待验证结论、推导、证据和路线记录。

## AI 助手兼容

所有 AI 助手均使用各自系列最新的高档型号，推理强度至少为中级（Medium）。主持人、受邀成员和复核者遵循同一[选型要求](tools/discuss.md#型号与推理强度)。

按需使用 [AI Roundtable 与 PowerLit MCP](tools/discuss.md)。例如，在 Codex 中可以说：

> 请用 PowerLit 核对本文与最接近工作采用的电压越限事件定义，再请 Claude 和 Gemini 独立检查 C1 的成立条件。说明分歧及需要补充的最小算例，暂不改稿。

只查原文可以单独使用 PowerLit。只讨论模型、推导或算例也可以单独使用圆桌。真实咨询经作者核对参与成员、型号、推理档位和发送内容后发起。需要逐人选型时可用已有会议室。两项服务均在个人客户端配置，日常写作与 MATLAB 计算无需启动它们。

项目指令由根目录和子目录的 `AGENTS.md` 统一维护：

| 文件 | 适用内容 |
| --- | --- |
| `AGENTS.md` | 全局表达、研究范围、MATLAB 编码、目录职责、运行和验证 |
| `02_PAPER/AGENTS.md` | 研究笔记、稿件文件与协作、LaTeX 排版、读者与论述、对外介绍、返修 |
| `03_REFERENCE/AGENTS.md` | PowerLit 与联网检索、40 篇非中文文献、论文原文、专业术语与写作语料 |
| `+ProjectName_utils/+plotting/AGENTS.md` | 图表计划、指标、白底、版面、视觉编码和正式导出 |

根目录规范列出各类任务需要读取的子目录规范。撰写根目录研究笔记、维护 `01_IDEA/` 材料或修改根目录算例入口时，也按任务读取相应文件。

Markdown 稿件和支撑材料进入 `02_PAPER/<paper>/manuscript/`，LaTeX 正式稿及稿件用图进入 `02_PAPER/<paper>/latex/`。排版前读取 `02_PAPER/<paper>/formatting_rules.md`。文献用途和术语来源分别维护在 `03_REFERENCE/Powerlit相关论文本地地址.md` 与 `03_REFERENCE/专业术语表.md`；默认禁用词、改写方式及末尾高频表达频次上限表集中维护在 `03_REFERENCE/项目禁用词表.md`。

更新规范时，同步相关 `AGENTS.md`、README 和实际引用。

---

## 图表证据包

所有 `.fig` 文件中保存的图窗 `Visible` 属性必须为 `'on'`。统一导出函数在 `savefig` 前显式设置该属性，确保保存的图窗可直接打开查看。

MATLAB 绘图统一使用白色背景，坐标轴和文字使用黑色。新图通过 `ProjectName_utils.plotting.create_figure` 创建，已有图可调用 `ProjectName_utils.plotting.apply_white_background(fig)`；正式图和诊断图导出前均重新设置白底，PNG、SVG、PDF、TIFF 和 FIG 保持一致。MATLAB R2025a 及后续版本显式将图窗 `Theme` 设置为 `"light"`，背景和文字使用明确的对象颜色设置。

正式数值结果图由 MATLAB 导出源图、预览图、矢量图、绘图数据、追溯记录和检查报告。截图、复制粘贴、Python/Matplotlib、Excel 或 Origin 可以用于临时讨论。默认同时导出 `.pdf`，期刊需要 `.eps` 或 `.tiff` 时可通过同一导出函数指定。

出图规则的优先级固定为：

```text
数据真实性 > 可追溯性 > 黑白可辨识 > 字号可读性 > 排版尺寸 > 美观
```

数据真实性优先于视觉效果。筛选、变换、对数轴零值替代和异常点剔除应同时写入绘图数据、追溯记录和检查报告。遇到质量规则冲突时，先记录冲突原因，再决定是否生成诊断图或调整图型。

每个算例都有自己的图表目录：

```text
result/<paper>/<case>/<runId>/figures/
```

正式图统一通过：

```matlab
ProjectName_utils.plotting.save_figure(...)
```

默认图表配置为 `ProjectName_utils.plotting.figure_profile("ieee")`。`create_figure()` 默认以 `8.89 cm` 单栏宽度打开可见图窗，也可显式选择 `half-column`、`single-column` 或 `double-column`。选定初始布局后，由作者手动调整长宽比、坐标区、图例和留白。批处理可以设置 `Visible="off"`，保存的 `.fig` 打开时图窗可见。`save_figure` 导出后默认关闭源图窗，指定 `CloseFigure=false` 可保留源图窗及其原有的可见状态。导出默认保留当前尺寸，并在 manifest 中记录实际宽高。设置 `ApplyProfileSize=true` 时按 `targetLayout` 重置尺寸。双栏论文中的单栏图和跨栏图正常使用 10 pt，包括坐标轴刻度、轴标签、图内标注、色条及图例。所有图中文字在最终排版尺寸下最小为 8 pt。确需缩小字号时显式设置 `FontSizePt` 并记录，插图缩放后同步核对实际字号。目标期刊给出更具体要求时，以目标期刊为准。

同一项目内折线图的 x、y 轴网格线统一同时开启或关闭，默认关闭，次网格线关闭。在 `+ProjectName_utils/README.md` 记录选择，并同步 `figure_profile.m` 中的 `lineGrid`，创建与导出时使用同一设置。英文、数字及单位使用 Times New Roman，中文使用微软雅黑（`Microsoft YaHei`）；纯中文对象显式指定字体，中英文混排用 TeX 字体分组分别包裹。所需字体须已安装，导出时保留中文字体设置。

```matlab
ylabel(ax, '{\fontname{Microsoft YaHei}有功功率}{\fontname{Times New Roman} (MW)}', ...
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

正式数值结果图向 `save_figure` 传入非空 `PlotData`。诊断图可省略。无数值数据的机理示意图和流程图单独制作并保留源文件。简单图的 `claimId` 和 `figurePlanId` 可直接写在[本篇主线](01_IDEA/01_voltage_violations/story.md)中，研究者核对结果后才登记 E 编号。

`ProjectName_utils.plotting.save_figure` 会检查图表元信息。缺少 `readerQuestion`、`engineeringObject`、`visibleResult`、`comparedMethods`、`storyContribution`、`claimId`、`figurePlanId`、`sciQuestion`、`metric`、`dataFiles`、`dataDescription`、`visualEncoding`、`targetLayout`、`command`、`keyParams` 或 `randomSeed` 时，不允许导出正式图。旧项目遗留的 `contractVersion`、`evidenceRole`、`physicsReproduction` 字段由导出器接收并原样保存，不再检查。

规划主要算例图时，先明确读者需要判断的工程问题，再按[绘图规范](+ProjectName_utils/+plotting/AGENTS.md#从高水平期刊学习科研绘图)查阅同类高水平论文的原图、图注和结果分析。比较同行如何选择电气量、安排子图和展示工况差异，在本篇主线或[图表计划](01_IDEA/01_voltage_violations/figure_plan.md#原文图件参考与绘图设计依据)中记录参考论文、图号、采用的表达方式及理由。图件难以读懂时，先检查展示变量和比较方式，再调整视觉样式。

先写完整算例故事，再生成图清单。按本文主张选取物理复现、灵敏度、约束作用、方法组成、运行时间或边界分析图。查阅原图时留意对比方法的分组、方法组成是否单独成图、坐标轴与图例写法，以及跨算例或运行时间的比较条件。

绘制参数变化分析图或灵敏度分析图前，先查同类期刊论文比较的参数、参数范围、步长、归一化方式、默认值和横轴组织方式。参数选择应回应具体工程问题；本文采用不同设置时，在研究笔记、manifest 或图注草稿中说明技术原因。

减少低信息量、低密度直方图和折线图。每张图应提供新的定量比较或工程判断；少量数值、重复趋势或正文已经完整说明的结果优先写入表格、正文或图注。折线图用于展示有意义的时序、变化关系或空间差异，直方图用于展示与结论相关的分布特征。根据内容选择便于读取结果的尺寸和布局，保持数据的实际含义。

同一方法或类别的颜色、线型、marker、灰度和 hatch 在 `ProjectName_utils.plotting.methodStyle` 中统一登记。主图和 SOTA 对比图中，本文方法默认图例写成 `本文方法`，外部方法默认只写论文来源名，例如 `Pappu2017`。本文方法组成或约束作用对比图中，完整方法写成 `本文原始方法`，变体写成 `去掉网络约束`、`去掉源荷不确定性建模` 这类短标签。折线图优先使用 `ProjectName_utils.plotting.plot_method_line`，通过稀疏 marker 避免节点或时间点过密。图例优先放在图内空白区域，可调用 `ProjectName_utils.plotting.place_legend(ax)` 使用自动 `best` 位置；根据条目数量、标签长度和曲线分布调整位置、行列数及排列方向，避免大范围遮挡结果曲线、柱形、峰值和不确定性区间。图内无法合理放置时，可使用 `Location="northoutside"` 放在图上方，或使用 `Location="southoutside"` 放在图下方，并设置合适的 `NumColumns`。图例采用 `Box="off"`、`Color="none"`，创建和导出时均保持无边框、透明背景。方法区分同时使用颜色、线型和 marker，方便彩色与黑白出版。

### 图组叙事和方法标注

模板的正式出图默认服务于论文的算例分析或实验结果部分，不默认生成原理说明图、方法结构图或算法流程图。算例介绍需要的测试系统、源荷时序、概率分布、场景集和样本特征图，可以先于结果图出现。

正式结果图围绕本文的工程问题组织。交代结果对应的条件，显示电气量、运行约束或决策的变化。评价方法优劣时在同一条件下直接比较。已有图表足以支持判断时，结束该项分析。

物理复现图只在模型精度、可信参照一致性或新模型输出的可信度本身属于论文主张时使用。灵敏度、约束作用、方法组成、运行时间、规模和极端场景属于可选支撑分析，不自动进入正文图组。证据完整度、验证状态、检查通过数量、自定义综合评分和其他元指标不得作为正文主图的优势证据。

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

## 研究笔记规范

`ProjectName_note.md` 围绕当前研究缺口的工程动机展开，面向电力系统资深工程师和高级研究员。正文说明现实运行或规划需求、紧迫性、现有方法的假设与不足、相应工程后果，以及本文方法的动机和机理。每项判断连接具体工程对象、电气量、约束或决策，基础背景按理解当前问题所需的程度介绍。核心符号、单位和维度与 `01_IDEA/symbols.md` 一致。

研究内容版本由 `ProjectName_changelog.md` 按 `YYYY-MM-DD` 日期倒序维护，记录研究对象、模型、假设、实验条件、结果解释和结论等实质变化。研究笔记可引用当前版本，正文集中解释当前工程问题、方法和结果。

按根目录 `AGENTS.md` 的“单篇论文的研究范围与同行评审”确定研究重点。研究笔记先解释主要发现，贡献排序取决于本文相对已有工作增加了什么科学认识或工程能力。

每项贡献写明一项可检验的新判断或新能力，并说明依据、成立条件及其对电力系统分析、运行或规划的意义。

项目引言和创新点应站在理论意义和工程价值上组织材料。理论意义可以来自机理认识、模型关系、评价指标或可解释计算的推进；工程价值可以来自规划、运行、调度、定价、控制、风险评估或工程决策的作用。指标、算例和图表用于支撑这些判断。

`ProjectName_note.md`、`01_IDEA/<paper>/story.md`、`01_IDEA/<paper>/claims.md` 和创新点锚定正文使用领域通用术语、工程对象、物理量、模型关系和可查证算例名称。生造词、内部实验配置代号、临时参数组名、分支名或脚本缩写只放在证据编号、入口文件、结果路径、run manifest、Git 记录或配置字段中，不作为研究对象、工程痛点、模型名称、方法名称或贡献主语。

文献检索覆盖目标期刊及与当前工程问题相关的高水平期刊，流程见 `03_REFERENCE/AGENTS.md`。阅读同类问题的工程表述、输入假设、方法能力、机理原因和工程后果，再组织研究笔记中的论述。稿件写作的文件安排和协作方式见 `02_PAPER/AGENTS.md`。

每个具体项目至少收录 40 篇高水平非中文参考文献，按 DOI 和题名合并重复记录。`03_REFERENCE/Powerlit相关论文本地地址.md` 逐篇列出全部作者、题名、期刊、年份、卷号、期号、页码或文章编号、DOI、用途、全文位置和获取状态。文献目录分别统计已收录和已取得全文的篇数，通用模板的两项计数均为 0。

对标论文和写作语料来源论文保存完整原文 PDF，直接放在 `03_REFERENCE/papers/`，不再下设子文件夹。文件名采用 `论文发表年份-作者-方法简称.pdf`，作者使用第一作者姓氏的原文拼写；PowerLit 已有原文时复制到此目录。文献目录同时记录全文位置、用途、获取来源和日期，方法实现与结果比较核对原文中的假设、参数和算例条件。

已查到期刊论文但暂未取得原文时，在检索答复中逐篇给出论文题名、原文下载地址（没有直链时给出出版商或机构资料库论文页）和完整 DOI，同时登记到文献目录的“待人工下载”表，由作者下载后放入 `03_REFERENCE/papers/`。执行细则见 [PowerLit 与联网检索](03_REFERENCE/AGENTS.md#powerlit-与联网检索)。

项目方法对比采用相关高水平期刊中的电力系统研究。期刊范围包括 IEEE TPWRS、TSG、TPWRD、TSTE、TEC、TIA、TII，以及 Applied Energy、Energy、Renewable Energy、Nature、Nature Energy、Nature Communications 等。核查期刊来源、论文的电力系统研究内容，以及工程对象、模型、输入条件和评价指标与本文的关系，在文献目录中记录依据。具体要求见 `03_REFERENCE/AGENTS.md`。

研究对象、工程问题及其他专业术语首次使用前，核对同类论文、标准或权威教材中的常用表达，在 `03_REFERENCE/专业术语表.md` 维护中文、英文、定义、适用条件、来源位置和本文用法。正文、符号表与稿件保持一致。

写入项目文档前，必须读取 [项目禁用词表](03_REFERENCE/项目禁用词表.md)（含末尾频次上限表），逐句严查生造词、计算机与数学术语直译形成的翻译腔以及超限重复表达，按表中的语境、替代表达和频次上限改写。对资深读者熟知的概念与惯例简洁交代，重点解释当前研究缺口、关键假设、方法机理及工程后果；影响公式含义、模型成立条件或结果解释的定义必须写清。

专业术语查证后才能用于正文，优先采用对象和模型相近的期刊文献中的名称。已核实表达、来源和待核实候选分别维护在 [专业术语表](03_REFERENCE/专业术语表.md) 中。建模表述区分定义、假设、近似、能力和实际结果，据此选择 `can`、`is` 等结构；“物理”仅在具有具体技术含义时使用。

优先采用同类电力系统期刊的常用表达。跨学科术语确有必要时，查证后说明它在本文中对应的对象和用途。正文用电路关系、设备响应和运行约束解释工程直觉，只保留论证所需的公式和关键数值。详细写作要求见 [论文写作规则](02_PAPER/AGENTS.md)。

研究笔记按需综合说明结果及工程含义。结论状态只在本篇 `claims.md` 中维护。

AI 生成的研究笔记、论文草稿、审稿回复、图注、README 和代码注释遵守根目录 `AGENTS.md`；涉及稿件、文献或图表时读取对应子目录的 `AGENTS.md`。文本直接陈述研究对象、工程问题、模型关系、理论意义、工程价值及支持证据，方法名称和专业用语应能被同行理解。

各篇 `claims.md` 使用四种状态：`已由理论推导支持`、`已由数值实验支持`、`尚未验证`、`已排除`。

研究档案可标注缺项。稿件中只说明影响当前判断的未知条件及其后果。

研究笔记按下列工程关系展开：

```text
现实运行或规划需求 → 现有方法的不足 → 工程后果与当前缺口 → 本文方法的动机 → 作用机理与成立条件 → 结果及工程价值
```

研究过程记录由 `01_IDEA/research_trace.yaml`、研究内容版本和运行记录维护；研究笔记呈现当前模型与结论。修正文档错误时直接更新相应内容，正文保持当前有效表述。

---

## 运行环境与验证

模板最低支持 MATLAB R2025a，绘图显式采用浅色主题，正式图通过 `exportgraphics` 导出。模板不附带默认可执行测试入口，也不会在部署或复制时自动启动 MATLAB。具体项目由作者根据模型、数据、toolbox 和求解器依赖明确选择验证命令，完成说明记录实际运行的版本、检查及结果。

模板维护及绘图规则修改仅检查代码、调用关系、路径和文档一致性，不自动创建或运行图片测试函数、绘图演示和示例图，也不批量导出测试图片。需要出图检查时，由作者明确指定检查内容。

---

## MATLAB 运行方式

在 MATLAB 中进入项目根目录后运行统一入口：

```matlab
ProjectName
```

也可以单独运行指定算例：

```matlab
ProjectName_case33bw
ProjectName_case123
```

每个算例入口负责创建自己的结果目录、缓存目录和图表目录，并调用包内函数完成该算例的正式流程。`ProjectName.m` 负责串联模板登记算例并生成跨算例汇总。核心算法放入 `+ProjectName_core/`，对比算法放入 `+ProjectName_sota/`，流程、IO、绘图和局部长耗时进度条放入 `+ProjectName_utils/`。

---

## 提交前检查清单

项目提交、交接或论文复核前，按这张清单检查：

| 检查项 | 通过标准 |
| --- | --- |
| 项目命名 | `ProjectName` 前缀已替换为真实项目简称，README 或研究笔记中无误导性占位语境 |
| 研究目的 | 总体构想说明各篇分工，作者已在 `01_IDEA/<paper>/story.md` 确认当前问题和范围。 |
| 根入口 | `ProjectName` 或正式 `ProjectName_case*.m` 能在 MATLAB 项目根目录运行 |
| 运行环境 | 最低 MATLAB R2025a；项目额外 toolbox、求解器和数据依赖已在入口或 README 声明，并记录实际验证 release |
| 项目验证 | 作者已按真实模型、数据、toolbox 和求解器依赖显式运行项目级检查；模板本身不自动执行 MATLAB |
| 复现输入 | 正式计算能在移走或清空 `cache/` 后，只依赖代码和 `data/` 启动 |
| 运行 manifest | 每个正式算例写出 `result/<paper>/<case>/<runId>/run_manifest.json`，并记录入口命令、Git、环境、配置、输入、缓存和输出 |
| 证据索引 | 正式结果已登记到 `01_IDEA/evidence_map.md` |
| 研究笔记（如有） | 综合解释模型、关键发现与工程含义，引用对应版本。 |
| 文献与术语 | 至少 40 篇高水平非中文相关文献具有完整书目信息、用途和获取状态。已取得原文的论文记录全文位置，中英文术语表记录来源和定义 |
| 写作语料 | 已取得首批相关全文的稿件有对应的语料文件，摘录和写法归纳可定位到原文 |
| 方法对比来源 | 对比方法来自相关高水平期刊中的电力系统研究，已核实期刊来源、论文内容及其工程对象、模型、输入条件和评价指标与本文的关系 |
| 论文原文 | 对标和语料来源论文的 PDF 直接保存在 `03_REFERENCE/papers/`，文件名、用途和获取状态与文献目录一致；待人工下载的论文列在文献目录的“待人工下载”表 |
| 文档用词 | 已读取项目禁用词表及末尾频次上限表并逐句检查，专业术语已核实，建模表述保留定义、假设、近似和结论的适用条件 |
| 对外介绍（如有） | 说明研究对象、适用条件和结果依据。 |
| 研究版本 | `ProjectName_changelog.md` 已按日期倒序记录实质研究内容修改，且最新条目用一句话说明本版变化 |
| 符号一致 | `01_IDEA/symbols.md`、`derivation.md`、代码变量和论文材料定义一致 |
| 图表包 | 正式图包含 `.fig/.png/.svg`、绘图数据、追溯记录和检查报告 |
| 对比条件 | 对比方法和本文方法共用数据、指标和约束条件 |
| 作者配置 | 真实 `author-profile.yaml` 保留本地，`author-profile.example.yaml` 可提交 |
| AI 助手规范 | 根目录及子目录的 `AGENTS.md`、README 和代码中的引用一致，相关规范随模板变化同步提交 |

`result/` 可以保存正式证据、表格、图和日志，但默认也不作为计算启动输入。只有在明确写成“复核既有结果”的脚本中，才可以把 `result/` 作为读取对象。

---

## 求解器选择

新建优化模型时，先从本机 MATLAB 可调用的求解工具开始：

1. `CVX + MOSEK`：SDP、SOCP、凸优化原型和 disciplined convex models。
2. `Gurobi`：LP、QP、MILP、MIQP，以及可写成 LP/QP/QCP 的 SCA 子问题。
3. `MOSEK` 直接接口：不经过 CVX 时更清晰或更快的锥规划。

新增优化模型时，优先通过 MATLAB 可见性检查确认 `cvx_begin`、`mosekopt`、`gurobi` 等接口可用。

选择软件依赖时默认考虑 Windows MATLAB 和 Apple Silicon macOS 双平台：

- 优先使用 MATLAB 原生路径、跨平台 toolbox、CVX/MOSEK/Gurobi 等在目标平台可安装的接口。
- 不把 Windows 盘符路径、`.exe`、x86-only 二进制或仅 Windows 可用的求解器写成必要启动路径。
- 若遗留复现确实需要平台限定工具，应隔离成可选适配层，并在入口、证据图或 README 中写明主流程从零开始运行时依赖哪些工具。

---

## 冷数据归档

历史结果和获准归档的输入可存入 Google Drive 的 `Research_Archive/`。在 `01_IDEA/archives/` 保存归档清单，保留原相对路径。文件迁移不改变证据编号。小型项目可继续使用本地存储。日常归档默认选择至少 1 MiB 的未跟踪文件。[投稿与返修](tools/README.md#投稿与返修)在 `plan` 命令中加上 `--submission`，收录指定范围内的全部普通文件，续传按大小和 SHA-256 核对分卷。

[归档与恢复说明](tools/README.md)提供[命令行工具](tools/archive.py)的使用示例。编制清单和本地打包均可离线执行。上传按作者指定的范围和目标目录进行。恢复时可按原始路径选择算例或文件，独立校验按需执行。归档保留本地数据。正式计算前将所需输入备齐到 `data/`，计算入口无需连接云盘。

## Git 管理建议

首次推送与历史迁移见[GitHub 推送与核验](github-import/README.md)。核对旧提交中涉及的真实电网数据、作者信息和文献分发权限。未纳入 Git 的算例输入、冷数据及结果证据按原有归档规则交接。

建议跟踪：

- 模板入口、MATLAB 包目录和 `tools/` 中的归档工具。
- 根目录及子目录的 `AGENTS.md`。
- `01_IDEA/`、`02_PAPER/<paper>/config/author-profile.example.yaml`、`03_REFERENCE/` 中的轻量文本材料。
- `03_REFERENCE/papers/` 中选定对标论文的 PDF 及对应文献记录。
- `02_PAPER/<paper>/manuscript/`、`02_PAPER/<paper>/latex/` 中的稿件源文件、BibTeX、必要模板文件和稿件用图；LaTeX 编译中间文件由 `.gitignore` 排除。
- `data/` 中随项目提交的完整复现输入，以及 `cache/`、`tests/`、`result/` 里的 README 占位说明。

默认保留在本地或由运行时生成：

- `cache/` 中的生成文件。
- 真实运行输出。
- 大型 `.mat` 文件。
- `.fig`、日志、临时测试结果。
- 未经筛选、尚未决定是否进入提交包的大型原始数据。
- 含真实个人信息的 `02_PAPER/<paper>/config/author-profile.yaml`。

公共 Git 可以因为体积或隐私暂不跟踪完整 `data/` 文件，但正式项目提交包必须包含完整 `data/` 输入。若某个必要输入尚不能随项目提供，应在 `data/README.md` 和 `01_IDEA/evidence_map.md` 中标记为复现输入待补齐。`cache/` 只保存派生中间结果。

某个结果要作为论文证据长期保存时，先确认它已经登记到 `01_IDEA/evidence_map.md`，再由项目作者决定是否纳入版本管理。

---

## 使用约定

模板原创内容采用 [MIT License](LICENSE)。第三方文件 [IEEEtran.cls](02_PAPER/01_voltage_violations/latex/IEEEtran.cls) 和 [IEEEtran.bst](02_PAPER/01_voltage_violations/latex/IEEEtran.bst) 沿用各自文件中的许可条款。

本模板刻意保持根目录轻量。常规工作优先进入已有目录、已有 MATLAB 包目录和每个算例的 `figures/`。项目规模确实需要新的组织方式时，由项目作者明确决定，再补充相应说明。

正式研究材料和执行规范分别维护。`README.md`、`ProjectName_note.md`、`ProjectName_changelog.md` 和 `01_IDEA/*` 呈现研究内容、结果依据和交接材料；根目录及子目录的 `AGENTS.md` 保存执行规范。

## 相关模板 · Related template

[Software-template-lite](https://github.com/wuhanichina/Software-template-lite)

想把研究代码做成软件？用这套模板和 AI 一起梳理需求、开发功能，再独立验收。

Turning research code into a tool others can use? Plan and build with AI, then have a separate reviewer test the result.
