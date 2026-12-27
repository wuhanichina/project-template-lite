"""Prepare a one-time import for an authorized, empty private GitHub repository."""
import argparse
import hashlib
import re
import subprocess
from pathlib import Path


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", help="OWNER/REPO")
    parser.add_argument("directory", type=Path, help="new directory outside the worktree")
    parser.add_argument("tags", nargs="*", help="exact tag names, without refs/tags/")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_][A-Za-z0-9_.-]*", args.repository):
        parser.error("Expected a simple OWNER/REPO name")
    if len(set(args.tags)) != len(args.tags):
        parser.error("Duplicate tag")
    root = Path(git("rev-parse", "--show-toplevel")).resolve()
    out = args.directory.resolve()
    if root == out or root in out.parents or out.exists():
        parser.error("Choose a new directory outside the source tree")
    if git("rev-parse", "--is-shallow-repository") != "false" or git("replace", "-l"):
        parser.error("Use complete history without replacement objects")
    if git("rev-parse", "--show-object-format") != "sha1":
        parser.error("This example requires a SHA-1 repository")
    refs = ["refs/heads/main"]
    for tag in args.tags:
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.+/\-]*", tag):
            parser.error("Only simple tag names are supported")
        ref = "refs/tags/" + tag
        git("check-ref-format", ref)
        refs.append(ref)
    ids = {ref: git("show-ref", "--verify", "--hash", ref) for ref in refs}
    git("fsck", "--full")
    out.mkdir()
    bundle = out / "history.bundle"
    git("bundle", "create", str(bundle), *refs)
    git("bundle", "verify", str(bundle))
    listed = dict(line.split()[::-1] for line in git("bundle", "list-heads", str(bundle)).splitlines())
    if listed != ids:
        raise SystemExit("Source refs changed during preparation")
    if bundle.stat().st_size >= 100 * 1024 * 1024:
        raise SystemExit("Bundle too large for this single-blob method")
    digest = hashlib.sha256(bundle.read_bytes()).hexdigest()
    # Fetch into a separate namespace. Preserve annotated tag object IDs.
    fetch, push, checks, leases = [], [], [], []
    for i, (ref, oid) in enumerate(ids.items()):
        local = f"refs/import/r{i}"
        fetch.append(f"{ref}:{local}")
        push.append(f"{local}:{ref}")
        checks.append(f'test "$(git rev-parse {local})" = {oid}')
        leases.append(f'--force-with-lease={ref}:' + ('"$GITHUB_SHA"' if i == 0 else ''))
    commands = [
        "set -euo pipefail",
        'test "$(git rev-parse HEAD)" = "$GITHUB_SHA"',
        'test "$(git rev-list --count HEAD)" = 2',
        'test "$(git ls-tree -r --name-only HEAD^)" = .github/workflows/import-history.yml',
        'test "$(git diff --name-only HEAD^ HEAD)" = history.bundle',
        'test "$(git ls-remote --refs origin)" = "$(printf "%s\\trefs/heads/main" "$GITHUB_SHA")"',
        f"echo '{digest}  history.bundle' | sha256sum -c -",
        "git bundle verify history.bundle",
        "git fetch --no-tags ./history.bundle " + " ".join(fetch),
        *checks,
        "git fsck --full",
        "git push --atomic " + " ".join(leases + ["origin"] + push),
    ]
    workflow = f"""name: Import verified history once
on:
  push:
    branches: [main]
    paths: ['history.bundle']
permissions:
  contents: write
jobs:
  import:
    if: github.repository == '{args.repository}' && github.event.repository.private == true
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683
        with:
          fetch-depth: 0
      - name: Verify and publish exact references
        shell: bash
        run: |
""" + "".join("          " + cmd + "\n" for cmd in commands)
    (out / "import-history.yml").write_bytes(workflow.encode())
    manifest = [f"{oid}\t{ref}" for ref, oid in ids.items()]
    (out / "refs.txt").write_bytes(("\n".join(manifest) + "\n").encode())
    print(args.repository, digest, git("hash-object", str(bundle)), sep="\n")
    print(*manifest, sep="\n")


if __name__ == "__main__":
    main()
