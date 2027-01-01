# Adapted from Software-template-lite deaefd2. Copyright (c) 2026 Han Wu. See LICENSE (MIT).
"""Connect the current local 00 session to the shared Windows relay."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

from bind_peers import PEERS, auto_bind, join_lock, project_peers
from peer_start import check_session, start


def git(*argv):
    return subprocess.check_output(["git", *argv], encoding="utf-8", timeout=15).strip()


def location():
    if any(os.environ.get(k) for k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE")):
        raise ValueError("Run from a normal worktree without Git directory overrides.")
    common = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir"))
    if common.name != ".git" or git("rev-parse", "--is-bare-repository") != "false":
        raise ValueError("A local working tree is required.")
    root = common.parent.resolve()
    box = root / ".local/peers"
    # Check the main worktree, even when invoked from a linked checkout.
    paths = [".local/peers/" + name for name in (
        "provider.py", "peer-settings.json", "rounds/id/question.md",
        "topics/id/1", "paused", "session-paused", "join.lock", "usage-warnings.log", "previous-id/provider.py")]
    if (box.resolve() != box or git("-C", str(root), "ls-files", "--", ".local/peers")
            or set(git("-C", str(root), "check-ignore", "--", *paths).splitlines()) != set(paths)):
        raise ValueError("The local mailbox must be outside version control.")
    return box


def shared_provider():
    base = Path.home() / ".local/share"
    return base / "SoftwareTemplateLite/peers/v1/provider.py"


def mailbox_status(box):
    if any((box / flag).exists() for flag in ("paused", "session-paused")):
        return "paused"
    provider = box / "provider.py"
    if not provider.exists():
        if provider.is_symlink() or any((box / name).exists() for name in ("rounds", "topics")):
            return "unconfigured"
        if (box / "peer-settings.json").exists() and not set(PEERS) <= set(project_peers(box)):
            return "unconfigured"
        return "available"
    if not provider.is_file() or provider.resolve() != provider or not set(PEERS) <= set(project_peers(box)):
        return "unconfigured"
    return "configured"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sender", choices=PEERS)
    parser.add_argument("--role", required=True, choices=("00",))
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--status", action="store_true", help="Read local configuration only.")
    action.add_argument("--join", action="store_true", help="Register and join the current 00 session.")
    args = parser.parse_args()
    if os.name != "nt":
        if args.status:
            print("unsupported: Windows relay only. See tools/discuss.md for file handoff.")
            return
        parser.error("Use the file handoff in tools/discuss.md on this platform.")
    if any(os.getenv(k) for k in ("CI", "STUDIO_DISCUSSION_ACTIVE", "ROUNDTABLE_MEMBER")):
        parser.error("Only a local Windows 00 session can join.")
    if Path.cwd().resolve() != Path(__file__).resolve().parents[1]:
        parser.error("Run this command from the paper repository root.")
    host = shared_provider().parent / "resident.py"
    support = host.parent / "resident" / "discuss.py"
    if any(not f.is_file() or f.resolve() != f for f in (host, support, shared_provider())):
        print("unconfigured")
        return
    box = location()
    state = mailbox_status(box)
    if args.status or state in ("paused", "unconfigured"):
        print(state)
        return
    check_session(args.sender, host)
    with join_lock(box):
        if mailbox_status(box) == "available":
            auto_bind(box)
        state = mailbox_status(box)
        if state != "configured":
            print(state)
            return
        print(start(args.sender, box, host))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        sys.exit(str(exc))
