# project-template-lite

[简体中文](README.md) · **English**

A lightweight MATLAB template for reproducible power systems research.

Version: 2026.12.21

[![Use this template](https://img.shields.io/badge/Use_this_template-2da44e?style=for-the-badge&logo=github&logoColor=white)](https://github.com/wuhanichina/project-template-lite/generate) · [MIT License](LICENSE)

**Can a coauthor regenerate Figure 3 six months from now?** Keep the data, scripts, and run settings behind each figure together with the manuscript. When a reviewer asks how you obtained a result, you’ll know where to look.

## Get started

[Create a repository from this template](https://github.com/wuhanichina/project-template-lite/generate), clone it, and open the project root in **MATLAB R2025a or later**. For an existing study, bring over the parts you need and keep your Git history.

The two example workflows, `case33bw` and `case123`, show how to organize a study. You’ll need to supply your own network data, models, and methods to produce research results.

### 1. Name your project

Choose a short MATLAB identifier such as `FeederStudy`. Start with a letter and use only letters, digits, and underscores.

- Replace `ProjectName` throughout the project, including package references in MATLAB code and the entries in [case_list.json](02_PAPER/01_voltage_violations/config/case_list.json).
- Rename files and folders that contain the prefix, including the three MATLAB package folders. Keep the leading `+`.
- Review the changes with `git status`. After staging the renamed files, check for leftover references with `git grep -n ProjectName`.

The [bulk rename examples](README.md#批量替换-projectname-前缀) cover Windows, macOS, and Linux. Start with a clean checkout and set the replacement name first.

### 2. Define one question you can test

For example, *how does inverter reactive power control affect the frequency of overvoltage on a distribution feeder?*

In [story.md](01_IDEA/story.md), describe the feeder, operating conditions, and baseline. In [claims.md](01_IDEA/claims.md), specify the voltage limit and which buses and time steps to include. You might compare the fraction of time steps when any bus exceeds the limit. Use the same load and generation profiles for both runs.

Copy [paper-profile.example.yaml](02_PAPER/01_voltage_violations/config/paper-profile.example.yaml) to `paper-profile.yaml` in the same folder. Set the target journal and audience, then commit the profile. Keep personal details in a local `author-profile.yaml`.

### 3. Set up and run a case

| Location | What belongs here |
| --- | --- |
| `data/` | Network files, time series, and parameters needed to reproduce the study |
| `+FeederStudy_core/` | Your method and evaluation metrics |
| `+FeederStudy_sota/` | Baseline and comparison methods |
| `+FeederStudy_utils/` | Data loading, workflow helpers, and plotting |
| `cache/` | Intermediate files you can regenerate |
| `result/<paper>/<case>/` | Results, figures, and run records |

Once you’ve implemented the case, run it from the project root. With the example name above, choose one of these commands:

```matlab
FeederStudy_case33bw   % Run one case
FeederStudy            % Run all cases registered for the paper
```

Check `summary.txt` and `run_manifest.json` in the case’s results folder. To test reproducibility, set the cache aside and rerun the case from the same inputs. Compare the reported metrics.

## From results to manuscript

Give each claim an entry in the [evidence map](01_IDEA/evidence_map.md). Link it to the run, output table, and figure data. Record symbols and units in [symbols.md](01_IDEA/symbols.md). Keep manuscripts in `02_PAPER/` and references in `03_REFERENCE/`. Use the same paper ID under `02_PAPER/` and `result/`.

## Working with AI

Most project notes are in Chinese. Try this prompt with your coding assistant:

> Read the relevant AGENTS.md files and respond in English. Trace one claim to its inputs and outputs. Flag missing evidence and ask before running MATLAB.

## Related template

[Software-template-lite](https://github.com/wuhanichina/Software-template-lite/blob/main/README.en.md) helps you turn research code into a tool others can use.

## License

[MIT](LICENSE) covers the original template materials. [IEEEtran.cls](02_PAPER/01_voltage_violations/latex/IEEEtran.cls) and [IEEEtran.bst](02_PAPER/01_voltage_violations/latex/IEEEtran.bst) retain their own license terms.
