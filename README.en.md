# project-template-lite

[简体中文](README.md) · **English**

A lightweight MATLAB template for reproducible power systems research.

Version: 2027.01.01

[![Use this template](https://img.shields.io/badge/Use_this_template-2da44e?style=for-the-badge&logo=github&logoColor=white)](https://github.com/wuhanichina/project-template-lite/generate) · [MIT License](LICENSE)

Start with a question worth years of work. Show what would change if you answered it, then choose a first study that can put your strongest idea to the test. Keep the reasoning, code and data together so another researcher can challenge the result and build on it.

## Get started

[Create a repository from this template](https://github.com/wuhanichina/project-template-lite/generate), clone it, and open the project folder. You can set up the files before you have a model or data. Running the case workflows requires **MATLAB R2025a or later**.

Most project notes are in Chinese. If you use an AI assistant, start with:

> Read the relevant AGENTS.md files. Help me explain what we want to change, what the first paper can establish, and which observation would make us reconsider. Leave MATLAB runs to me.

**Already have local commits?** Create an empty repository to preserve your history and tags. Use a normal Git push first. If only the GitHub connector can write to a new private repository, see the [import guide (Chinese)](github-import/README.md). Run `python github-import/prepare.py OWNER/REPO ../git-import-output v0.1.0 v0.2.0` with your own tag names to prepare files locally. This command does not upload anything. Verify the remote branch and tag object IDs after import.

### 1. Rename the project

Start with a clean checkout. Choose a short MATLAB identifier such as `GridStudy`. Start with a letter and use only letters, digits, and underscores.

1. Replace `ProjectName` in text files, including MATLAB package references and [case_list.json](02_PAPER/01_main_study/config/case_list.json).
2. Rename the top-level files and three package folders that use the prefix. The research note and blog examples are optional. Keep the leading `+` on package folders.
3. Review the changes with `git status` and stage the replacements, including the old paths.

For a batch rename, open the [existing scripts](README.md#批量替换项目名前缀) **before editing**. Choose PowerShell for Windows or the Bash block for your system (macOS or Linux). Set `$New` or `NEW` to your chosen name and run that block from the repository root.

### 2. Set up the first paper

The first paper uses the placeholder `01_main_study`. To rename it, use the same ID under `01_IDEA/`, `02_PAPER/` and `result/`. Update the default in `resolve_paper_result_dir.m` and the references to the old ID.

Write [vision.md](01_IDEA/vision.md) for someone encountering the project for the first time. Open with a concrete problem. Explain why it matters, what a breakthrough would let us understand or decide, and how the first paper moves us closer.

Once the author approves a paper, start with [story.md](01_IDEA/01_main_study/story.md) for its scope and [claims.md](01_IDEA/01_main_study/claims.md) for testable statements and their evidence. Add separate derivations, notation or figure plans only when useful. Reference shared methods and data once. Keep the folder ID stable if the reading order changes.

Copy [paper-profile.example.yaml](02_PAPER/01_main_study/config/paper-profile.example.yaml) to `paper-profile.yaml` in the same directory. Set `targetVenue` to your journal and choose your working language. For `readership`, choose `specialist`, `broad-discipline`, or `interdisciplinary`. Commit the paper profile. Keep your personal `author-profile.yaml` local.

The default editorial workflow uses Chinese for drafting and supports bilingual manuscripts. Asking an assistant to reply in English leaves those defaults in place.

### 3. Check your setup

Run these checks from the repository root after staging your changes:

```sh
git ls-files '*Project[N]ame*'
git grep --cached -n -I 'Project[N]ame'
git grep -n -I --untracked 'Project[N]ame'
```

All three checks should return no matches. Review new file names with `git status --short` as well. The brackets keep the search pattern intact during a batch rename. Open the case list and check that each entry matches a MATLAB file in the project root, without the `.m` extension.

**Setup is complete** when the names match and your paper profile is in place. The example cases contain placeholders. You’ll supply the network data, algorithms, and comparison methods.

Once the author has set the scope, focus on the agreed contribution. Identify the assumption, counterexample or comparison most likely to change the conclusion. When the evidence answers the question, finish the paper. Record new ideas separately for the author to consider.

## Run your first study

In [claims.md](01_IDEA/01_main_study/claims.md), state what you expect to learn, the strongest competing explanation, and the observation that would distinguish the two. Define the quantities, units and comparison conditions.

Keep inputs in `data/` and regenerable files in `cache/`. Put your method in `+GridStudy_core/`, baselines in `+GridStudy_sota/`, and shared helpers in `+GridStudy_utils/`.

Once you’ve implemented the case, choose the appropriate command in MATLAB from the project root. These examples assume you chose `GridStudy`.

```matlab
GridStudy_case33bw   % Run one case
GridStudy            % Run all registered cases
```

Check `summary.txt` and `run_manifest.json` under `result/01_main_study/<case>/<runId>/`. Each run gets a new directory. Use the returned `resultDir` and `runManifestFile` instead of constructing paths. Case summaries now identify runs by `paperId` and `runId`. The paper’s claims and the evidence map hold the former `claim` and `evidenceId` associations. The project entry writes a separate summary under `result/01_main_study/project/<runId>/` listing the case runs. Register selected results once in the [project evidence map](01_IDEA/evidence_map.md). Cite each evidence ID in the relevant paper’s claims and explain what it supports or contradicts.

Keep earlier runs when correcting a result. Give the replacement a new evidence ID. Moving unchanged files to an [archive](tools/README.md) only changes their storage location. At submission or revision, save the cited versions, run manifests and Git commit with the manuscript. To check reproducibility, set the cache aside and repeat the run with the same inputs.

For a simple figure, record `figurePlanId` and `claimId` in the paper’s story. Pass nonempty `PlotData` when exporting numerical results. Assign evidence IDs after reviewing the run.

For submission or revision, use [`plan --submission`](tools/README.md#投稿与返修) on the cited run directories and approved inputs. This includes small files and Git-tracked files in the selected paths. Check coverage against the paper’s references. Resuming an upload requires a matching file size and SHA-256 for each existing volume.

## Research roles and handoff

Use [00 for research design, 01 for execution and 02 for independent review](AGENTS.md#000102-协作). Codex can chair a discussion with Claude and Gemini on major decisions. Before running the study, give both roles the same question and the commit or package version of the agreed criteria. In a separate session, 01 delivers the inputs, code, manuscript and results. Keep the self-assessment separate.

Prefer Claude for 02 in a fresh, read-only session. Assign a different reviewer to any claim they led, implemented, wrote or corrected. Review the evidence first, then check the original criteria against the revision and read earlier judgments. The author decides on changes to scope.

For ongoing 00 work, the optional [Windows relay](tools/discuss.md#本机共享常驻服务) connects the original Codex and Claude sessions. Run `python -B docs/discuss.py codex --role 00 --status` to inspect configuration without registering. After the author enables the relay, replace `--status` with `--join` in each original session, using `claude` in Claude. Both clients may join at the same time. Joining can start the installed service.

Use the [handoff guide](tools/discuss.md#四种交接) to pass the task, version and criteria. The reviewer [accepts the work, requests a targeted revision, or refers a disputed criterion to the author](AGENTS.md#验收结论). Acceptance closes the round. Optional suggestions can wait.

## Optional peer discussion and literature checks

For every participant, select the latest high-end model in its family and confirm a reasoning level of Medium or higher before sending.

Configure [AI Roundtable and PowerLit MCP](tools/discuss.md) once in your client. Use either service on its own or combine them. The example uses mock mode. For live discussions, follow the [adapter setup](https://github.com/wuhanichina/AI-Roundtable/blob/67d39e9cf8e2b70c472ba50de7295d4aad2b3609/docs/LOCAL_MCP.md) with a client that supports approval forms. Use the meeting room to select models and reasoning levels individually.

> Use PowerLit to check the assumptions in the closest paper. Then ask Claude and Gemini to challenge claim C1 independently. What would each explanation predict under the same conditions? Which comparison could settle the question?

Review the participants and excerpts before sending. Use feedback to plan tests and cite the original paper, derivation or case result.

## Related template

[Software-template-lite](https://github.com/wuhanichina/Software-template-lite/blob/main/README.en.md) helps you turn research code into a tool others can use.

## License

[MIT](LICENSE) covers the original template materials. [IEEEtran.cls](02_PAPER/01_main_study/latex/IEEEtran.cls) and [IEEEtran.bst](02_PAPER/01_main_study/latex/IEEEtran.bst) retain their own license terms.
