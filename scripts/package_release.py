#!/usr/bin/env python3
"""Build a reproducible import package from a committed release tag."""

import argparse
import hashlib
from pathlib import Path
import re
import subprocess
import zipfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", required=True)
    parser.add_argument("--output", type=Path, default=Path("dist"))
    args = parser.parse_args()
    if not re.fullmatch(r"v\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?", args.tag):
        parser.error("--tag must be a release tag such as v1.0.0")

    repo = Path(__file__).resolve().parents[1]
    prefix = "skills/agent-traffic-light/"
    names = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", args.tag, "--", prefix],
        cwd=repo,
        text=True,
    ).splitlines()
    if not {prefix + "SKILL.md", prefix + "LICENSE"}.issubset(names):
        parser.error("release tag must contain the skill and its license")

    files = {
        name[len(prefix):]: subprocess.check_output(
            ["git", "show", f"{args.tag}:{name}"], cwd=repo
        )
        for name in names
    }
    version = re.search(r'^  version: "([^"]+)"$', files["SKILL.md"].decode(), re.M)
    if not version or args.tag != "v" + version.group(1):
        parser.error("release tag does not match the skill metadata version")

    args.output.mkdir(parents=True, exist_ok=True)
    archive = args.output / f"agent-traffic-light-{args.tag}.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as package:
        for name, data in sorted(files.items()):
            entry = zipfile.ZipInfo("agent-traffic-light/" + name, (2026, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            entry.compress_type = zipfile.ZIP_DEFLATED
            package.writestr(entry, data)

    checksum = hashlib.sha256(archive.read_bytes()).hexdigest()
    archive.with_suffix(".zip.sha256").write_text(
        f"{checksum}  {archive.name}\n", encoding="utf-8"
    )
    print(f"{archive}: {checksum}")


if __name__ == "__main__":
    main()
