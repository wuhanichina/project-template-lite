import os
from pathlib import Path
import re
import shutil
import subprocess
import sys


def matlab_command(applications=Path("/Applications")):
    """Honor an explicit launcher, then PATH, then the latest supported Mac bundle."""
    override = os.environ.get("MATLAB_BIN")
    if override:
        path = Path(override).expanduser()
        if path.is_absolute() and path.is_file() and os.access(path, os.X_OK):
            return str(path)
        raise FileNotFoundError(f"MATLAB_BIN must name an executable by absolute path: {path}")
    command = shutil.which("matlab")
    if command:
        return os.path.abspath(command)
    if sys.platform == "darwin":
        for app in sorted(applications.glob("MATLAB_R*.app"), reverse=True):
            if not re.fullmatch(r"MATLAB_R[0-9]{4}[ab][.]app", app.name) or app.name < "MATLAB_R2025a.app":
                continue
            path = app / "bin" / "matlab"
            if path.is_file() and os.access(path, os.X_OK):
                return str(path)
    raise FileNotFoundError("Set MATLAB_BIN to the MATLAB launcher or add it to PATH.")


def solve(root, folder, run_id, expected, state):
    paths = [str(root), os.getenv("MATLABPATH")]
    env = dict(os.environ, INJECTION_RUN_DIR=str(folder), MATLABPATH=os.pathsep.join(filter(None, paths)))
    state["matlabCommand"] = matlab_command()
    state["matlabLog"] = "matlab.log"
    try:
        with (folder / state["matlabLog"]).open("xb") as log:
            subprocess.run([state["matlabCommand"], "-sd", str(folder), "-batch", "check_injections"],
                           cwd=folder, env=env, stdout=log, stderr=subprocess.STDOUT, check=True)
    finally:
        version = folder / "version.txt"
        if version.exists():
            state["matlab"] = version.read_text(encoding="utf-8").strip()
