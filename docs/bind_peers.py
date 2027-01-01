# Adapted from Software-template-lite deaefd2. Copyright (c) 2026 Han Wu. See LICENSE (MIT).
"""Initialize the project mailbox once and preserve existing settings."""
from contextlib import contextmanager
import json
import os
from pathlib import Path
import tempfile
import time

PEERS = ("codex", "claude")


LAUNCHER = '''# software-template-lite shared provider v1
import os
from pathlib import Path
import runpy
import sys

sys.stderr.reconfigure(encoding="utf8")

if not sys.flags.isolated or not sys.dont_write_bytecode or os.getenv("STUDIO_DISCUSSION_ACTIVE") != "1":
    raise SystemExit("Use the discussion entry point.")
if len(sys.argv) != 2 or sys.argv[1] not in ("claude", "codex"):
    raise SystemExit("Invalid peer.")
box = Path(__file__).resolve().parent
base = Path.home() / ".local/share"
shared = base / "SoftwareTemplateLite/peers/v1/provider.py"
if not shared.is_absolute() or shared.resolve(strict=True) != shared or shared.parent == box:
    raise SystemExit("Invalid shared adapter.")
os.chdir(box)
sys.path.insert(0, str(shared.parent))
runpy.run_path(str(shared), run_name="__main__")
'''


def project_peers(box):
    path = box / "peer-settings.json"
    if not path.is_file() or path.resolve() != path:
        raise ValueError("Create an independent peer-settings.json in the project mailbox.")
    settings = json.loads(path.read_text("utf-8-sig"))
    peers = settings.get("peers") if isinstance(settings, dict) else None
    if not isinstance(peers, list) or not all(isinstance(peer, str) for peer in peers):
        raise ValueError("Check the existing project peer settings.")
    return peers


@contextmanager
def join_lock(box):
    """Serialize registration and joining for all worktrees sharing this mailbox."""
    import msvcrt

    box.mkdir(parents=True, exist_ok=True)
    path = box / "join.lock"
    if path.resolve() != path:
        raise ValueError("Check the mailbox lock path.")
    with path.open("a+b") as lock:
        deadline = time.monotonic() + 35
        while True:
            try:
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
                break
            except OSError:
                if time.monotonic() >= deadline:
                    raise TimeoutError("Another join may be active. Check the relay with local.")
                time.sleep(0.1)
        try:
            yield
        finally:
            msvcrt.locking(lock.fileno(), msvcrt.LK_UNLCK, 1)


def publish_new(path, content):
    """Windows rename publishes a complete file and preserves any existing target."""
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        pending = Path(tmp) / path.name
        pending.write_bytes(content.encode("utf8"))
        os.rename(pending, path)


def auto_bind(box):
    target = box / "provider.py"
    if target.exists() or target.is_symlink() or any((box / name).exists() for name in ("rounds", "topics")):
        return
    settings = box / "peer-settings.json"
    if not settings.exists():
        publish_new(settings, json.dumps({"peers": list(PEERS)}, indent=2))
    if not set(PEERS) <= set(project_peers(box)):
        return
    publish_new(target, LAUNCHER)
