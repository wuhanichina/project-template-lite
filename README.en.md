# project-template-lite

[简体中文](README.md) · **English**

A lightweight template for reproducible power systems research.

Version: 2027.01.01

[![Use this template](https://img.shields.io/badge/Use_this_template-2da44e?style=for-the-badge&logo=github&logoColor=white)](https://github.com/wuhanichina/project-template-lite/generate) · [MIT License](LICENSE)

Start with a question worth years of work. Show what would change if you answered it, then choose a first study that can put your strongest idea to the test. Keep the reasoning, code and data together so another researcher can challenge the result and build on it.

## Get started

On macOS, use `python3` for the commands below. From a clean Git clone, use Python 3.10+ to create a sibling directory. Pick one command. Choose a name of up to 47 letters, digits and underscores, starting with a letter and ending with a letter or digit. Use `--parent` to choose an existing parent directory. Run `git init` in the new folder. For existing studies, preserve local entry points, environments and results.

```sh
python tools/init_project.py GridStudy --language matlab
python tools/init_project.py GridStudy --language python
python tools/init_project.py GridStudy --language mixed
```

## Workflow

<!-- routes -->
<!-- matlab -->
### MATLAB

Run `ProjectName` in MATLAB R2025a or later. Both example manifests should report `scaffold`. Supply data, models, solver settings and plots as described in the [MATLAB guide](docs/matlab.md). Chinese labels default to PingFang SC on macOS and Microsoft YaHei on Windows. Run `setenv("PAPER_CHINESE_FONT", "Noto Sans SC")` in MATLAB before creating figures to select another installed font. For a trusted FIG from another machine, use `ProjectName_utils.plotting.open_figure_copy("mac_font.fig", "Noto Sans SC")` to replace that family with the configured Chinese font in a copy. Export to a new run to record the mapping.

<!-- python -->
### Python

Run `python run_paper.py 01_main_study` with Python 3.10+. The example computes generation minus demand in MW using the standard library. Run `python -m unittest discover -s tests`. For a diagnostic plot, run `python -m pip install ".[plot]"` and append `--plot` to the run command.

<!-- mixed -->
### Python and MATLAB

Run `python run_paper.py 01_main_study` with Python 3.10+ and MATLAB R2025a+. Python stages the data, MATLAB runs `check_injections.m` and Python checks net injections by run and bus ID (absolute tolerance 1e-9 MW). Each run retains `matlab.log` and plots use the verified output. Run `python -m unittest discover -s tests`. For a diagnostic plot, run `python -m pip install ".[plot]"` and append `--plot` to the run command.

The launcher checks `MATLAB_BIN` first, then `PATH`, then the newest standard Mac bundle from R2025a onward under `/Applications`. To pin a release, run `export MATLAB_BIN="/Applications/MATLAB_R2026a.app/bin/matlab"` with the installed version. The manifest records the launcher and runtime version.

<!-- end routes -->

## Working on macOS

Check `python3 --version`. Run `python3 -m venv .venv` and `source .venv/bin/activate` in the project root to use the `python` commands above. Use Python 3.10+ for setup and examples, or 3.12+ for archiving. Create an environment on each machine and preserve filename case. Case inputs and archives exclude Finder’s `.DS_Store`.

For MATLAB on Apple silicon, install a [compatible Java runtime](https://www.mathworks.com/support/requirements/apple-silicon.html) and check the solver interfaces used by your study.

## Set up the first paper

Use the same paper ID under `01_IDEA/`, `02_PAPER/` and `result/`. Update the entry point and [case list](02_PAPER/01_main_study/config/case_list.json) together.

Write [vision.md](01_IDEA/vision.md) for someone encountering the project for the first time. Open with a concrete problem. Explain why it matters, what a breakthrough would let us understand or decide, and how the first paper moves us closer.

Once the author approves a paper, start with [story.md](01_IDEA/01_main_study/story.md) for its scope and [claims.md](01_IDEA/01_main_study/claims.md) for testable statements and their evidence. Add separate derivations, notation or figure plans only when useful. Reference shared methods and data once. Keep the folder ID stable if the reading order changes.

Copy [paper-profile.example.yaml](02_PAPER/01_main_study/config/paper-profile.example.yaml) to `paper-profile.yaml` in the same directory. Set `targetVenue` to your journal and choose your working language. For `readership`, choose `specialist`, `broad-discipline`, or `interdisciplinary`. Commit the paper profile. Keep your personal `author-profile.yaml` local.

The default editorial workflow uses Chinese for drafting and supports bilingual manuscripts. Asking an assistant to reply in English leaves those defaults in place.

Once the author has set the scope, focus on the agreed contribution. Identify the assumption, counterexample or comparison most likely to change the conclusion. When the evidence answers the question, finish the paper. Record new ideas separately for the author to consider.

## Run your first study

In [claims.md](01_IDEA/01_main_study/claims.md), state what you expect to learn, the strongest competing explanation, and the observation that would distinguish the two. Define the quantities, units and comparison conditions.

Keep inputs in `data/` and rebuildable files in `cache/`. Check `result/<paper>/<case>/<runId>/run_manifest.json` for each attempt. Register reviewed results in the [evidence map](01_IDEA/evidence_map.md) and cite the IDs in the paper’s claims.

Keep earlier runs when correcting a result. Give the replacement a new evidence ID. Moving unchanged files to an [archive](tools/README.md) only changes their storage location. At submission or revision, save the cited versions, run manifests and Git commit with the manuscript. To check reproducibility, set the cache aside and repeat the run with the same inputs.

For a simple figure, record `figurePlanId` and `claimId` in the paper’s story. Keep [source code and nonempty plot data](docs/plotting.md) when exporting numerical results. Assign evidence IDs after reviewing the run.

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
