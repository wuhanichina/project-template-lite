# 将本地 Git 历史原样推送到 GitHub

适用于已有本地提交、需要保留提交编号与标签的项目。先从项目根目录核对工作区、目标仓库、可见性和授权范围。建仓与上传私有材料分开核对。检查所选引用可达的全部历史，包括过去删除的敏感文件。Git bundle 不包含未提交的文件、Git LFS 实体或子模块仓库。涉及这些材料时另行核实交付范围。

## 1. 优先使用正常推送

以下示例只推 main 和两个指定标签。按项目实际情况修改列表，无标签时删去标签参数。已有远端历史先 fetch 并核对共同祖先、分支保护与协作要求。遇到分叉、同名异值标签或策略拒绝时停止，保留双方历史。

```bash
git status --short --branch
git remote -v
git ls-remote --refs origin
git show-ref --verify refs/heads/main refs/tags/v0.1.0 refs/tags/v0.2.0
git push --atomic -u origin refs/heads/main:refs/heads/main refs/tags/v0.1.0 refs/tags/v0.2.0
```

命令行登录与 GitHub 连接器授权相互独立。证书错误先核对环境提供的信任链，保留 TLS 验证。认证失败时检查当前账号、仓库授权及可用连接器。已有项目仅需提交新改动时，可通过连接器在已核对的父提交上生成一个新提交，再按协作规则更新分支或发起 PR。逐文件重新提交会改变原提交编号。

## 2. 仅对私有空仓执行一次性导入

仅当正常 Git 推送缺少可用认证、已获准上传所选完整历史、目标确实为空且允许创建工作流时采用。先从 GitHub 核对 OWNER/REPO、私有状态、默认分支 main、无分支和标签。查询失败或无权限不能证明仓库为空。通过 Use this template、README、许可证或 .gitignore 初始化过的仓库已有历史，不适用。禁止通过删除原有引用来满足条件。

需要 Git、Python 3.10+、完整的本地 SHA-1 仓库、可写 GitHub 连接器和允许使用的 GitHub Actions。工作流使用 GitHub 托管 Linux 运行器及仓库内置的 contents: write 权限，可能占用 Actions 分钟。模板不自动安装工作流。禁止传递私人令牌或为导入放宽组织与分支保护策略。公开仓库、超限文件、含工作流且受更新策略限制的历史及多个开发分支，优先改用有权限的标准 Git 客户端。

### 在本地准备

```bash
python github-import/prepare.py OWNER/REPO ../git-import-output v0.1.0 v0.2.0
```

[准备脚本](prepare.py)只读本地引用，输出目录必须新建在源仓库外。运行前核对 main 已含拟交付改动。只选 main 与显式列出的标签。产生以下三项材料。

- `history.bundle` 保存引用可达的 Git 对象。核对脚本打印的 SHA-256 与 Git blob ID。单文件达到 100 MiB 时停止，连接器也可能有更低的限制。
- `refs.txt` 逐行记录对象编号与完整引用名。附注标签记录标签对象自身。留在本地供验收。
- `import-history.yml` 固定目标仓库、校验值和引用。先审阅生成的工作流，确认目标与清单一致。不得把输出目录提交到源仓库或模板。

### 通过 GitHub 连接器导入

1. 最后一次核对空仓。用 create_file 省略 branch，仅创建 `.github/workflows/import-history.yml`，内容逐字使用生成的 YAML。保存首条临时提交 A 和工作流 blob ID。首提交只创建工作流，路径过滤器等待下一次提交。
2. 用 create_blob 以 base64 编码上传原始 bundle 字节。必要时在本地分块读取，合并原始字节后统一编码。核对返回的 blob ID 等于本地 `git hash-object ../git-import-output/history.bundle`。不得把编码后的字符串作为普通文本写入。
3. 用 create_tree 保留原工作流并加入根目录 `history.bundle`。可用 A 的树作基础，或显式提供上述两个 blob，文件模式均为 100644。用 create_commit 以 A 为唯一父提交生成 B。确认 A 到 B 仅新增 bundle，main 仍为 A，再用 update_ref 非强制快进至 B。保存 A、B 的完整编号。
4. 按 B 和 push 事件查询工作流及作业日志。运行器检查临时提交数量、路径、远端引用、文件散列和所有对象编号，执行 git fsck，再用一次原子推送替换本次临时 main 并创建指定标签。main 的租约只允许当前提交 B，标签的空租约要求标签尚不存在。成功后 main 和标签可达的历史中没有临时工作流和 bundle。GitHub 仍可能保留运行记录与临时对象。

### 失败恢复

先读对应版本的官方文档、原始错误日志和社区已知问题。记录失败步骤、A、B、作业地址与当前远端引用。已提交 B 后若连接中断，先回读引用和在途任务。已经匹配则进入验收。只有远端仍精确等于本次 B、无其他引用且确认为暂时性运行故障时，才重跑同一作业。只有 A 时先核对文件内容及来源，再续接第 2 步。校验失败、并发变化、权限不足或来源不明时保留现场，停止写入。禁止无条件强推、反复初始化或把已有仓库当作临时仓库。

## 3. 从远端独立核验

可用已认证的 Git 客户端执行下列命令。若本机仍无 Git 登录，使用连接器或获授权的其他环境查询同一组完整引用。不能只凭作业成功或本地跟踪分支判定完成。

```bash
git ls-remote --refs origin
git clone --no-checkout https://github.com/OWNER/REPO.git ../verify-import
git -C ../verify-import fsck --full
git -C ../verify-import log --oneline --decorate main
```

对照本地锁定的编号，检查 main、每个标签及其指向的提交。附注标签要核对 refs/tags 下的原始对象编号，仅查提交接口会漏掉标签对象差异。检查远端文件清单或关键资产、提交数和父子关系。报告仓库链接、远端核验结果及未核实项。常规开发恢复正常推送流程。

参考 [git bundle](https://git-scm.com/docs/git-bundle)、[原子推送与显式租约](https://git-scm.com/docs/git-push)、[GitHub 引用接口](https://docs.github.com/en/rest/git/refs)、[工作流权限](https://docs.github.com/en/actions/tutorials/authenticate-with-github_token)。
