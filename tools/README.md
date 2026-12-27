# 论文项目冷数据归档

日常开发和正式计算沿用本地工作目录。归档适用于已经结束的数值试验、大型蒙特卡洛样本、计算检查点、投稿或返修时需要保留的结果，以及获准保存的大型原始数据。小型项目可以跳过本节。

## 选择材料

| 材料 | 保存方式 |
| --- | --- |
| 代码、运行配置、关键统计量、绘图数据、运行清单和归档索引 | 代码和可公开索引由 Git 保存。未纳入 Git 的清单、图表和数据随所引批次归档。 |
| 长期保留的大型结果与历史检查点 | 按论文、算例和研究版本分批归档。保留正在用于续算的本地文件。 |
| 原始量测、负荷时序、天气数据 | 核对来源、使用许可和共享范围。不可重新取得的原件保留独立副本。正式计算前备齐 `data/`。 |
| 可从现有输入重新计算的缓存 | 默认留在本地。发现缓存中有唯一的观测数据时，先按原始输入登记。 |
| Git 历史、虚拟环境、个人配置、密钥、临时输出 | 排除在归档范围外。 |

Google Drive 根目录建议采用 `Research_Archive/`。将共享数据放在 `00_Shared/<dataset>/<version>/`，将各批次放在 `01_Projects/<project>/<paper>/<case>/<batch>/`，将旧版原件放在 `99_Legacy/`。同一数据集由各论文引用同一份清单。工具在单批内按 SHA-256 去重，跨项目复用由作者选择已有数据版本。

## 1. 在本机盘点并编制清单

在项目根目录运行命令。使用 Python 3.12 或更新版本及 Git。脚本使用 Python 标准库，只有 `upload` 调用已授权的 rclone。示例假定项目已有指定结果目录。将 `FOLDER_ID` 换成本批独立空目录的 Google Drive ID。仅在本地打包时可省略该选项。

先用 `python tools/archive.py inventory` 只读统计 `data/`、`result/` 和 `cache/` 中的文件数与字节数，分别列出 Git 跟踪量、未跟踪多链接文件和未跟踪单链接文件。目录汇总按路径累计文件长度。估计可释放的磁盘空间时，另查入选文件的实际分配空间并排除仍有其他链接的文件。

```sh
python tools/archive.py plan 01_IDEA/archives/cold-v1.json result/01_voltage_violations/case33bw --source "case33bw, historical runs" --folder-id FOLDER_ID
python tools/archive.py list 01_IDEA/archives/cold-v1.json
```

日常归档可以列出多个文件或目录，范围限于 `data/` 和 `result/`。编制清单时暂停写入所选结果。默认收录 Git 未跟踪且至少 1 MiB 的文件。用 `--min-mib 0` 纳入小文件，用 `--volume-mib 1024` 设置每卷的压缩前目标大小。单个超大文件独占一卷。工具保留原路径，在清单中记录项目、当前 Git 提交、来源、目录 ID、字节数、内容摘要、卷名和卷内路径。若实际运行使用其他提交，在来源说明中登记实际运行版本并引用运行清单。

检查 JSON 中的文件范围、数据许可和目录权限。将清单与 `01_IDEA/evidence_map.md` 中对应证据编号、`run_manifest.json` 和使用的论文版本关联。原始输入在 `data/README.md` 中登记来源和恢复位置。清单可能包含受限制的路径，公开仓库只登记允许公开的索引。计划文件与已上传分卷分别记录状态。

### 投稿与返修

从本篇 `claims.md` 引用的 E 编号出发，按项目证据索引定位实际运行批次。将下例的 `RUN_ID` 换为所引目录名。可在一条命令中列出多个运行目录、跨算例汇总目录和获准归档的输入文件。

```sh
python tools/archive.py plan 01_IDEA/archives/submission-v1.json result/01_voltage_violations/case33bw/RUN_ID --submission --source "case33bw, submission v1, E07" --folder-id FOLDER_ID
```

`--submission` 收录指定范围内的普通文件，包括 Git 已跟踪文件、运行清单、小表格和绘图数据，不能与 `--min-mib` 同用。它只处理明确列出的路径。请先检查目录内的受限材料。后续命令改用 `submission-v1.json`。

逐项核对定稿引用的输入版本、结果、运行清单和图表。每项须能从固定的 Git 提交、归档清单或独立发布的数据版本恢复。缺项时补齐后再交付。稿件和代码随对应提交保留，避免将作者信息和受限原始数据一并上传。

## 2. 选择本地打包或上传

本地打包后请将清单副本与分卷保存在一起，便于离线恢复。目录应支持硬链接并留有容纳所选分卷的空间。已有同名分卷时命令停止。

```sh
python tools/archive.py pack 01_IDEA/archives/cold-v1.json ../cold-v1
```

作者明确指定上传范围和位置后，可直接从源文件分卷上传。将 `gdrive` 换成本机已配置的 Google Drive 远端名。此命令独立于本地打包，先向指定目录写入 `manifest.json`，再按顺序打包上传，每次只占用一卷临时空间。成功或失败后自动释放工具创建的临时分卷。研究文件和本地归档均保留。

```sh
python tools/archive.py upload 01_IDEA/archives/cold-v1.json --remote gdrive
```

断网后重跑同一条命令。工具先比对清单，再核对同名 ZIP 的字节数和 SHA-256。两项相符才跳过，缺卷重新上传。传输结束后再次核对所有分卷的云端元数据。目录有重名或其他材料、摘要缺失或不符时停止并保留原件。请核对来源，必要时另建批次。每批同时只用一个上传进程。

工具在 `cache/archive/` 按清单内容缓存压缩包大小和摘要。缓存缺失时从原文件重新打包比较，压缩环境不同可能导致 ZIP 摘要不同。清单中的文件摘要用于校验解压内容。上传不自动下载、清理原件或改写 Git 历史。

## 3. 按需恢复

用 `list` 列出所需分卷，从对应目录下载这些 ZIP 文件至 `../cold-v1`。若使用云端清单，可用下载的 `manifest.json` 替换示例中的清单路径。恢复工具只读本地分卷，输出目录须尚未创建。

```sh
python tools/archive.py list 01_IDEA/archives/cold-v1.json --only result/01_voltage_violations/case33bw
python tools/archive.py restore 01_IDEA/archives/cold-v1.json ../cold-v1 ../restored-v1 --only result/01_voltage_violations/case33bw
```

`--only` 接受原始文件或目录的项目相对路径。省略此项时处理整批。恢复工具按清单重建每个原始路径，共用同一份内容的文件也各自恢复。恢复中断时已写出的文件留在新目录中。需要独立校验时，可另外运行以下命令。

```sh
python tools/archive.py verify 01_IDEA/archives/cold-v1.json ../cold-v1
```

工具也能读取 AQPPF_Bayes 首批使用的 `paths.tsv`。用它作为 `list`、`restore` 或 `verify` 的清单参数，保留原有卷名。该批有些文件只登记了字节数，校验时检查长度和 ZIP CRC，有原始摘要时再核对 SHA-256。工具会分别报告核对数量。
