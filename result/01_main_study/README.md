# Run records

Each attempt gets a new `result/<paper>/<case>/<runId>/` directory.
Use `project` for cross-case summaries and list the contributing runs.
Keep reproducible inputs in `data/` and rebuildable intermediates in `cache/`.
Read previous runs only when reviewing existing results.

Write `run_manifest.json` after export or on failure. Include the command,
code revision, actual runtime and solver, configuration, input versions,
seed, cache use, status, errors and output paths. Preserve each stage of a
mixed run under the same ID. Check object IDs and units before comparing values.

Follow the [figure guidelines](../../docs/plotting.md) for `figures/`.
Register reviewed results in the [evidence map](../../01_IDEA/evidence_map.md).
Keep generated outputs local unless selected for publication.
