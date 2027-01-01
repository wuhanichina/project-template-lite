import os
import subprocess


def solve(root, folder, run_id, expected, state):
    paths = [str(root), os.getenv("MATLABPATH")]
    env = dict(os.environ, MATLABPATH=os.pathsep.join(filter(None, paths)))
    try:
        subprocess.run(["matlab", "-sd", str(folder), "-batch", "check_injections"],
                       cwd=folder, env=env, check=True)
    finally:
        version = folder / "version.txt"
        if version.exists():
            state["matlab"] = version.read_text().strip()
