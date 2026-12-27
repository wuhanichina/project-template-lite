# project-template-lite

[简体中文](README.md) · **English**

A lightweight MATLAB template for reproducible power systems research.

Version: 2026.12.27

[![Use this template](https://img.shields.io/badge/Use_this_template-2da44e?style=for-the-badge&logo=github&logoColor=white)](https://github.com/wuhanichina/project-template-lite/generate) · [MIT License](LICENSE)

**Can a coauthor regenerate Figure 3 six months from now?** Keep the data, scripts, and run settings behind each figure together with the manuscript. When a reviewer asks how you obtained a result, you’ll know where to look.

## Get started

[Create a repository from this template](https://github.com/wuhanichina/project-template-lite/generate), clone it, and open the project folder. You can set up the files before you have a model or data. Running the case workflows requires **MATLAB R2025a or later**.

Most project notes are in Chinese. If you use an AI assistant, start with:

> Read the relevant AGENTS.md files and explain the setup in English. I’m studying voltage regulation on distribution feeders. Help me choose a project name and define one testable claim. Show me which files you’d change before editing them. Leave MATLAB runs to me.

**Already have local commits?** Create an empty repository to preserve your history and tags. Use a normal Git push first. If only the GitHub connector can write to a new private repository, see the [import guide (Chinese)](github-import/README.md). Run `python github-import/prepare.py OWNER/REPO ../git-import-output v0.1.0 v0.2.0` with your own tag names to prepare files locally. This command does not upload anything. Verify the remote branch and tag object IDs after import.

### 1. Rename the project

Start with a clean checkout. Choose a short MATLAB identifier such as `FeederStudy`. Start with a letter and use only letters, digits, and underscores.

1. Replace `ProjectName` in text files, including MATLAB package references and [case_list.json](02_PAPER/01_voltage_violations/config/case_list.json).
2. Rename the top-level files and three package folders that use the prefix. The research note and blog examples are optional. Keep the leading `+` on package folders.
3. Review the changes with `git status` and stage the replacements, including the old paths.

For a batch rename, open the [existing scripts](README.md#批量替换项目名前缀) **before editing**. Choose PowerShell for Windows or the Bash block for your system (macOS or Linux). Set `$New` or `NEW` to your chosen name and run that block from the repository root.

### 2. Set up the first paper

Keep the example paper ID, `01_voltage_violations`, for now. It’s the default folder name under `01_IDEA/`, `02_PAPER/`, and `result/`.

Use [vision.md](01_IDEA/vision.md) for the long-term research question and the role of each paper. Once the author approves a paper, start with [story.md](01_IDEA/01_voltage_violations/story.md) for its scope and [claims.md](01_IDEA/01_voltage_violations/claims.md) for testable statements and their evidence. Add separate derivations, notation or figure plans only when useful. Reference shared methods and data once. Keep the folder ID stable if the reading order changes.

Copy [paper-profile.example.yaml](02_PAPER/01_voltage_violations/config/paper-profile.example.yaml) to `paper-profile.yaml` in the same directory. Set `targetVenue` to your journal and choose your working language. For `readership`, choose `specialist`, `broad-discipline`, or `interdisciplinary`. Commit the paper profile. Keep your personal `author-profile.yaml` local.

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

## Run your first study

For example, how often does any bus exceed the upper voltage limit with and without inverter reactive power control? Define the limit and time interval in [claims.md](01_IDEA/01_voltage_violations/claims.md). Use identical load and generation profiles for both runs.

Keep inputs in `data/` and regenerable files in `cache/`. Put your method in `+FeederStudy_core/`, baselines in `+FeederStudy_sota/`, and shared helpers in `+FeederStudy_utils/`.

Once you’ve implemented the case, choose the appropriate command in MATLAB from the project root. These examples assume you chose `FeederStudy`.

```matlab
FeederStudy_case33bw   % Run one case
FeederStudy            % Run all registered cases
```

Check `summary.txt` and `run_manifest.json` under `result/01_voltage_violations/<case>/<runId>/`. Each run gets a new directory. Use the returned `resultDir` and `runManifestFile` instead of constructing paths. Case summaries now identify runs by `paperId` and `runId`. The paper’s claims and the evidence map hold the former `claim` and `evidenceId` associations. The project entry writes a separate summary under `result/01_voltage_violations/project/<runId>/` listing the case runs. Register selected results once in the [project evidence map](01_IDEA/evidence_map.md). Cite each evidence ID in the relevant paper’s claims and explain what it supports or contradicts.

Keep earlier runs when correcting a result. Give the replacement a new evidence ID. Moving unchanged files to an [archive](tools/README.md) only changes their storage location. At submission or revision, save the cited versions, run manifests and Git commit with the manuscript. To check reproducibility, set the cache aside and repeat the run with the same inputs.

For a simple figure, record `figurePlanId` and `claimId` in the paper’s story. Pass nonempty `PlotData` when exporting numerical results. Assign evidence IDs after reviewing the run.

For submission or revision, use [`plan --submission`](tools/README.md#投稿与返修) on the cited run directories and approved inputs. This includes small files and Git-tracked files in the selected paths. Check coverage against the paper’s references. Resuming an upload requires a matching file size and SHA-256 for each existing volume.

## Optional peer discussion and literature checks

Use the latest high-end model in each family with reasoning effort set to Medium or higher. This applies to the primary assistant, host, invited peers and reviewers. Check each client or adapter before sending. If either setting is unavailable or unclear, pause that call and explain why. Do not silently downgrade.

Use [AI Roundtable and PowerLit MCP](tools/discuss.md) separately or together. Configure them once in your MCP client. The example starts Roundtable in mock mode. For real consultations, use the [local adapter instructions](https://github.com/wuhanichina/AI-Roundtable/blob/67d39e9cf8e2b70c472ba50de7295d4aad2b3609/docs/LOCAL_MCP.md) and a client that supports approval forms. The consultation tool selects peers. Use the existing Roundtable meeting room when you need to select individual models and reasoning levels.

> Check how the closest paper defines a voltage violation using PowerLit. Then ask Claude and Gemini to assess claim C1 independently. Explain any disagreement and suggest the smallest useful test. Leave the manuscript unchanged.

Review the participants and excerpts before sending. Cite the original passage, derivation or case result. A reviewer’s suggestion can guide a new test. Neither service is required to run MATLAB.

## Related template

[Software-template-lite](https://github.com/wuhanichina/Software-template-lite/blob/main/README.en.md) helps you turn research code into a tool others can use.

## License

[MIT](LICENSE) covers the original template materials. [IEEEtran.cls](02_PAPER/01_voltage_violations/latex/IEEEtran.cls) and [IEEEtran.bst](02_PAPER/01_voltage_violations/latex/IEEEtran.bst) retain their own license terms.
