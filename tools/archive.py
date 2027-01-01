"""按项目相对路径编制冷数据清单，分卷保存并按需恢复。"""

import argparse
import csv
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import tempfile
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
MIB = 1024 ** 2


def check(condition, message):
    if not condition:
        raise ValueError(message)


def relative(name):
    path = PurePosixPath(name)
    check(path.parts and path.parts[0] in ("data", "result") and
          path.as_posix() == name and ".." not in path.parts and
          not any(c in name for c in "\\:\x00\r\n"), f"请检查项目相对路径 {name!r}")
    return path


def source(name):
    path = ROOT
    for part in relative(name).parts:
        path = path / part
        check(not path.is_symlink() and not path.is_junction(), f"请排除目录链接或文件链接 {path}")
    return path


def sha256(stream):
    return hashlib.file_digest(stream, "sha256").hexdigest()


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode("utf-8")


def inventory():
    """逐目录列出文件长度，单列已跟踪文件和多链接文件。"""
    tracked = set(git("ls-files", "-z").split("\0"))
    print("目录\t文件数\t总字节数\tGit跟踪字节数\t未跟踪多链接字节数\t未跟踪单链接字节数")
    for name in ("data", "result", "cache"):
        count = total = versioned = linked = 0
        folder = ROOT / name
        if not folder.exists():
            continue
        check(not folder.is_symlink() and not folder.is_junction(), f"请检查目录链接 {folder}")
        for base, dirs, files in os.walk(folder, onerror=fail_walk):
            for item in dirs.copy() + files:
                path = Path(base) / item
                if path.is_symlink() or path.is_junction() or item == ".git":
                    if item in dirs:
                        dirs.remove(item)
                    continue
                if item == ".DS_Store" or not path.is_file():
                    continue
                info = path.stat()
                total += info.st_size
                count += 1
                if path.relative_to(ROOT).as_posix() in tracked:
                    versioned += info.st_size
                elif info.st_nlink > 1:
                    linked += info.st_size
        print(name, count, total, versioned, linked, total - versioned - linked, sep="\t")


def plan(args):
    minimum = 0 if args.submission else args.min_mib * MIB
    check(minimum >= 0 and args.volume_mib > 0, "请检查文件下限与分卷容量。")
    tracked = set() if args.submission else set(git("ls-files", "-z").split("\0"))
    candidates = set()
    for name in args.paths:
        path = source(Path(name).as_posix())
        check(path.exists(), f"找不到指定目录或文件 {path}")
        if path.is_file():
            check(path.name != ".DS_Store", "请选择研究数据文件。")
            candidates.add(path)
        else:
            check(path.is_dir(), f"请选择普通文件或目录 {path}")
            found = False
            for base, dirs, files in os.walk(path, onerror=fail_walk):
                dirs[:] = [d for d in dirs if d.lower() != ".git"]
                for directory in dirs:
                    source((Path(base) / directory).relative_to(ROOT).as_posix())
                files = [f for f in files if f != ".DS_Store"]
                candidates.update(Path(base) / file for file in files)
                found |= bool(files)
            check(found or not args.submission, f"投稿目录没有可收录的文件 {path}")

    entries, seen = [], {}
    total = unique = used = number = 0
    for path in sorted(candidates):
        name = path.relative_to(ROOT).as_posix()
        info = source(name).stat()
        check(path.is_file() and all(part.lower() != ".git" for part in Path(name).parts),
              f"请排除特殊文件或 Git 内部文件 {name}")
        if name in tracked or info.st_size < minimum:
            continue
        with path.open("rb") as stream:
            digest = sha256(stream)
        check(info.st_mtime_ns == path.stat().st_mtime_ns, f"读取期间文件有更新 {name}")
        if digest not in seen:
            if not number or used + info.st_size > args.volume_mib * MIB:
                number += 1
                used = 0
            seen[digest] = (f"part-{number:04d}.zip", name)
            used += info.st_size
            unique += info.st_size
        volume, member = seen[digest]
        entries.append(dict(relative_path=name, volume=volume, member=member,
                            bytes=info.st_size, sha256=digest))
        total += info.st_size

    check(entries, "没有符合大小和 Git 跟踪条件的文件。")
    manifest = dict(format=1, project=ROOT.name, commit=git("rev-parse", "HEAD").strip(),
                    source=args.source, folder_id=args.folder_id, files=entries)
    if args.submission:
        manifest["purpose"] = "submission"
    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    with args.manifest.open("x", encoding="utf-8") as stream:
        json.dump(manifest, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    print(f"清单收录 {len(entries)} 个路径，合计 {total} 字节。去重后 {unique} 字节，共 {number} 卷。")


def fail_walk(error):
    raise error


def load(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        if path.suffix.lower() == ".tsv":
            result = dict(format=0, files=list(csv.DictReader(stream, delimiter="\t")))
        else:
            result = json.load(stream)
            check(result["format"] == 1, "请检查归档清单版本。")
    check(result["files"], "归档清单为空。")
    names = set()
    for row in result["files"]:
        name = relative(row["relative_path"])
        relative(row["member"])
        check(name not in names, f"清单重复登记了 {name}")
        names.add(name)
        check(re.fullmatch(r"[\w-]+\.zip", row["volume"]), "请检查分卷文件名。")
        check(int(row["bytes"]) >= 0, f"请检查 {name} 的文件长度。")
        if result["format"]:
            check(re.fullmatch("[0-9a-f]{64}", row["sha256"]), f"请检查 {name} 的 SHA-256。")
    return result


def write_part(path, rows):
    with ZipFile(path, "x", ZIP_DEFLATED, compresslevel=1) as archive:
        for row in rows:
            name = row["relative_path"]
            if name != row["member"]:
                continue
            digest = hashlib.sha256()
            with source(name).open("rb") as src, archive.open(name, "w", force_zip64=True) as dst:
                while block := src.read(MIB):
                    digest.update(block)
                    dst.write(block)
            check(digest.hexdigest() == row["sha256"], f"内容已改变，请重新编制清单 {name}")


def remote_files(remote, options, groups):
    listing = json.loads(subprocess.check_output([
        "rclone", "lsjson", remote, "--max-depth", "1", "--hash", "--hash-type", "SHA-256", *options]))
    files = {obj["Name"]: obj for obj in listing}
    check(len(files) == len(listing) and files.keys() <= set(groups) | {"manifest.json"}
          and not any(obj["IsDir"] for obj in listing),
          "请使用本批次独立的 Google Drive 目录，检查同名文件。")
    return files


def check_volume(name, obj, expected):
    digest = (obj.get("Hashes") or {}).get("sha256", "")
    check(obj.get("Size") == expected["bytes"] and digest and digest.lower() == expected["sha256"],
          f"{name} 的大小或 SHA-256 不符，或云端未返回摘要。请核对该卷，原文件保留。")


def pack(args, manifest, groups):
    check(manifest["format"] == 1, "请用 plan 生成打包清单。")
    # 将相同内容的所有路径指向同一卷中的原件。
    members = {(r["volume"], r["member"]): (r["sha256"], r["bytes"])
               for r in manifest["files"] if r["member"] == r["relative_path"]}
    for row in manifest["files"]:
        check(members.get((row["volume"], row["member"])) == (row["sha256"], row["bytes"]),
              f"清单缺少对应的原件 {row['relative_path']}")
    if args.action == "pack":
        args.directory.mkdir(parents=True, exist_ok=True)
        for name, rows in groups.items():
            target = args.directory / name
            with tempfile.TemporaryDirectory(dir=args.directory) as tmp:
                part = Path(tmp) / name
                write_part(part, rows)
                os.link(part, target)
            print(f"已写入 {target}", flush=True)
        return

    folder = manifest["folder_id"]
    check(re.fullmatch(r"[\w-]+", folder) and re.fullmatch(r"[\w-]+", args.remote),
          "请检查 Google Drive 目录 ID 和 rclone 远端名。")
    options = ["--drive-root-folder-id", folder]
    remote = args.remote + ":"

    def check_manifest(files):
        check("manifest.json" in files, "请检查目标目录中缺失的 manifest.json。")
        previous = subprocess.check_output(["rclone", "cat", remote + "manifest.json", *options])
        check(json.loads(previous) == manifest, "目录对应其他清单，请另建归档目录。")

    online = remote_files(remote, options, groups)
    if online:
        check_manifest(online)
    else:
        subprocess.run(["rclone", "copyto", str(args.manifest), remote + "manifest.json",
                        "--immutable", *options], check=True)

    # 缓存绑定清单内容。缺少记录时重新打包相应分卷，避免下载原卷。
    key = hashlib.sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest()
    cache = ROOT / "cache" / "archive" / key
    cache.mkdir(parents=True, exist_ok=True)
    volumes = {}
    for name, rows in groups.items():
        record = cache / (name + ".json")
        if name in online and record.is_file():
            volumes[name] = json.loads(record.read_text(encoding="utf-8"))
            check_volume(name, online[name], volumes[name])
            print(f"已核对云端分卷 {name}，跳过该卷。", flush=True)
            continue
        with tempfile.TemporaryDirectory() as tmp:
            part = Path(tmp) / name
            write_part(part, rows)
            with part.open("rb") as stream:
                volumes[name] = dict(bytes=part.stat().st_size, sha256=sha256(stream))
            if name in online:
                check_volume(name, online[name], volumes[name])
            pending = record.with_suffix(".tmp")
            pending.write_text(json.dumps(volumes[name]), encoding="utf-8")
            pending.replace(record)
            if name in online:
                print(f"已重建并核对 {name}，跳过该卷。", flush=True)
                continue
            subprocess.run(["rclone", "copyto", str(part), remote + name,
                            "--immutable", *options], check=True)
        print(f"已上传 {name}", flush=True)
    online = remote_files(remote, options, groups)
    check_manifest(online)
    for name, expected in volumes.items():
        check_volume(name, online.get(name, {}), expected)
    print(f"已核对云端 {len(volumes)} 卷的大小和 SHA-256。")


def read_parts(args, groups):
    if args.action == "restore":
        args.output.mkdir(parents=True, exist_ok=False)
    count = hashed = 0
    for name, rows in groups.items():
        with ZipFile(args.directory / name) as archive:
            for row in rows:
                member = row["member"]
                info = archive.getinfo(member)
                check(info.file_size == int(row["bytes"]), f"文件长度不符 {member}")
                with archive.open(info) as src:
                    if args.action == "restore":
                        dst = args.output / row["relative_path"]
                        check(dst.resolve().is_relative_to(args.output.resolve()), f"请检查恢复路径 {dst}")
                        dst.parent.mkdir(parents=True, exist_ok=True)
                        with dst.open("xb") as stream:
                            shutil.copyfileobj(src, stream, MIB)
                    else:
                        expected = row.get("sha256") or row.get("prior_sha256")
                        if expected:
                            check(sha256(src) == expected, f"内容摘要不符 {member}")
                            hashed += 1
                        else:
                            while src.read(MIB):
                                pass
                count += 1
    if args.action == "verify":
        print(f"已核对 {count} 个路径的长度和 ZIP CRC，其中 {hashed} 个路径还核对了 SHA-256。")
    else:
        print(f"已将 {count} 个文件恢复到 {args.output}。")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    actions = cli.add_subparsers(dest="action", required=True)
    actions.add_parser("inventory")
    for name in ("plan", "pack", "upload", "list", "restore", "verify"):
        sub = actions.add_parser(name)
        sub.add_argument("manifest", type=Path)
        if name == "plan":
            sub.add_argument("paths", nargs="+")
            mode = sub.add_mutually_exclusive_group()
            mode.add_argument("--min-mib", type=int, default=1)
            mode.add_argument("--submission", action="store_true",
                              help="收录指定输入和结果中的所有普通文件，包括小文件和 Git 已跟踪文件。")
            sub.add_argument("--volume-mib", type=int, default=1024)
            sub.add_argument("--source", required=True)
            sub.add_argument("--folder-id", default="")
        elif name == "upload":
            sub.add_argument("--remote", required=True)
        else:
            if name != "list":
                sub.add_argument("directory", type=Path)
            if name == "restore":
                sub.add_argument("output", type=Path)
            sub.add_argument("--only")
    args = cli.parse_args()
    if args.action == "inventory":
        inventory()
        return
    if args.action == "plan":
        plan(args)
        return
    manifest = load(args.manifest)
    prefix = relative(Path(args.only).as_posix()) if getattr(args, "only", None) else None
    groups = {}
    for row in manifest["files"]:
        if prefix is None or PurePosixPath(row["relative_path"]).is_relative_to(prefix):
            groups.setdefault(row["volume"], []).append(row)
    check(groups, "指定路径未收录在清单中。")
    if args.action == "list":
        print(*groups, sep="\n")
    elif args.action in ("pack", "upload"):
        if args.action == "pack" and args.only:
            selected = set(groups)
            groups = {name: [] for name in selected}
            for row in manifest["files"]:
                if row["volume"] in groups:
                    groups[row["volume"]].append(row)
        pack(args, manifest, groups)
    else:
        read_parts(args, groups)


if __name__ == "__main__":
    main()
