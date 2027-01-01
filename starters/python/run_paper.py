"""Run the registered example from the project root."""
import argparse
import json
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path
from uuid import uuid4

from src.solve import solve
from src.core import digest, injections, verify

ROOT = Path(__file__).resolve().parent
CASE = "injections"


def git(*args):
    if not (ROOT / ".git").exists():
        return None
    try:
        return subprocess.check_output(["git", *args], cwd=ROOT, stderr=subprocess.DEVNULL).decode().strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def run(paper, plot=False):
    if not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_-]*", paper):
        raise ValueError("Invalid paper ID")
    config = ROOT / "02_PAPER" / paper / "config/case_list.json"
    run_id = "r" + uuid4().hex
    folder = ROOT / "result" / paper / CASE / run_id
    folder.mkdir(parents=True)
    state = dict(example=True, paperId=paper, caseId=CASE, runId=run_id, command=[sys.executable, *sys.argv],
                 python=platform.python_version(), platform=platform.platform(),
                 git=git("rev-parse", "HEAD"), dirty=None,
                 input="data/injections.csv", cache=False,
                 seed="not_applicable", solver="not_applicable", status="failed")
    try:
        state["configSha256"] = digest(config)
        if json.loads(config.read_text(encoding="utf-8-sig")) != [CASE]:
            raise ValueError(f"{config}: register exactly one {CASE} task")
        status = git("status", "--porcelain")
        state["dirty"] = None if status is None else bool(status)
        source = folder / "input.csv"
        shutil.copyfile(ROOT / state["input"], source)
        state["inputSha256"] = digest(source)
        expected = injections(source)
        target = folder / "output.csv"
        solve(ROOT, folder, run_id, expected, state)
        verified = verify(folder, run_id, state["inputSha256"], expected)
        state.update(output=target.name, outputSha256=digest(target))
        if plot:
            from src.plotting import export
            state["figure"] = export(folder, verified)
        state["status"] = "completed"
    except Exception as exc:
        state["error"] = str(exc)
        raise
    finally:
        (folder / "run_manifest.json").write_text(json.dumps(state, indent=2), encoding="utf-8")
    return folder


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper")
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    print(run(args.paper, args.plot))
