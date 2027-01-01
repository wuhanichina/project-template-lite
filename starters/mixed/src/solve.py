import os
import subprocess


def solve(root, folder, run_id, expected, state):
    paths = [str(root), os.getenv("MATLABPATH")]
    env = dict(os.environ, INJECTION_RUN_DIR=str(folder), MATLABPATH=os.pathsep.join(filter(None, paths)))
    state["matlabLog"] = "matlab.log"
    try:
        with (folder / state["matlabLog"]).open("xb") as log:
            subprocess.run(["matlab", "-sd", str(folder), "-batch", "check_injections"],
                           cwd=folder, env=env, stdout=log, stderr=subprocess.STDOUT, check=True)
    finally:
        version = folder / "version.txt"
        if version.exists():
            state["matlab"] = version.read_text(encoding="utf-8").strip()
