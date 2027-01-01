# Adapted from Software-template-lite deaefd2. Copyright (c) 2026 Han Wu. See LICENSE (MIT).
"""Register the working directory and join using the current client identity."""
import json
import os
import runpy
import subprocess
import uuid
import sys
from pathlib import Path


def check_session(client, host):
    """Check the original client before creating project files or registering a root."""
    sid = os.getenv("CODEX_THREAD_ID")
    if client == "claude":
        if sid:
            raise ValueError("Run this command from the Claude session.")
        # Reuse the installed relay's identity lookup, including its Windows parent lookup.
        identify = runpy.run_path(str(host)).get("claude_self")
        sid = identify() if callable(identify) else None
    if not sid or str(uuid.UUID(sid)) != sid:
        raise ValueError("Open the original 00 client session in the repository root.")
    if client == "claude":
        matches = 0
        for file in (Path.home() / ".claude/sessions").glob("*.json"):
            try:
                record = json.loads(file.read_text(encoding="utf8"))
                if record["sessionId"] == sid and Path(record["cwd"]).resolve() == Path.cwd().resolve():
                    matches += 1
            except (KeyError, TypeError, ValueError, OSError):
                continue
        if matches != 1:
            raise ValueError("Claude session unavailable or ambiguous in this repository.")


def start(client, box, host):
    cmd = [sys.executable, "-I", "-B", str(host)]
    subprocess.run(cmd + ["register", str(Path.cwd()), str(box)], check=True, timeout=10)
    return subprocess.check_output(cmd + ["join", client], encoding="utf8", timeout=10).strip()
