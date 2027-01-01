"""Create a new sibling project from a clean Git clone of the master template."""
import argparse
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def selected(path, language):
    if path.name in {"author-profile.yaml", "init_project.py"}:
        return
    if path.parts[0] == "starters":
        if language != "matlab" and path.parts[1] in {"python", "native" if language == "python" else "mixed"}:
            return Path(*path.parts[2:])
        return
    if language != "matlab" and (path.parts[0].startswith("+") or path.suffix == ".m"
                                 or path == Path("docs/matlab.md")
                                 or (path.parts[0] == "result" and len(path.parts) > 3)):
        return
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name")
    parser.add_argument("--language", required=True, choices=["python", "matlab", "mixed"])
    parser.add_argument("--parent", type=Path, default=ROOT.parent)
    args = parser.parse_args()
    name, language = args.name, args.language
    parent = args.parent.resolve()
    if not parent.is_dir():
        parser.error("Choose an existing parent directory")
    dest = parent / name
    if (not re.fullmatch("[A-Za-z](?:[A-Za-z0-9_]{0,45}[A-Za-z0-9])?", name)
            or re.fullmatch("(?i)con|prn|aux|nul|com[1-9]|lpt[1-9]", name)
            or name in "break case catch classdef continue else elseif end for function global if otherwise parfor persistent return spmd switch try while".split()):
        parser.error("Use a portable identifier starting with a letter (max 47 characters)")
    if (dest.exists() or dest.is_symlink() or parent.samefile(ROOT)
            or any(ancestor.samefile(ROOT) for ancestor in parent.parents)):
        parser.error("Choose a new directory outside the template")
    if subprocess.check_output(["git", "status", "--porcelain", "-uno"], cwd=ROOT):
        parser.error("Use a clean checkout of the template")
    files = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    plan = {}
    for item in filter(None, files):
        path = Path(item)
        relative = selected(path, language)
        if relative is None:
            continue
        source = ROOT / path
        target = dest / str(relative).replace("ProjectName", name)
        if not source.resolve().is_relative_to(ROOT) or source.is_symlink() or target in plan:
            parser.error(f"Unexpected template path: {item}")
        data = source.read_bytes()
        if path.name == "case_list.json" and language != "matlab":
            data = b'["injections"]\n'
        if path in (Path("README.md"), Path("README.en.md")):
            text = data.decode().replace("\r\n", "\n")
            intro, rest = text.split("<!-- routes -->")
            routes, body = rest.split("<!-- end routes -->")
            route = routes.split(f"<!-- {language} -->")[1].split("<!--")[0].strip()
            version = re.search(r"^Version: .+$", intro, re.M)[0]
            heading = "技术路线" if path.name == "README.md" else "Workflow"
            data = f"# {name}\n\n{version}\n\n## {heading}\n\n{route}\n\n{body.lstrip()}".encode()
        if path.name == "AGENTS.md" and language != "matlab":
            data = data.replace("MATLAB 包项目按 `docs/matlab.md` 执行。".encode(), b"")
        plan[target] = (data.replace(b"ProjectName", name.encode())
                        if path.suffix in {".m", ".md", ".json", ".toml", ".yaml", ".tex", ".py"} else data)
    if dest / ("run_paper.py" if language != "matlab" else name + ".m") not in plan:
        parser.error("Run from a complete Git clone of the template")
    dest.mkdir()
    for target, data in plan.items():
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as stream:
            stream.write(data)
    print(dest)


if __name__ == "__main__":
    main()
