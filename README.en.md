# project-template-lite

[简体中文](README.md) · **English**

A lightweight MATLAB template for reproducible power systems research.

Version: 2026.12.23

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
2. Rename the six top-level files and three package folders that use the prefix. Keep the leading `+` on package folders.
3. Review the changes with `git status` and stage the replacements, including the old paths.

For a batch rename, open the [existing scripts](README.md#批量替换-projectname-前缀) **before editing**. Choose PowerShell for Windows or the Bash block for your system (macOS or Linux). Set `$New` or `NEW` to your chosen name and run that block from the repository root.

### 2. Set up the first paper

Keep the example paper ID, `01_voltage_violations`, for now. It’s the default folder name under both `02_PAPER/` and `result/`.

Copy [paper-profile.example.yaml](02_PAPER/01_voltage_violations/config/paper-profile.example.yaml) to `paper-profile.yaml` in the same directory. Set `targetVenue` to your journal and describe the question in `researchPurpose`. For `readership`, choose `specialist`, `broad-discipline`, or `interdisciplinary`. Commit the paper profile. Keep your personal `author-profile.yaml` local.

The default editorial workflow uses Chinese for drafting and supports bilingual manuscripts. Asking an assistant to reply in English leaves those defaults in place.

### 3. Check your setup

Run these checks from the repository root after staging your changes:

```sh
git ls-files '*Project[N]ame*'
git grep --cached -n 'Project[N]ame' -- '*.m' '*.json'
```

Both commands should print nothing. The brackets keep the search pattern intact during a batch rename. Open the case list and check that each entry matches a MATLAB file in the project root, without the `.m` extension.

**Setup is complete** when the names match and your paper profile is in place. The example cases contain placeholders. You’ll supply the network data, algorithms, and comparison methods.

## Run your first study

For example, how often does any bus exceed the upper voltage limit with and without inverter reactive power control? Define the limit and time interval in [claims.md](01_IDEA/claims.md). Use identical load and generation profiles for both runs.

Keep inputs in `data/` and regenerable files in `cache/`. Put your method in `+FeederStudy_core/`, baselines in `+FeederStudy_sota/`, and shared helpers in `+FeederStudy_utils/`.

Once you’ve implemented the case, choose the appropriate command in MATLAB from the project root. These examples assume you chose `FeederStudy`.

```matlab
FeederStudy_case33bw   % Run one case
FeederStudy            % Run all registered cases
```

Check `summary.txt` and `run_manifest.json` under `result/01_voltage_violations/<case>/`. Link each finding to its run, tables, and figure data in the [evidence map](01_IDEA/evidence_map.md). To check reproducibility, set the cache aside and repeat the run with the same inputs.

## Related template

[Software-template-lite](https://github.com/wuhanichina/Software-template-lite/blob/main/README.en.md) helps you turn research code into a tool others can use.

## License

[MIT](LICENSE) covers the original template materials. [IEEEtran.cls](02_PAPER/01_voltage_violations/latex/IEEEtran.cls) and [IEEEtran.bst](02_PAPER/01_voltage_violations/latex/IEEEtran.bst) retain their own license terms.
