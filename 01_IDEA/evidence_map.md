# Evidence Map

本文件记录可验证研究结论与原始结果之间的对应关系。它回答一个问题：每个结论编号由哪个入口、哪份结果、哪组指标支撑。

## 证据登记表

示例中的结果路径为算例入口约定的输出位置。当前模板只有目录说明和算例流程，以下三项均尚未验证。

| 证据编号 | 支撑结论编号 | 生成入口 | 原始结果文件 | 证据类型 | 关键指标/数值 | 求解器与配置 | 结论的证据状态 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E01 | C1 | `ProjectName_case33bw.m` | `result/01_voltage_violations/case33bw/summary.txt`、`result/01_voltage_violations/case33bw/run_manifest.json`、`result/01_voltage_violations/case33bw/figures/` | 主算例 | 待填 | 待填 | 尚未验证 | 33 节点配电网 |
| E02 | C2 | `ProjectName_case123.m` | `result/01_voltage_violations/case123/summary.txt`、`result/01_voltage_violations/case123/run_manifest.json`、`result/01_voltage_violations/case123/figures/` | 扩展算例 | 待填 | 待填 | 尚未验证 | 123 节点配电网 |
| E03 | C3 | `ProjectName.m`、`+ProjectName_utils/+plotting/export_project_figures.m` | `result/01_voltage_violations/project_summary.txt`、`result/01_voltage_violations/project/figures/` | 跨算例汇总与比较 | 待填 | 待填 | 尚未验证 | 按一致的指标定义汇总算例结果 |

## 图表证据包

每个正式算例写入数值结果并完成图表导出后，生成 `result/<paper>/<case>/run_manifest.json`。该文件记录入口命令、Git 状态、MATLAB 与平台信息、求解器可见性、运行配置、输入和缓存文件清单、结果摘要与图表路径。图表证据包记录单张图所回答的研究问题、绘图数据和导出信息。

正式图在导出前先在 `figure_plan.md` 完成算例故事：绑定结论编号（导出 metadata 字段为 `claimId`），写清具体工程问题、本文方法改变的物理状态或工程决策、代表性对比方法、读者能够直接看到的工程效果，再确定数据、物理量和图形类型。

正式图按 case 保存到 `result/<paper>/<case>/figures/`。每张图对应一个完整证据包：

| 文件 | 作用 |
| --- | --- |
| `.fig` | MATLAB 源图，便于复查和微调 |
| `.png` | 预览图 |
| `.svg` | 论文排版用矢量图 |
| `.pdf` | 默认 IEEE 配置导出的投稿用矢量文件 |
| `*_plot_data.csv` | 与图中曲线、柱状或散点对应的绘图数据 |
| `figure_manifest.jsonl` | 科学问题、数据文件、字段/单位/维度、视觉编码、目标尺寸、命令、参数和随机种子 |
| `figure_check_report.md` | 自动检查项和人工复核项 |

## 结果解释

| 证据编号 | 支持的具体判断 | 工程场景和比较条件 | 论文中可使用的图表或数字 | 需要同步更新的文件 |
| --- | --- | --- | --- | --- |
| E01 | 【待补充】 | 【待补充】 | 【待补充】 | `claims.md`; `ProjectName_note.md` |
| E02 | 【待补充】 | 【待补充】 | 【待补充】 | `claims.md`; `ProjectName_note.md` |
| E03 | 【待补充】 | 【待补充】 | 【待补充】 | `claims.md`; `ProjectName_note.md` |

## 状态约定

结论的证据状态采用 [结论表](claims.md#证据状态) 中的四种取值。算例的运行状态和失败阶段记录在 `run_manifest.json` 中。示例入口的 `scaffold` 表示模板流程占位。
