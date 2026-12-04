# 01_voltage_violations results

This directory is paired with `02_PAPER/01_voltage_violations/`. The template
includes the directory READMEs. The paths below show where the MATLAB entries
write their summaries and run records and where the project can export figures.

```text
result/01_voltage_violations/
├── case33bw/
│   ├── summary.txt
│   ├── run_manifest.json
│   └── figures/
├── case123/
│   ├── summary.txt
│   ├── run_manifest.json
│   └── figures/
├── project_summary.txt
└── project/
    └── figures/
```

The example entries write summaries and run records with status `scaffold`.
Numerical results and figures require the project's input data and calculation
and plotting code.

Each formal case run writes `run_manifest.json` after exporting its outputs. The
manifest records the entry command, Git state, MATLAB/platform information,
solver visibility, case configuration, input files, cache snapshot, output
files, formal figure manifest paths, and evidence-registration reminder.

Formal paper figures must be written to `result/<paper>/<case>/figures/` through
`ProjectName_utils.plotting.save_figure`. That helper exports the MATLAB source
figure, PNG preview, SVG vector image, plot data CSV when provided, a JSONL
manifest, and a check report. The default IEEE profile also exports PDF.

Before a figure is treated as formal evidence, its metadata must include the
scientific/engineering question, data files, field/unit/dimension description,
global visual encoding, target layout size, command, key parameters, and random
seed or `not_applicable`.

Do not alter, smooth, crop, or relabel data for visual appeal. If a diagnostic
figure excludes points or changes log-axis zero handling, the original full-data
figure should still be kept and the diagnostic choice must be declared in the
manifest and check report.

Do not use screenshots, copy/paste, Python/Matplotlib, Excel, Origin, or
MATLAB `subplot`/`tiledlayout` composites as the formal figure export path.

Do not add extra generated-output subfolders unless a specific case needs them
and the author chooses that layout.

Do not commit generated result files unless the project owner explicitly decides
that a specific artifact is curated evidence.
