# 论文项目冷数据归档

日常开发和正式计算沿用本地工作目录。归档适用于已经结束的数值试验、大型蒙特卡洛样本、计算检查点、投稿或返修时需要保留的结果，以及获准保存的大型原始数据。小型项目可以跳过本节。

## 选择材料

| 材料 | 保存方式 |
| --- | --- |
| 代码、运行配置、关键统计量、绘图数据、运行清单和归档索引 | 在 Git 中保存，记录对应的提交和算例。 |
| 长期保留的大型结果与历史检查点 | 按论文、算例和研究版本分批归档。保留正在用于续算的本地文件。 |
| 原始量测、负荷时序、天气数据 | 核对来源、使用许可和共享范围。不可重新取得的原件保留独立副本。正式计算前备齐 `data/`。 |
| 可从现有输入重新计算的缓存 | 默认留在本地。发现缓存中有唯一的观测数据时，先按原始输入登记。 |
| Git 历史、虚拟环境、个人配置、密钥、临时输出 | 排除在归档范围外。 |

Google Drive 根目录建议采用 `Research_Archive/`。将共享数据放在 `00_Shared/<dataset>/<version>/`，将各批次放在 `01_Projects/<project>/<paper>/<case>/<batch>/`，将旧版原件放在 `99_Legacy/`。同一数据集由各论文引用同一份清单。工具在单批内按 SHA-256 去重，跨项目复用由作者选择已有数据版本。

## 1. 在本机盘点并编制清单

在项目根目录运行命令。使用 Python 3.12 或更新版本及 Git。脚本使用 Python 标准库，只有 `upload` 调用已授权的 rclone。示例假定项目已有指定结果目录。将 `FOLDER_ID` 换成本批独立空目录的 Google Drive ID。仅在本地打包时可省略该选项。

先用 `python tools/archive.py inventory` 只读统计 `data/`、`result/` 和 `cache/` 中的文件数与字节数，分别列出 Git 跟踪量、未跟踪多链接文件和未跟踪单链接文件。目录汇总按路径累计文件长度。估计可释放的磁盘空间时，另查入选文件的实际分配空间并排除仍有其他链接的文件。

```sh
python tools/archive.py plan 01_IDEA/archives/submission-v1.json result/01_voltage_violations/case33bw --source "case33bw, submission v1, E01" --folder-id FOLDER_ID
python tools/archive.py list 01_IDEA/archives/submission-v1.json
```

可以列出多个文件或目录，范围限于 `data/` 和 `result/`。编制清单时暂停写入所选结果。默认收录 Git 未跟踪且至少 1 MiB 的文件。用 `--min-mib 0` 纳入小文件，用 `--volume-mib 1024` 设置每卷的压缩前目标大小。单个超大文件独占一卷。工具保留原路径，在清单中记录项目、当前 Git 提交、来源、目录 ID、字节数、内容摘要、卷名和卷内路径。若实际运行使用其他提交，在来源说明中登记实际运行版本并引用运行清单。

检查 JSON 中的文件范围、数据许可和目录权限。将清单与 `01_IDEA/evidence_map.md` 中对应证据编号、`run_manifest.json` 和使用的论文版本关联。原始输入在 `data/README.md` 中登记来源和恢复位置。清单可能包含受限制的路径，公开仓库只登记允许公开的索引。计划文件与已上传分卷分别记录状态。

## 2. 选择本地打包或上传

本地打包后请将清单副本与分卷保存在一起，便于离线恢复。目录应支持硬链接并留有容纳所选分卷的空间。已有同名分卷时命令停止。

```sh
python tools/archive.py pack 01_IDEA/archives/submission-v1.json ../submission-v1
```

作者明确指定上传范围和位置后，可直接从源文件分卷上传。将 `gdrive` 换成本机已配置的 Google Drive 远端名。此命令独立于本地打包，先向指定目录写入 `manifest.json`，再按顺序打包上传，每次只占用一卷临时空间。成功或失败后自动释放工具创建的临时分卷。研究文件和本地归档均保留。

```sh
python tools/archive.py upload 01_IDEA/archives/submission-v1.json --remote gdrive
```

断网后重跑同一条命令。工具读取云端清单，清单一致时按文件名跳过已存在的卷，未完成的卷从头上传。清单不同、文件重名或目录有其他内容时停止。保持同一批次只有一个写入者，更新数据时另建批次。按云端实际收到的分卷登记进度，记录目录链接和接收日期。上传不触发恢复测试、本地清理或 Git 历史改写。

## 3. 按需恢复

用 `list` 列出所需分卷，从对应目录下载这些 ZIP 文件至 `../submission-v1`。若使用云端清单，可用下载的 `manifest.json` 替换示例中的清单路径。恢复工具只读本地分卷，输出目录须尚未创建。

```sh
python tools/archive.py list 01_IDEA/archives/submission-v1.json --only result/01_voltage_violations/case33bw
python tools/archive.py restore 01_IDEA/archives/submission-v1.json ../submission-v1 ../restored-v1 --only result/01_voltage_violations/case33bw
```

`--only` 接受原始文件或目录的项目相对路径。省略此项时处理整批。恢复工具按清单重建每个原始路径，共用同一份内容的文件也各自恢复。恢复中断时已写出的文件留在新目录中。需要独立校验时，可另外运行以下命令。

```sh
python tools/archive.py verify 01_IDEA/archives/submission-v1.json ../submission-v1
```

工具也能读取 AQPPF_Bayes 首批使用的 `paths.tsv`。用它作为 `list`、`restore` 或 `verify` 的清单参数，保留原有卷名。该批有些文件只登记了字节数，校验时检查长度和 ZIP CRC，有原始摘要时再核对 SHA-256。工具会分别报告核对数量。
