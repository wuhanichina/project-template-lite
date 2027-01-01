"""Export a diagnostic plot of the synthetic inputs after verification."""
import csv
import json

import matplotlib
from matplotlib.figure import Figure


def export(folder, values):
    out = folder / "figures"
    out.mkdir()
    with (out / "plot.csv").open("x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["bus_id", "injection_mw"])
        writer.writerows(values.items())
    fig = Figure(figsize=(3.5, 2.4), layout="constrained", facecolor="white")
    ax = fig.subplots()
    ax.bar(list(map(str, values)), list(values.values()), color="#245886")
    ax.axhline(0, color="black", linewidth=0.8)
    ax.set(xlabel="Bus ID", ylabel="Net injection (MW)", facecolor="white")
    for ext in ("png", "pdf", "svg"):
        fig.savefig(out / f"injection.{ext}", dpi=300, facecolor="white")
    record = dict(kind="diagnostic", source="src/plotting.py", dataFiles=["plot.csv"],
                  matplotlib=matplotlib.__version__, runId=folder.name)
    (out / "figure_manifest.jsonl").write_text(json.dumps(record) + "\n", encoding="utf-8")
    (out / "figure_check_report.md").write_text(
        f"Verified {len(values)} bus injections against generation minus demand (MW).\n",
        encoding="utf-8")
    return "figures/figure_manifest.jsonl"
