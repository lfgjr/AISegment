#!/usr/bin/env python3
"""Rewrites the block between <!-- RELEASE:START --> and <!-- RELEASE:END --> of README.md from a published release.

Usage: python sync_release_readme.py --repo owner/name --tag vX.Y.Z.BBB --assets <folder> [--readme README.md]
<folder> holds the release.json and extensions.json downloaded from that release. Only the public GitHub channel is
listed; an older release never replaces a newer one. Release files are data: names, hashes and versions are validated.
"""
import argparse
import json
import re
import sys
from pathlib import Path

START, END = "<!-- RELEASE:START -->", "<!-- RELEASE:END -->"
CHANNEL = "github"
VERSION = re.compile(r"\d+\.\d+\.\d+\.\d+")
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
SHA256 = re.compile(r"[0-9a-f]{64}")
LABELS = {"browser": "Browser extension (Chrome, Edge, Firefox)", "vscode": "VS Code / Antigravity extension",
          "vscode_bridge": "VS Code chat bridge", "visual_studio": "Visual Studio extension"}


def checked(pattern, value, what):
    text = str(value).strip().lower() if pattern is SHA256 else str(value).strip()
    if not pattern.fullmatch(text):
        raise ValueError("invalid %s in the release files" % what)
    return text


def version_key(text):
    return tuple(int(part) for part in text.split("."))


def build_block(repo, tag, release, extensions):
    version = checked(VERSION, release["versao_completa"], "version")
    if tag != "v" + version:
        raise ValueError("tag %s does not match release.json (%s)" % (tag, version))
    base = "https://github.com/%s/releases/download/%s/" % (repo, tag)
    package = release["pacote"]["zip"]
    name = checked(NAME, package["arquivo"], "file name")
    size = int(package["tamanho_bytes"]) / 1024 / 1024
    rows = [("Complete package (Windows x64)", name, checked(SHA256, package["sha256"], "SHA-256"))]
    for item in extensions["extensions"]:
        file = checked(NAME, item["file"], "file name")
        rows.append((LABELS.get(item.get("id"), "Extension"), file, checked(SHA256, item["sha256"], "SHA-256")))
    lines = [START, "## Download: version %s" % version, "",
             "**[Download %s](%s%s)** (%.1f MB)" % (name, base, name, size), "",
             "| What | File | SHA-256 |", "| :--- | :--- | :--- |"]
    lines += ["| %s | [`%s`](%s%s) | `%s` |" % (label, file, base, file, digest) for label, file, digest in rows]
    lines += ["", "The package already contains the extensions; the separate files are for installing just one of them.",
              "[All releases](https://github.com/%s/releases)" % repo, END]
    return version, "\n".join(lines)


def update_readme(text, version, block):
    """New README text, or None when the README already lists a newer version."""
    if text.count(START) != 1 or text.count(END) != 1 or text.index(END) < text.index(START):
        raise ValueError("README.md needs exactly one RELEASE:START ... RELEASE:END block")
    head, rest = text.split(START)
    old, tail = rest.split(END)
    listed = VERSION.search(old)
    if listed and version_key(listed.group()) > version_key(version):
        return None
    return head + block + tail


def main(argv=None):
    parser = argparse.ArgumentParser(description="Update the release block of README.md")
    parser.add_argument("--repo", required=True)
    parser.add_argument("--tag", required=True)
    parser.add_argument("--assets", required=True)
    parser.add_argument("--readme", default="README.md")
    args = parser.parse_args(argv)
    folder = Path(args.assets)
    try:
        release = json.loads((folder / "release.json").read_text(encoding="utf-8-sig"))
        if release.get("channel") != CHANNEL:
            print("README not changed: channel %r is not public" % release.get("channel"))
            return 0
        extensions = json.loads((folder / "extensions.json").read_text(encoding="utf-8-sig"))
        version, block = build_block(args.repo, args.tag, release, extensions)
        readme = Path(args.readme)
        with open(readme, encoding="utf-8", newline="") as stream:
            text = stream.read()
        eol = "\r\n" if "\r\n" in text else "\n"
        updated = update_readme(text.replace("\r\n", "\n"), version, block)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print("ERROR: %s" % exc, file=sys.stderr)
        return 1
    if updated is None:
        print("README not changed: it already lists a version newer than %s" % version)
        return 0
    with open(readme, "w", encoding="utf-8", newline="") as stream:
        stream.write(updated.replace("\n", eol))
    print("README release block: %s" % version)
    return 0


if __name__ == "__main__":
    sys.exit(main())
